# -*- coding: utf-8 -*-

import logging

from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError
from odoo.models import BaseModel

from ..tools.utils import have_method

_logger = logging.getLogger(__name__)

# Stores a user's approval assignment for a task.
class ApprovalTaskUser(models.Model):
    _name = 'approval.task.user'
    _inherit = ['approval.transaction.able.mixin']
    _description = 'Approval Task Assign to User'
    _order = 'create_date desc,date desc'

    active = fields.Boolean(default=True)
    assigned_date = fields.Datetime(string='Assigned Date', readonly=True)
    done_date = fields.Datetime(string='Done Date', readonly=True)
    name = fields.Char('Number')
    document = fields.Char('Type')
    description = fields.Char('Description')
    url = fields.Char(string="URL")
    date = fields.Datetime(
        string='Submitted Date', readonly=True, default=fields.Datetime.now,
        help="Waktu yang dicatat ketika Requester Submit Approval."
    )
    aging = fields.Integer(compute="_compute_aging_display",string="Aging")
    aging_display = fields.Char(compute="_compute_aging_display")
    transaction_id = fields.Integer('Transaction ID')
    transaction_model_name = fields.Char('Transaction Model Name',)
    company_id = fields.Many2one('res.company')
    user_id = fields.Many2one('res.users')
    user_type= fields.Selection([('prime','Primary'),('delegate','Delegate')],default='prime')
    delegator_id = fields.Many2one('res.users')
    delegation_id = fields.Many2one('user.delegation')
    requester_id = fields.Many2one(
        'res.users', 'Requester', default=lambda self: self.env.user, ondelete='set null',
        help="User who requested the approval."
    )
    transaction_display_name = fields.Char(
        'Name', compute='_compute_transaction_display_name', compute_sudo=True,
    )
    approval_res_id = fields.Integer('Approval ID')
    approval_model = fields.Char('Approval Model',)
    approval_task_id = fields.Integer()
    task_id = fields.Many2one('approval.task', ondelete='set null')
    source_application = fields.Char()
    source_remote = fields.Boolean(readonly=True)
    reminder_last_datetime = fields.Datetime('Last Reminder', readonly=True,)
    reminder_next_datetime = fields.Datetime('Next Reminder', readonly=True, index=True)
    reminder_count = fields.Integer('Count Reminder',)
    notification_to_user_id = fields.Many2one('res.users', related='user_id')
    notification_to_partner_id = fields.Many2one('res.partner', related='user_id.partner_id')
    notification = fields.Boolean(default=True,help="Send Notification")

    @api.depends('assigned_date', 'done_date', 'active')
    @api.depends_context('tz')
    def _compute_aging_display(self):
        for rec in self:
            rec.aging = 0
            rec.aging_display = False
            if not rec.assigned_date or (not rec.active and not rec.done_date):
                continue
            start = fields.Datetime.context_timestamp(rec, rec.assigned_date).date()
            end = fields.Datetime.context_timestamp(rec, rec.done_date if not rec.active else fields.Datetime.now()).date()
            days = max((end - start).days, 0)
            rec.aging = days
            rec.aging_display = _('%s Days') % days if days < 30 else _('%s Months') % (days // 30)

    def write(self, vals):
        if vals.get('active') is False:
            active_records = self.filtered('active')
            if active_records:
                super(ApprovalTaskUser, active_records).write(dict(vals, done_date=fields.Datetime.now()))
            remaining = self - active_records
            return super(ApprovalTaskUser, remaining).write(vals) if remaining else True
        return super().write(vals)

    @api.model
    def action_backfill_pending_assignments(self, last_id=0):
        if not self.env.user.has_group('base.group_system'):
            raise AccessError("Only administrators can prepare historical assignments.")
        task_model = self.env['approval.task'].sudo()
        assignments = self.sudo().with_context(active_test=False)
        while True:
            tasks = task_model.search([('id', '>', last_id)], order='id', limit=500)
            if not tasks:
                break
            for task in tasks:
                previous = assignments.search([('task_id', '=', task.id)])
                prepared = assignments.with_context(active_test=True).create_approval_task_user(task)
                (prepared - previous).write({'assigned_date': False})
            last_id = tasks[-1].id
        return True

    def get_internal_number(self):
        return self.name

    def get_internal_document(self):
        return self.document

    def get_internal_description(self):
        return self.description

    def get_internal_requestor(self):
        return self.requester_id

    def get_internal_url(self):
        return self.url

    def get_transaction_object(self):
        if not self.transaction_model_name:
            return None

        if self.transaction_id:
            return self.env[self.transaction_model_name].browse(self.transaction_id)

        return self.env[self.transaction_model_name].browse()

    @api.model
    def get_field_prepare(self):
        return ['name', 'document', 'description', 'url', 'date', 'user_id', 'requester_id', 'company_id',
                'approval_res_id', 'approval_model',
                'reminder_count', 'reminder_last_datetime', 'reminder_next_datetime', 'reminder_next_datetime'
                ]

    @api.model
    def prepare_data(self, **kwargs):
        data = {}
        for key in self.get_field_prepare():
            value = kwargs.get(key, None)
            if value is not None:
                data[key] = value

        return data

    @api.model
    def create_approval_task_user(self, task, users=None, user_delegations=None, assigned_date=None):
        task.ensure_one()
        if users is None:
            users = task.get_users()
        users = self.env['res.users'].browse(users.ids) if users else self.env['res.users'].browse()
        if user_delegations is None:
            user_delegations = task.user_delegation_ids

        task_values = {}
        for field_name in self.get_field_prepare():
            if field_name == 'user_id' or field_name not in task._fields:
                continue
            value = task[field_name]
            if task._fields[field_name].type == 'many2one':
                value = value.id
            task_values[field_name] = value
        task_values.update({
            'transaction_id': task.transaction_id,
            'transaction_model_name': task.transaction_model_name,
            'approval_task_id': task.id,
            'task_id': task.id,
            'assigned_date': assigned_date or task.request_approval_task_date,
            'source_remote': task.source_remote,
            'source_application': task.source_application,
        })

        delegators = self.env['res.users'].browse()
        approval_task_users = []
        for delegation in user_delegations:
            delegator = self.env['res.users'].browse(delegation.delegator_id.id)
            delegatee = self.env['res.users'].browse(delegation.delegatee_id.id)
            if not delegator or not delegatee:
                continue

            delegators |= delegator
            delegation_values = {
                'user_type': 'delegate',
                'delegation_id': delegation.id,
                'delegator_id': delegator.id,
            }
            approval_task_users.append(dict(
                task_values,
                **delegation_values,
                user_id=delegator.id,
                notification=delegation.notification_option == 'send_to_both',
            ))
            approval_task_users.append(dict(
                task_values,
                **delegation_values,
                user_id=delegatee.id,
                notification=True,
            ))

        for user in users - delegators:
            approval_task_users.append(dict(
                task_values,
                user_type='prime',
                user_id=user.id,
                notification=True,
            ))

        if not approval_task_users:
            return self.browse()

        # Serialize competing preparations; Odoo retries serialization failures.
        self.env.cr.execute("UPDATE approval_task SET id = id WHERE id = %s", [task.id])
        history = self.sudo().with_context(active_test=False).search([('task_id', '=', task.id)])
        existing = history.filtered('active')
        keys = {
            (rec.user_id.id, rec.user_type, rec.delegation_id.id, rec.delegator_id.id)
            for rec in existing
        }
        new_values = []
        for values in approval_task_users:
            key = (values['user_id'], values['user_type'],
                   values.get('delegation_id', False), values.get('delegator_id', False))
            if key not in keys:
                keys.add(key)
                if history:
                    values['assigned_date'] = fields.Datetime.now()
                new_values.append(values)
        return existing | self.sudo().create(new_values) if new_values else existing


    def get_approval_task(self, transaction_id, transaction_model_name):
        return self.search(
            [('source_remote', '=', False),
             ('transaction_id', '=', transaction_id),
             ('transaction_model_name', '=', transaction_model_name)],
            limit=1,
        )

    def action_approval_aggregator(self):
        # self.update_approval_access_user()
        self.send_to_approval_aggregator()

    def get_source_url(self):
        return self.url

    def _compute_transaction_display_name(self):
        for rec in self:
            obj = rec.get_transaction_object()
            rec.transaction_display_name = obj and obj.display_name or rec.name or rec.display_name

    def send_notification(self, **kwargs):
        pass

    def send_bus_notification(self, **kwargs):
        pass

    def action_approval_transaction(self):
        self.ensure_one()
        task = self.task_id.exists()
        if not task or not task.active:
            raise AccessError("This approval task is no longer available.")
        task.check_current_task_access()
        if not task.source_remote:
            document = task.get_transaction_object()
            if not document or not document.exists():
                raise AccessError("This approval document is no longer available.")
            document.check_access_rights('read')
            document.check_access_rule('read')
        return task.action_approval_transaction()

    def get_approval_task_line(self):
        return self.env['approval.task'].browse(self.approval_task_id)

    def get_approval_template_line(self, **kwargs):
        return (
                kwargs.get('approval_template_line') or
                self.env['approval.template.line'].search_template_line_by_model(self.approval_model)
        )
