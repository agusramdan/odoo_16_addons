from unittest.mock import patch

from odoo import fields
from odoo.exceptions import AccessError
from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestApprovalTaskUserMigration(TransactionCase):
    def _create_runtime_task(self, name, users=None, groups=None, request_date=None):
        users = users or self.env['res.users'].browse()
        groups = groups or self.env['res.groups'].browse()
        model = self.env['ir.model']._get('approval.instance')
        task_line_model = self.env['ir.model']._get('approval.task.line')
        template = self.env['approval.template'].sudo().search(
            [('model_id', '=', model.id)], limit=1,
        )
        if not template:
            template = self.env['approval.template'].sudo().create({
                'model_id': model.id,
                'approval_task_line_model_id': task_line_model.id,
            })
        template_line = self.env.ref('amr_approval.approval_template_line')
        template.approval_template_line_id = template_line
        requester = users[:1] if users else self.env.user
        document = self.env['approval.instance'].sudo().create({
            'name': name + ' document',
            'transaction_status': 'waiting',
            'transaction_model_name': 'res.partner',
            'transaction_id': requester.partner_id.id,
        })
        instance = self.env['approval.instance'].sudo().create({
            'transaction_model_name': 'approval.instance',
            'transaction_id': document.id,
            'requester_id': requester.id,
            'approval_template_id': template.id,
            'approval_template_line_id': template_line.id,
        })
        task_values = {
            'name': name,
            'approval_model': 'approval.task.line',
            'transaction_model_name': 'approval.instance',
            'transaction_id': document.id,
            'approval_instance_id': instance.id,
            'company_id': self.env.company.id,
            'user_ids': [(6, 0, users.ids)],
            'group_ids': [(6, 0, groups.ids)],
        }
        if request_date is not None:
            task_values['request_approval_task_date'] = request_date
        task = self.env['approval.task'].sudo().create(task_values)
        instance.approval_task_id = task
        line_values = {
            'name': name + ' line',
            'approval_instance_id': instance.id,
            'approval_task_id': task.id,
            'transaction_model_name': 'approval.instance',
            'transaction_id': document.id,
            'status_approval': 'waiting_approval',
        }
        if users:
            line_values.update({
                'type_approval': 'multi_user',
                'user_ids': [(6, 0, users.ids)],
            })
        else:
            line_values.update({
                'type_approval': 'multi_group',
                'group_ids': [(6, 0, groups.ids)],
            })
        line = self.env['approval.task.line'].sudo().with_context(
            __skip_auto_register_approval_task_line_status=True,
        ).create(line_values)
        task.approval_res_id = line.id
        return task

    def test_selected_tasks_dates_history_and_repeat(self):
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Migration Approver', 'login': 'migration_approver',
        })
        date = fields.Datetime.to_datetime('2024-01-02 03:04:05')
        task = self._create_runtime_task('Migration', users=user, request_date=date)
        archived = self.env['approval.task'].create({'name': 'Archived', 'active': False})
        history = self.env['approval.task.user'].sudo().create({
            'task_id': task.id, 'user_id': user.id, 'active': False,
        })
        wizard_model = self.env['approval.task.user.migration']
        wizard = wizard_model.create({'scope': 'selected', 'task_ids': [(6, 0, (task | archived).ids)]})
        self.assertFalse(wizard.new_assigned)
        wizard.action_migrate()
        self.assertEqual((wizard.processed_count, wizard.skipped_count, wizard.created_count), (1, 1, 1))
        assignment = self.env['approval.task.user'].sudo().search([('task_id', '=', task.id)])
        self.assertEqual(assignment.user_id, user)
        self.assertEqual(assignment.assigned_date, date)
        self.assertFalse(history.active)
        again = wizard_model.create({'scope': 'selected', 'task_ids': [(6, 0, task.ids)]})
        again.action_migrate()
        self.assertEqual(again.created_count, 0)

    def test_new_assigned_preserves_sync_timestamp(self):
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'New Assignment Approver', 'login': 'new_assignment_approver',
        })
        request_date = fields.Datetime.to_datetime('2024-01-02 03:04:05')
        sync_date = fields.Datetime.to_datetime('2024-02-03 04:05:06')
        task = self._create_runtime_task('New assignment date', users=user, request_date=request_date)
        assignment = self.env['approval.task.user'].sudo().create({
            'task_id': task.id, 'user_id': user.id, 'assigned_date': sync_date,
        })
        result = {
            'created': assignment,
            'obsolete': self.env['approval.task.user'].browse(),
        }
        wizard = self.env['approval.task.user.migration'].create({
            'scope': 'selected', 'task_ids': [(6, 0, task.ids)],
            'new_assigned': True,
        })

        with patch.object(type(task), '_sync_recipient_assignments', return_value=result):
            wizard.action_migrate()

        self.assertEqual(wizard.created_count, 1)
        self.assertEqual(assignment.assigned_date, sync_date)

    def test_missing_date_and_empty_recipient(self):
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Migration User 2', 'login': 'migration_user_2',
        })
        task = self._create_runtime_task('No date', users=user, request_date=False)
        empty = self.env['approval.task'].create({'name': 'No recipient'})
        wizard = self.env['approval.task.user.migration'].create({
            'scope': 'selected', 'task_ids': [(6, 0, (task | empty).ids)],
        })
        wizard.action_migrate()
        assignment = self.env['approval.task.user'].sudo().search([('task_id', '=', task.id)])
        self.assertFalse(assignment.assigned_date)
        self.assertEqual(wizard.no_recipient_count, 1)

    def test_non_admin_cannot_run_migration(self):
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Migration Regular User', 'login': 'migration_regular',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])],
        })
        wizard = self.env['approval.task.user.migration'].create({})
        with self.assertRaises(AccessError):
            wizard.with_user(user).action_migrate()

    def test_user_filter_selected_tasks_and_all_recipients(self):
        group = self.env['res.groups'].create({'name': 'Migration Filter Group'})
        other_group = self.env['res.groups'].create({'name': 'Migration Other Group'})
        users = self.env['res.users'].with_context(no_reset_password=True)
        selected_user = users.create({
            'name': 'Filter User', 'login': 'migration_filter_user',
            'groups_id': [(6, 0, group.ids)],
        })
        member = users.create({
            'name': 'Group Member', 'login': 'migration_group_member',
            'groups_id': [(6, 0, group.ids)],
        })
        direct = users.create({'name': 'Direct Recipient', 'login': 'migration_direct_recipient'})
        matching = self._create_runtime_task(
            'Matching', users=selected_user | member | direct, groups=group,
        )
        direct_only = self.env['approval.task'].create({
            'name': 'Direct only', 'user_ids': [(6, 0, selected_user.ids)],
            'group_ids': [(6, 0, other_group.ids)],
        })
        archived = self.env['approval.task'].create({
            'name': 'Archived match', 'active': False, 'group_ids': [(6, 0, group.ids)],
        })
        wizard_model = self.env['approval.task.user.migration']
        values = {
            'scope': 'selected', 'user_id': selected_user.id,
            'task_ids': [(6, 0, (matching | direct_only | archived).ids)],
        }
        wizard = wizard_model.create(values)
        wizard.action_migrate()
        self.assertEqual((wizard.processed_count, wizard.skipped_count, wizard.created_count), (1, 2, 3))
        assignments = self.env['approval.task.user'].sudo().search([('task_id', '=', matching.id)])
        self.assertEqual(assignments.mapped('user_id'), selected_user | member | direct)
        self.assertFalse(self.env['approval.task.user'].sudo().search([('task_id', '=', direct_only.id)]))
        again = wizard_model.create(values)
        again.action_migrate()
        self.assertEqual(again.created_count, 0)

    def test_user_filter_all_tasks_without_matching_group(self):
        group = self.env['res.groups'].create({'name': 'Migration Empty Filter Group'})
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'No Matching Tasks', 'login': 'migration_no_matching_tasks',
            'groups_id': [(6, 0, group.ids)],
        })
        self.env['approval.task'].create({'name': 'Unmatched task'})
        company_ids = self.env.user.company_ids.ids
        expected_skipped = self.env['approval.task'].sudo().search_count([
            '|', ('company_id', '=', False), ('company_id', 'in', company_ids),
        ])
        wizard = self.env['approval.task.user.migration'].create({'scope': 'all', 'user_id': user.id})
        wizard.action_migrate()
        self.assertEqual((wizard.processed_count, wizard.skipped_count, wizard.created_count),
                         (0, expected_skipped, 0))

    def test_user_filter_respects_company_and_all_scope(self):
        group = self.env['res.groups'].create({'name': 'Migration Company Filter Group'})
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Company Filter User', 'login': 'migration_company_filter_user',
            'groups_id': [(6, 0, group.ids)],
        })
        company = self.env['res.company'].create({'name': 'Migration Unavailable Company'})
        self.env.user.write({'company_ids': [(3, company.id)]})
        allowed = self.env['approval.task'].create({
            'name': 'Allowed company', 'company_id': self.env.company.id,
            'group_ids': [(6, 0, group.ids)],
        })
        outside = self.env['approval.task'].create({
            'name': 'Other company', 'company_id': company.id,
            'group_ids': [(6, 0, group.ids)],
        })
        wizard = self.env['approval.task.user.migration'].create({
            'scope': 'selected', 'user_id': user.id,
            'task_ids': [(6, 0, (allowed | outside).ids)],
        })
        wizard.action_migrate()
        self.assertEqual((wizard.processed_count, wizard.skipped_count), (1, 1))
        wizard_all = self.env['approval.task.user.migration'].create({
            'scope': 'all', 'user_id': user.id,
        })
        wizard_all.action_migrate()
        self.assertEqual((wizard_all.processed_count, wizard_all.created_count), (1, 0))
        self.assertFalse(self.env['approval.task.user'].sudo().search([('task_id', '=', outside.id)]))

    def test_migration_menu_is_under_manager(self):
        menu = self.env.ref('amr_approval.approval_task_user_migration_menu')
        self.assertEqual(menu.parent_id, self.env.ref('amr_approval.main_management_manager'))
        self.assertIn(self.env.ref('base.group_system'), menu.groups_id)
