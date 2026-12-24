# -*- coding: utf-8 -*-

import logging

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError

_logger = logging.getLogger(__name__)


class ReminderTask(models.Model):
    _name = "reminder.task"
    _description = "Reminder Task"
    _order = 'id desc'

    name = fields.Char()
    notification_log_id = fields.Many2one("notification.log", ondelete="set null", )
    # reminder_count = fields.Integer()
    reminder_datetime = fields.Datetime('Reminder Datetime')
    receiver_id = fields.Many2one('res.users', ondelete="set null", )
    reminder_task_line_ids = fields.One2many('reminder.task.line', 'reminder_task_id')
    state = fields.Selection([
        ('pending', 'Menunggu'),
        ('processing', 'Diproses'),
        ('sent', 'Berhasil'),
        ('failed', 'Gagal'),
    ], default='pending', required=True, readonly=True, copy=False)
    server_action_id = fields.Many2one(
        'ir.actions.server', string='Server Action', readonly=True, copy=False,
        ondelete='set null',
    )
    error_message = fields.Text(readonly=True, copy=False)
    notification_to_user_id = fields.Many2one('res.users', related='receiver_id')
    notification_to_partner_id = fields.Many2one('res.partner', related='receiver_id.partner_id')

    def get_internal_number(self):
        return self.name

    def _run_server_action(self):
        self.ensure_one()
        action = self.server_action_id.exists()
        if not action or action.model_id.model != self._name:
            self.write({
                'state': 'failed',
                'error_message': _('The configured reminder action is missing or targets another model.'),
            })
            return False

        self.write({'state': 'processing', 'error_message': False})
        try:
            with self.env.cr.savepoint():
                action.with_context(
                    active_model=self._name,
                    active_id=self.id,
                    active_ids=self.ids,
                    notification_to_users=self.receiver_id,
                    notification_to_user=self.receiver_id,
                ).run()
                self._advance_assignment_schedules()
        except Exception as error:
            self.write({'state': 'failed', 'error_message': str(error)})
            _logger.exception("Failed to run approval reminder action for batch %s", self.id)
            return False

        self.write({'state': 'sent', 'error_message': False})
        return True

    def action_retry(self):
        self.ensure_one()
        if not self.env.user.has_group('base.group_system'):
            raise AccessError(_('Only system administrators can retry approval reminders.'))
        if self.state != 'failed':
            raise UserError(_('Only failed approval reminder batches can be retried.'))

        self.write({
            'state': 'pending',
            'reminder_datetime': fields.Datetime.now(),
            'error_message': False,
        })
        self._run_server_action()
        return True

    def _advance_assignment_schedules(self):
        self.ensure_one()
        lines = self.sudo().reminder_task_line_ids
        assignments = lines.mapped('approval_task_user_id').exists()
        updates = {}
        for assignment in assignments:
            template = assignment.task_id.approval_instance_id.approval_template_id
            next_datetime = template.get_next_reminder_datetime(self.reminder_datetime) if template else False
            reminder_count = (assignment.reminder_count or 0) + 1
            updates.setdefault((reminder_count, next_datetime), []).append(assignment.id)

        for (reminder_count, next_datetime), assignment_ids in updates.items():
            assignments.browse(assignment_ids).write({
                'reminder_count': reminder_count,
                'reminder_last_datetime': self.reminder_datetime,
                'reminder_next_datetime': next_datetime,
            })
            lines.filtered(
                lambda line: line.approval_task_user_id.id in assignment_ids
            ).write({'reminder_count': reminder_count})

    @api.model
    def _get_configured_server_action(self):
        action_id = self.env['ir.config_parameter'].sudo().get_param(
            'amr_approva.reminder_server_action_id'
        )
        try:
            action_id = int(action_id)
        except (TypeError, ValueError):
            action_id = 0
        action = self.env['ir.actions.server'].sudo().browse(action_id).exists()
        if action and action.model_id.model != self._name:
            action = self.env['ir.actions.server'].browse()
        if not action:
            _logger.error("Daily approval reminder action is not configured for reminder.task.")
        return action

    @api.model
    @api.private
    def cron_reminder(self):
        if not self.env.user.has_group('base.group_system'):
            raise AccessError(_('Only system administrators can process approval reminders.'))

        action = self._get_configured_server_action()
        if not action:
            return False

        attempt_datetime = fields.Datetime.now()
        assignments = self.env['approval.task.user'].sudo().search([
            ('active', '=', True),
            ('notification', '=', True),
            ('user_id', '!=', False),
            ('task_id', '!=', False),
            ('reminder_next_datetime', '<=', attempt_datetime),
        ])
        if not assignments:
            return True

        blocked_lines = self.env['reminder.task.line'].sudo().search([
            ('approval_task_user_id', 'in', assignments.ids),
            ('reminder_task_id.state', 'in', ['pending', 'processing', 'failed']),
        ])
        assignments -= blocked_lines.mapped('approval_task_user_id')
        grouped_assignments = {}
        for assignment in assignments:
            grouped_assignments.setdefault(assignment.user_id.id, []).append(assignment.id)

        for receiver_id, assignment_ids in grouped_assignments.items():
            receiver_assignments = assignments.browse(assignment_ids)
            receiver = self.env['res.users'].sudo().browse(receiver_id)
            reminder = self.sudo().create({
                'name': "%s - %s" % (receiver.display_name, attempt_datetime),
                'receiver_id': receiver.id,
                'reminder_datetime': attempt_datetime,
                'server_action_id': action.id,
            })
            self.env['reminder.task.line'].sudo().create([
                self.env['reminder.task.line']._prepare_assignment_values(reminder, assignment)
                for assignment in receiver_assignments
            ])
            reminder._run_server_action()
        return True

class ReminderTaskLine(models.Model):
    _name = "reminder.task.line"
    _description = 'Approval Task Assign to User'
    _order = 'create_date desc,date desc'

    reminder_task_id = fields.Many2one('reminder.task', required=True, ondelete='cascade')
    approval_task_user_id = fields.Many2one('approval.task.user', ondelete='set null')
    assigned_date = fields.Datetime(string='Assigned Date', readonly=True)
    name = fields.Char('Number')
    document = fields.Char('Type')
    description = fields.Char('Description')
    url = fields.Char(string="URL")
    date = fields.Datetime(
        string='Submitted Date', readonly=True, default=fields.Datetime.now,
        help="Waktu yang dicatat ketika Requester Submit Approval."
    )
    aging = fields.Integer(string="Aging")
    aging_display = fields.Char()
    user_type= fields.Selection([('prime','Primary'),('delegate','Delegate')],default='prime')
    delegator_id = fields.Many2one('res.users')
    delegation_id = fields.Many2one('user.delegation')
    requester_id = fields.Many2one(
        'res.users', 'Requester', default=lambda self: self.env.user, ondelete='set null',
        help="User who requested the approval."
    )
    transaction_display_name = fields.Char('Name')

    reminder_count = fields.Integer('Count Reminder',)

    @api.model
    def _prepare_assignment_values(self, reminder, assignment):
        return {
            'reminder_task_id': reminder.id,
            'approval_task_user_id': assignment.id,
            'assigned_date': assignment.assigned_date,
            'name': assignment.name,
            'document': assignment.document,
            'description': assignment.description,
            'url': assignment.url,
            'date': assignment.date,
            'aging': assignment.aging,
            'aging_display': assignment.aging_display,
            'user_type': assignment.user_type,
            'delegator_id': assignment.delegator_id.id,
            'delegation_id': assignment.delegation_id.id,
            'requester_id': assignment.requester_id.id,
            'transaction_display_name': assignment.transaction_display_name,
            'reminder_count': assignment.reminder_count,
        }
