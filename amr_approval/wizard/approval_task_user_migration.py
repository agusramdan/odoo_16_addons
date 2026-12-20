from odoo import _, api, fields, models
from odoo.exceptions import AccessError, UserError


class ApprovalTaskUserMigration(models.TransientModel):
    _name = 'approval.task.user.migration'
    _description = 'Migrate Approval Task Assignments'

    scope = fields.Selection([('all', 'All active tasks'), ('selected', 'Selected tasks')],
                             required=True, default='all')
    user_id = fields.Many2one('res.users', string='Filter by User')
    task_ids = fields.Many2many('approval.task', string='Tasks')
    new_assigned = fields.Boolean()
    state = fields.Selection([('draft', 'Draft'), ('done', 'Done')], default='draft', required=True)
    processed_count = fields.Integer(readonly=True)
    skipped_count = fields.Integer(readonly=True)
    no_recipient_count = fields.Integer(readonly=True)
    created_count = fields.Integer(readonly=True)
    archived_count = fields.Integer(readonly=True)

    @api.onchange('user_id')
    def _onchange_user_id(self):
        if not self.user_id:
            return {'domain': {'task_ids': []}}
        group_ids = self.user_id.groups_id.ids
        task_domain = [('group_ids', 'in', group_ids)] if group_ids else [('id', '=', 0)]
        return {'domain': {'task_ids': task_domain}}

    def action_migrate(self):
        self.ensure_one()
        if not self.env.user.has_group('base.group_system'):
            raise AccessError(_('Only administrators can migrate approval assignments.'))
        if self.state != 'draft':
            raise UserError(_('This migration has already been completed.'))
        selected_tasks = self.with_context(active_test=False).task_ids
        if self.scope == 'selected' and not selected_tasks:
            raise UserError(_('Select at least one approval task.'))

        # Use the user's allowed companies, never sudo's unrestricted company scope.
        company_ids = self.env.user.company_ids.ids
        domain = ['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]
        if self.scope == 'selected':
            domain.append(('id', 'in', selected_tasks.ids))
        task_model = self.env['approval.task'].sudo().with_context(active_test=True)
        total_count = task_model.search_count(domain) if self.user_id and self.scope == 'all' else 0
        if self.user_id:
            group_ids = self.user_id.groups_id.ids
            domain.append(('group_ids', 'in', group_ids) if group_ids else ('id', '=', 0))
        tasks = task_model.search(domain, order='id')
        skipped = (
            len(selected_tasks) - len(tasks) if self.scope == 'selected'
            else total_count - len(tasks) if self.user_id
            else 0
        )
        assignments = self.env['approval.task.user'].sudo().with_context(active_test=False)
        created_count = no_recipient_count = 0
        archived_count = 0
        for task in tasks:
            #existing = assignments.search([('task_id', '=', task.id)])
            #prepared = assignments.with_context(active_test=True).create_approval_task_user(
            #    task, assigned_date=task.request_approval_task_date or False,
            #)
            #created = prepared - existing
            result = task._sync_recipient_assignments()
            created = result.get('created') or []
            archived = result.get('obsolete') or []
            # The shared creation helper may reset the date when history exists.
            if created and not self.new_assigned:
                created.write({'assigned_date': task.request_approval_task_date or False})
            created_count += len(created)
            archived_count += len(archived)
            if not task.get_users() and not task.user_delegation_ids:
                no_recipient_count += 1
        self.write({
            'state': 'done', 'processed_count': len(tasks), 'skipped_count': skipped,
            'no_recipient_count': no_recipient_count, 'created_count': created_count,
            'archived_count': archived_count,
        })
        return {
            'type': 'ir.actions.act_window', 'res_model': self._name,
            'res_id': self.id, 'view_mode': 'form', 'target': 'new',
        }
