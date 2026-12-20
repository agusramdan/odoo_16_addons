from odoo.tests.common import TransactionCase, tagged
from odoo.tools.safe_eval import safe_eval


@tagged('post_install', '-at_install')
class TestWaitingApprovalMenu(TransactionCase):
    def _create_runtime_template_line(self, model_name):
        model = self.env['ir.model']._get(model_name)
        task_line_model = self.env['ir.model']._get('approval.task.line')
        template = self.env['approval.template'].sudo().search([('model_id', '=', model.id)], limit=1)
        if not template:
            template = self.env['approval.template'].sudo().create({
                'model_id': model.id,
                'approval_task_line_model_id': task_line_model.id,
            })
        template_line = self.env.ref('amr_approval.approval_template_line')
        template.approval_template_line_id = template_line
        return template, template_line

    def _create_runtime_task(self, name, user_ids=None, group_ids=None, request_approval_task_date=None):
        users = user_ids or self.env['res.users'].browse()
        groups = group_ids or self.env['res.groups'].browse()
        template, template_line = self._create_runtime_template_line('approval.instance')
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
        if request_approval_task_date:
            task_values['request_approval_task_date'] = request_approval_task_date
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
            line_values.update({'type_approval': 'multi_user', 'user_ids': [(6, 0, users.ids)]})
        else:
            line_values.update({'type_approval': 'multi_group', 'group_ids': [(6, 0, groups.ids)]})
        line = self.env['approval.task.line'].sudo().with_context(
            __skip_auto_register_approval_task_line_status=True,
        ).create(line_values)
        task.approval_res_id = line.id
        self.env['approval.task.user'].sudo().create_approval_task_user(task)
        return task, line

    def _waiting_action(self, user):
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        action = menu.action.sudo().read()[0]
        action['domain'] = safe_eval(action['domain'], {'uid': user.id})
        return action

    def test_user_with_feature_group_opens_per_user_waiting_approvals(self):
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Feature approver', 'login': 'feature_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        action = self._waiting_action(user)
        self.assertEqual(action['res_model'], 'approval.task.user')
        self.assertIn(
            self.env.ref('amr_approval.group_approval_task_user'), menu.groups_id
        )

    def test_user_cannot_read_another_users_approval_assignment(self):
        """The Odoo record rule filters searches and rejects direct reads of other users' assignments."""
        from odoo.exceptions import AccessError

        group = self.env.ref('amr_approval.group_approval_task_user')
        users = self.env['res.users'].with_context(no_reset_password=True)
        first = users.create({'name': 'First approver', 'login': 'first_approver',
                              'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])]})
        second = users.create({'name': 'Second approver', 'login': 'second_approver',
                               'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])]})
        assignments = self.env['approval.task.user'].sudo().create([
            {'name': 'Own', 'user_id': first.id},
            {'name': 'Private', 'user_id': second.id},
        ])
        own, other = assignments[0], assignments[1]
        visible = self.env['approval.task.user'].with_user(first).search([('id', 'in', assignments.ids)])
        self.assertEqual(visible, own)
        with self.assertRaises(AccessError):
            other.with_user(first).read(['name'])

    def test_feature_user_sees_only_new_waiting_menu(self):
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Menu approver', 'login': 'menu_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        menus = self.env['ir.ui.menu'].with_user(user)._visible_menu_ids()
        self.assertIn(self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu').id, menus)
        self.assertNotIn(self.env.ref('amr_approval.current_user_waiting_approval_menu').id, menus)

    def test_assignment_cannot_open_task_when_user_no_longer_has_approval_access(self):
        from odoo.exceptions import AccessError

        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Former approver', 'login': 'former_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        task = self.env['approval.task'].create({'name': 'Pending'})
        assignment = self.env['approval.task.user'].sudo().create({
            'name': 'Pending', 'user_id': user.id, 'task_id': task.id,
            'transaction_model_name': 'res.partner', 'transaction_id': user.partner_id.id,
        })
        with self.assertRaises(AccessError):
            assignment.with_user(user).action_approval_transaction()

    def test_show_detail_uses_workflow_recipients_when_legacy_users_are_empty(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Workflow approver', 'login': 'workflow_detail_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, feature.id])],
        })
        task, _line = self._create_runtime_task('Workflow task', user_ids=user)
        task.write({
            'user_ids': [(5, 0, 0)],
            'transaction_model_name': 'res.partner',
            'transaction_id': user.partner_id.id,
        })
        assignment = self.env['approval.task.user'].sudo().search([
            ('task_id', '=', task.id), ('user_id', '=', user.id),
        ], limit=1)
        self.assertTrue(assignment)
        detail = assignment.with_user(user).action_approval_transaction()
        self.assertEqual(detail['res_id'], user.partner_id.id)

    def test_task_access_handles_missing_line_returning_none(self):
        from unittest.mock import patch

        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Legacy approver', 'login': 'missing_line_approver',
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Task without a line', 'user_ids': [(6, 0, [user.id])],
        })
        with patch.object(type(task), 'get_approval_task_line', return_value=None):
            self.assertTrue(task.with_user(user).check_current_task_access())

    def test_opening_waiting_menu_does_not_create_missing_assignment(self):
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Existing approver', 'login': 'existing_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Existing task', 'user_ids': [(6, 0, [user.id])],
        })
        task._sync_recipient_assignments()
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        action = self._waiting_action(user)
        assignments = self.env[action['res_model']].with_user(user).search(action['domain'])
        self.assertNotIn(task, assignments.mapped('task_id'))

    def test_runtime_sync_does_not_use_legacy_user_or_group_recipients(self):
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Legacy runtime recipient', 'login': 'legacy_runtime_recipient',
        })
        group = self.env['res.groups'].create({'name': 'Legacy runtime group'})
        task = self.env['approval.task'].sudo().create({
            'name': 'Legacy fields are not runtime recipients',
            'user_ids': [(6, 0, [user.id])],
            'group_ids': [(6, 0, [group.id])],
        })
        task._sync_recipient_assignments()
        self.assertFalse(self.env['approval.task.user'].sudo().search([
            ('task_id', '=', task.id),
        ]))

    def test_waiting_action_has_button_to_open_document(self):
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Document approver', 'login': 'document_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        action = self._waiting_action(user)
        view = self.env['approval.task.user'].with_user(user).get_view(
            view_id=action['views'][0][0], view_type='tree')
        self.assertIn('action_approval_transaction', view['arch'])

    def test_user_without_feature_group_sees_original_waiting_menu(self):
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Legacy approver', 'login': 'legacy_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])],
        })
        menus = self.env['ir.ui.menu'].with_user(user)._visible_menu_ids()
        self.assertIn(self.env.ref('amr_approval.current_user_waiting_approval_menu').id, menus)
        self.assertNotIn(self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu').id, menus)

    def test_reopening_menu_does_not_duplicate_existing_task(self):
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Repeat approver', 'login': 'repeat_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Repeat task', 'user_ids': [(6, 0, [user.id])],
        })
        self.env['approval.task.user'].sudo().create_approval_task_user(task)
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        self._waiting_action(user)
        action = self._waiting_action(user)
        records = self.env['approval.task.user'].with_user(user).search(action['domain'])
        self.assertEqual(len(records.filtered(lambda record: record.task_id == task)), 1)

    def test_administrator_can_read_but_cannot_change_anothers_assignment(self):
        from odoo.exceptions import AccessError

        feature = self.env.ref('amr_approval.group_approval_task_user')
        admin_group = self.env.ref('base.group_system')
        users = self.env['res.users'].with_context(no_reset_password=True)
        admin = users.create({'name': 'Approval admin', 'login': 'approval_admin',
                              'groups_id': [(6, 0, [feature.id, admin_group.id])]})
        owner = users.create({'name': 'Assignment owner', 'login': 'assignment_owner',
                              'groups_id': [(6, 0, [feature.id, self.env.ref('base.group_user').id])]})
        assignment = self.env['approval.task.user'].sudo().create({'name': 'Owned', 'user_id': owner.id})
        self.assertEqual(assignment.with_user(admin).read(['name'])[0]['name'], 'Owned')
        with self.assertRaises(AccessError):
            with self.env.cr.savepoint():
                assignment.with_user(admin).write({'name': 'Changed'})
        with self.assertRaises(AccessError):
            with self.env.cr.savepoint():
                assignment.with_user(admin).unlink()

    def test_approver_can_open_document_and_completed_task_disappears(self):
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Document owner', 'login': 'document_owner_approval',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Document task', 'user_ids': [(6, 0, [user.id])],
            'transaction_model_name': 'res.partner', 'transaction_id': user.partner_id.id,
        })
        self.env['approval.task.user'].sudo().create_approval_task_user(task)
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        action = self._waiting_action(user)
        records = self.env['approval.task.user'].with_user(user).search(action['domain'])
        assignment = records.filtered(lambda item: item.task_id == task)
        self.assertEqual(len(assignment), 1)
        detail = assignment.action_approval_transaction()
        self.assertEqual(detail['res_model'], 'res.partner')
        self.assertEqual(detail['res_id'], user.partner_id.id)
        task.action_archive()
        action = self._waiting_action(user)
        self.assertNotIn(assignment.id, self.env['approval.task.user'].with_user(user).search(action['domain']).ids)

    def test_approver_can_approve_document_opened_from_menu(self):
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Workflow approver', 'login': 'workflow_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        model = self.env['ir.model']._get('approval.instance')
        line_model = self.env['ir.model']._get('approval.task.line')
        self.env['approval.template'].sudo().create({
            'model_id': model.id, 'approval_task_line_model_id': line_model.id,
            'state_field': 'transaction_status', 'state_waiting_approvals': 'waiting',
            'state_approved': 'approved', 'state_reject': 'rejected',
        })
        document = self.env['approval.instance'].sudo().create({'name': 'Document', 'transaction_status': 'waiting', 'transaction_model_name': 'res.partner', 'transaction_id': user.partner_id.id})
        instance = self.env['approval.instance'].sudo().create({
            'transaction_model_name': 'approval.instance', 'transaction_id': document.id, 'requester_id': user.id,
        })
        template, template_line = self._create_runtime_template_line('approval.instance')
        task = self.env['approval.task'].sudo().create({
            'name': 'Workflow task', 'approval_model': 'approval.task.line',
            'user_ids': [(6, 0, [user.id])],
            'transaction_model_name': 'approval.instance', 'transaction_id': document.id,
            'approval_instance_id': instance.id,
        })
        instance.approval_task_id = task
        line = self.env['approval.task.line'].sudo().with_context(
            __skip_auto_register_approval_task_line_status=True).create({
                'name': 'Approval', 'approval_instance_id': instance.id,
                'approval_task_id': task.id, 'transaction_model_name': 'approval.instance',
                'transaction_id': document.id, 'user_id': user.id,
                'type_approval': 'user', 'status_approval': 'waiting_approval',
            })
        line.user_id = user
        instance.approval_template_id = template
        instance.approval_template_line_id = template_line
        task.approval_res_id = line.id
        task._sync_recipient_assignments()
        action = self._waiting_action(user)
        assignment = self.env['approval.task.user'].with_user(user).search(action['domain']).filtered(lambda rec: rec.task_id == task)
        detail = assignment.action_approval_transaction()
        self.assertEqual(detail['res_id'], user.partner_id.id)
        instance.with_user(user).action_approve()
        self.assertEqual(line.status_approval, 'approved')
    def test_approver_can_reject_document_opened_from_menu(self):
        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Workflow approver', 'login': 'workflow_rejecter',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        model = self.env['ir.model']._get('approval.instance')
        line_model = self.env['ir.model']._get('approval.task.line')
        self.env['approval.template'].sudo().create({
            'model_id': model.id, 'approval_task_line_model_id': line_model.id,
            'state_field': 'transaction_status', 'state_waiting_approvals': 'waiting',
            'state_approved': 'approved', 'state_reject': 'rejected',
        })
        document = self.env['approval.instance'].sudo().create({'name': 'Document', 'transaction_status': 'waiting', 'transaction_model_name': 'res.partner', 'transaction_id': user.partner_id.id})
        instance = self.env['approval.instance'].sudo().create({
            'transaction_model_name': 'approval.instance', 'transaction_id': document.id, 'requester_id': user.id,
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Workflow task', 'user_ids': [(6, 0, [user.id])],
            'transaction_model_name': 'approval.instance', 'transaction_id': document.id,
            'approval_instance_id': instance.id,
        })
        self.env['approval.task.user'].sudo().create_approval_task_user(task)
        instance.approval_task_id = task
        line = self.env['approval.task.line'].sudo().with_context(
            __skip_auto_register_approval_task_line_status=True).create({
                'name': 'Approval', 'approval_instance_id': instance.id,
                'approval_task_id': task.id, 'transaction_model_name': 'approval.instance',
                'transaction_id': document.id, 'user_id': user.id,
                'type_approval': 'user', 'status_approval': 'waiting_approval',
            })
        action = self._waiting_action(user)
        assignment = self.env['approval.task.user'].with_user(user).search(action['domain']).filtered(lambda rec: rec.task_id == task)
        detail = assignment.action_approval_transaction()
        self.assertEqual(detail['res_id'], user.partner_id.id)
        instance.with_user(user).do_reject(reason="Needs revision")
        self.assertEqual(line.status_approval, 'rejected')

    def test_group_assigned_task_is_visible_only_to_group_member(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        approver_group = self.env['res.groups'].create({'name': 'Test approval group'})
        users = self.env['res.users'].with_context(no_reset_password=True)
        member = users.create({'name': 'Group member', 'login': 'group_member_test',
                               'groups_id': [(6, 0, [internal.id, feature.id, approver_group.id])]})
        outsider = users.create({'name': 'Group outsider', 'login': 'group_outsider_test',
                                 'groups_id': [(6, 0, [internal.id, feature.id])]})
        task = self.env['approval.task'].sudo().create({
            'name': 'Group task', 'group_ids': [(6, 0, [approver_group.id])],
        })
        self.env['approval.task.user'].sudo().create_approval_task_user(task)
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        member_action = self._waiting_action(member)
        member_tasks = self.env['approval.task.user'].with_user(member).search(member_action['domain']).mapped('task_id')
        outsider_action = self._waiting_action(outsider)
        outsider_tasks = self.env['approval.task.user'].with_user(outsider).search(outsider_action['domain']).mapped('task_id')
        self.assertIn(task, member_tasks)
        self.assertNotIn(task, outsider_tasks)

    def test_user_cannot_forge_or_modify_approval_assignments(self):
        from odoo.exceptions import AccessError

        feature = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Approver without assignment rights', 'login': 'no_assignment_write',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, feature.id])],
        })
        assignment = self.env['approval.task.user'].sudo().create({'name': 'Original', 'user_id': user.id})
        with self.assertRaises(AccessError):
            with self.env.cr.savepoint():
                assignment.with_user(user).write({'transaction_model_name': 'res.users', 'transaction_id': 1})
        with self.assertRaises(AccessError):
            with self.env.cr.savepoint():
                self.env['approval.task.user'].with_user(user).create({'user_id': user.id, 'name': 'Forged'})

    def test_opening_remote_assignment_uses_source_url(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Remote approver', 'login': 'remote_approver_test',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, feature.id])],
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Remote task', 'user_ids': [(6, 0, [user.id])],
            'source_remote': True, 'source_application': 'external', 'url': 'https://example.com/task',
        })
        self.env['approval.task.user'].sudo().create({
            'name': task.name, 'user_id': user.id, 'task_id': task.id,
            'source_remote': True, 'source_application': 'external', 'url': task.url,
        })
        action = self._waiting_action(user)
        assignment = self.env['approval.task.user'].with_user(user).search(action['domain']).filtered(lambda item: item.task_id == task)
        self.assertTrue(assignment.source_remote)
        self.assertEqual(assignment.source_application, 'external')
        self.assertEqual(assignment.action_approval_transaction()['url'], 'https://example.com/task')

    def test_menu_switches_when_feature_group_membership_changes(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Feature switch user', 'login': 'feature_switch_user',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])],
        })
        menus = self.env['ir.ui.menu'].with_user(user)
        old_menu = self.env.ref('amr_approval.current_user_waiting_approval_menu').id
        new_menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu').id
        self.assertIn(old_menu, menus._visible_menu_ids())
        user.write({'groups_id': [(4, feature.id)]})
        self.assertIn(new_menu, menus._visible_menu_ids())
        self.assertNotIn(old_menu, menus._visible_menu_ids())
        user.write({'groups_id': [(3, feature.id)]})
        self.assertIn(old_menu, menus._visible_menu_ids())
        self.assertNotIn(new_menu, menus._visible_menu_ids())

    def test_setting_enables_feature_group_for_internal_users(self):
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Settings user', 'login': 'feature_settings_user',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])],
        })
        settings = self.env['res.config.settings'].create({'group_approval_task_user': True})
        settings.execute()
        self.assertTrue(user.has_group('amr_approval.group_approval_task_user'))
        settings = self.env['res.config.settings'].create({'group_approval_task_user': False})
        settings.execute()
        self.assertFalse(user.has_group('amr_approval.group_approval_task_user'))

    def test_administrator_can_view_all_assignments_from_manager_menu(self):
        internal = self.env.ref('base.group_user')
        feature = self.env.ref('amr_approval.group_approval_task_user')
        admin_group = self.env.ref('base.group_system')
        users = self.env['res.users'].with_context(no_reset_password=True)
        admin = users.create({'name': 'Manager viewer', 'login': 'manager_viewer',
                              'groups_id': [(6, 0, [internal.id, admin_group.id])]})
        first = users.create({'name': 'Manager first', 'login': 'manager_first',
                              'groups_id': [(6, 0, [internal.id, feature.id])]})
        second = users.create({'name': 'Manager second', 'login': 'manager_second',
                               'groups_id': [(6, 0, [internal.id, feature.id])]})
        assignments = self.env['approval.task.user'].sudo().create([
            {'name': 'First', 'user_id': first.id}, {'name': 'Second', 'user_id': second.id},
        ])
        menu = self.env.ref('amr_approval.manager_approval_task_user_menu')
        self.assertIn(menu.id, self.env['ir.ui.menu'].with_user(admin)._visible_menu_ids())
        self.assertNotIn(menu.id, self.env['ir.ui.menu'].with_user(first)._visible_menu_ids())
        action = menu.action
        self.assertEqual(action.res_model, 'approval.task.user')
        visible = self.env['approval.task.user'].with_user(admin).search([('id', 'in', assignments.ids)])
        self.assertEqual(set(visible.ids), set(assignments.ids))
        self.assertFalse(self.env['approval.task.user'].with_user(admin).check_access_rights('write', raise_exception=False))

    def test_waiting_menu_uses_direct_user_window_action(self):
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        action = menu.action
        self.assertEqual(action._name, 'ir.actions.act_window')
        self.assertEqual(action.res_model, 'approval.task.user')
        self.assertEqual(action.domain, "[('user_id', '=', uid)]")

    def test_assignment_retains_start_and_completion_dates(self):
        from odoo import fields

        group = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'History approver', 'login': 'history_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, group.id])],
        })
        started = fields.Datetime.to_datetime('2025-01-02 09:00:00')
        task = self.env['approval.task'].sudo().create({
            'name': 'History task', 'user_ids': [(6, 0, [user.id])],
            'request_approval_task_date': started,
        })
        assignment = self.env['approval.task.user'].sudo().create_approval_task_user(task)
        self.assertEqual(assignment.assigned_date, started)
        self.assertFalse(assignment.done_date)
        task.action_archive()
        self.assertFalse(assignment.active)
        self.assertTrue(assignment.done_date)
        finished = assignment.done_date
        assignment.sudo().write({'description': 'Historical note'})
        self.assertEqual(assignment.done_date, finished)

    def test_manager_action_includes_completed_assignment_history(self):
        from odoo.tools.safe_eval import safe_eval

        admin = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'History administrator', 'login': 'history_administrator',
            'groups_id': [(6, 0, [self.env.ref('base.group_system').id])],
        })
        assignment = self.env['approval.task.user'].sudo().create({'name': 'Completed history', 'user_id': admin.id})
        assignment.action_archive()
        action = self.env.ref('amr_approval.manager_approval_task_user_menu').action.sudo().read()[0]
        context = safe_eval(action['context'])
        visible = self.env['approval.task.user'].with_user(admin).with_context(**context).search([('id', '=', assignment.id)])
        self.assertEqual(visible, assignment.with_user(admin))
        arch = self.env['approval.task.user'].with_user(admin).get_view(action['views'][0][0], 'tree')['arch']
        self.assertIn('assigned_date', arch)
        self.assertIn('done_date', arch)

    def test_task_assignment_is_created_when_requester_lacks_feature_group(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        users = self.env['res.users'].with_context(no_reset_password=True)
        requester = users.create({'name': 'Requester without feature', 'login': 'requester_without_feature',
                                  'groups_id': [(6, 0, [internal.id])]})
        approver = users.create({'name': 'Approver with feature', 'login': 'approver_with_feature',
                                 'groups_id': [(6, 0, [internal.id, feature.id])]})
        template, template_line = self._create_runtime_template_line('res.partner')
        instance = self.env['approval.instance'].sudo().create({
            'transaction_model_name': 'res.partner',
            'transaction_id': requester.partner_id.id,
            'approval_template_id': template.id,
            'approval_template_line_id': template_line.id,
        })
        approval_task_line = self.env['approval.task.line'].sudo().with_context(
            __skip_auto_register_approval_task_line_status=True,
        ).create({
            'name': 'Workflow approver line',
            'approval_instance_id': instance.id,
            'transaction_model_name': 'res.partner',
            'transaction_id': requester.partner_id.id,
            'type_approval': 'multi_user',
            'user_ids': [(6, 0, [approver.id])],
            'status_approval': 'waiting_approval',
        })
        task = self.env['approval.task'].with_user(requester).approval_setup(
            requester.partner_id.id, 'res.partner',
            approval_instance=instance,
            approval_template=template,
            approval_template_line=template_line,
            approval_task_line=approval_task_line,
            skip_send_notification=True,
        )
        approval_task_line.approval_task_id = task.id
        assignments = self.env['approval.task.user'].with_user(approver).search(
            self._waiting_action(approver)['domain']
        ).filtered(lambda assignment: assignment.task_id == task)
        self.assertEqual(len(assignments), 1)

    def test_recreating_assignments_keeps_one_active_record_per_recipient(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Idempotent approver', 'login': 'idempotent_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, feature.id])],
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Idempotent task', 'user_ids': [(6, 0, [user.id])],
        })
        assignments = self.env['approval.task.user'].sudo()
        assignments.create_approval_task_user(task)
        assignments.create_approval_task_user(task)
        self.assertEqual(assignments.search_count([('task_id', '=', task.id), ('user_id', '=', user.id)]), 1)

    def test_reassignment_creates_new_history_with_new_start_time(self):
        from odoo import fields

        feature = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Reassigned approver', 'login': 'reassigned_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, feature.id])],
        })
        started = fields.Datetime.to_datetime('2025-01-02 09:00:00')
        task = self.env['approval.task'].sudo().create({
            'name': 'Reassigned task', 'user_ids': [(6, 0, [user.id])],
            'request_approval_task_date': started,
        })
        model = self.env['approval.task.user'].sudo()
        old = model.create_approval_task_user(task)
        old.action_archive()
        new = model.create_approval_task_user(task)
        self.assertNotEqual(old.id, new.id)
        self.assertEqual(old.assigned_date, started)
        self.assertTrue(old.done_date)
        self.assertGreaterEqual(new.assigned_date, old.done_date)

    def test_administrator_can_backfill_pending_assignments_without_guessing_start(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        approver = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Historical approver', 'login': 'historical_backfill_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, feature.id])],
        })
        admin = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Backfill administrator', 'login': 'backfill_administrator',
            'groups_id': [(6, 0, [self.env.ref('base.group_system').id])],
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Historical waiting task', 'user_ids': [(6, 0, [approver.id])],
        })
        model = self.env['approval.task.user'].with_user(admin)
        model.action_backfill_pending_assignments()
        model.action_backfill_pending_assignments()
        assignments = self.env['approval.task.user'].with_user(approver).search([
            ('task_id', '=', task.id), ('user_id', '=', approver.id),
        ])
        self.assertEqual(len(assignments), 1)
        self.assertFalse(assignments.assigned_date)

    def test_backfill_rejects_non_administrator(self):
        from odoo.exceptions import AccessError

        feature = self.env.ref('amr_approval.group_approval_task_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Regular user', 'login': 'no_backfill_access',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id, feature.id])],
        })
        with self.assertRaises(AccessError):
            self.env['approval.task.user'].with_user(user).action_backfill_pending_assignments()

    def test_changing_task_recipients_updates_waiting_lists_and_preserves_history(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        users = self.env['res.users'].with_context(no_reset_password=True)
        old = users.create({'name': 'Previous approver', 'login': 'change_old_approver',
                            'groups_id': [(6, 0, [internal.id, feature.id])]})
        new = users.create({'name': 'New approver', 'login': 'change_new_approver',
                            'groups_id': [(6, 0, [internal.id, feature.id])]})
        task, line = self._create_runtime_task('Change recipients', user_ids=old)
        line.write({'user_ids': [(6, 0, [new.id])]})
        task.write({'user_ids': [(6, 0, [new.id])]})
        task.action_sync_recipient_assignments()
        Assignment = self.env['approval.task.user'].sudo()
        old_record = Assignment.with_context(active_test=False).search([
            ('task_id', '=', task.id), ('user_id', '=', old.id)])
        new_record = Assignment.search([('task_id', '=', task.id), ('user_id', '=', new.id)])
        self.assertEqual(len(old_record), 1)
        self.assertFalse(old_record.active)
        self.assertTrue(old_record.done_date)
        self.assertEqual(len(new_record), 1)
        self.assertTrue(new_record.assigned_date)

    def test_group_membership_change_updates_task_assignments(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        approver_group = self.env['res.groups'].create({'name': 'Dynamic approvers'})
        users = self.env['res.users'].with_context(no_reset_password=True)
        old = users.create({'name': 'Former group member', 'login': 'dynamic_old',
                            'groups_id': [(6, 0, [internal.id, feature.id, approver_group.id])]})
        new = users.create({'name': 'New group member', 'login': 'dynamic_new',
                            'groups_id': [(6, 0, [internal.id, feature.id])]})
        task, _line = self._create_runtime_task('Dynamic group task', group_ids=approver_group)
        approver_group.write({'users': [(3, old.id), (4, new.id)]})
        Assignment = self.env['approval.task.user'].sudo()
        old_record = Assignment.with_context(active_test=False).search([
            ('task_id', '=', task.id), ('user_id', '=', old.id)])
        new_record = Assignment.search([('task_id', '=', task.id), ('user_id', '=', new.id)])
        self.assertEqual(len(old_record), 1)
        self.assertFalse(old_record.active)
        self.assertTrue(old_record.done_date)
        self.assertEqual(len(new_record), 1)
        self.assertTrue(new_record.assigned_date)

    def test_user_group_changes_update_task_assignments(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        approver_group = self.env['res.groups'].create({'name': 'User form approvers'})
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'User form approver', 'login': 'user_form_approver',
            'groups_id': [(6, 0, [internal.id, feature.id])],
        })
        task, _line = self._create_runtime_task('User form group task', group_ids=approver_group)
        user.write({'groups_id': [(4, approver_group.id)]})
        Assignment = self.env['approval.task.user'].sudo()
        record = Assignment.search([('task_id', '=', task.id), ('user_id', '=', user.id)])
        self.assertEqual(len(record), 1)
        user.write({'groups_id': [(3, approver_group.id)]})
        self.assertFalse(record.active)
        self.assertTrue(record.done_date)

    def test_group_update_for_multiple_users_handles_existing_member(self):
        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        group = self.env['res.groups'].create({'name': 'Bulk approvers'})
        users = self.env['res.users'].with_context(no_reset_password=True)
        member = users.create({'name': 'Existing bulk member', 'login': 'bulk_member_old',
                               'groups_id': [(6, 0, [internal.id, feature.id, group.id])]})
        new = users.create({'name': 'New bulk member', 'login': 'bulk_member_new',
                            'groups_id': [(6, 0, [internal.id, feature.id])]})
        task, _line = self._create_runtime_task('Bulk task', group_ids=group)
        (member | new).write({'groups_id': [(4, group.id)]})
        assignment = self.env['approval.task.user'].sudo().search([
            ('task_id', '=', task.id), ('user_id', '=', new.id),
        ])
        self.assertEqual(len(assignment), 1)

    def test_first_group_member_added_later_starts_at_assignment_time(self):
        from odoo import fields

        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        group = self.env['res.groups'].create({'name': 'Late approvers'})
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Late approver', 'login': 'late_group_approver',
            'groups_id': [(6, 0, [internal.id, feature.id])],
        })
        task, _line = self._create_runtime_task(
            'Old task with new approver', group_ids=group,
            request_approval_task_date=fields.Datetime.to_datetime('2025-01-02 09:00:00'),
        )
        before = fields.Datetime.now()
        group.write({'users': [(4, user.id)]})
        assignment = self.env['approval.task.user'].sudo().search([
            ('task_id', '=', task.id), ('user_id', '=', user.id),
        ])
        self.assertEqual(len(assignment), 1)
        self.assertGreaterEqual(assignment.assigned_date, before)

    def test_approver_cannot_open_document_blocked_by_record_rule(self):
        from odoo.exceptions import AccessError

        feature = self.env.ref('amr_approval.group_approval_task_user')
        internal = self.env.ref('base.group_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Restricted approver', 'login': 'restricted_document_approver',
            'groups_id': [(6, 0, [internal.id, feature.id])],
        })
        document = self.env['res.partner'].sudo().create({'name': 'Restricted document'})
        self.env['ir.rule'].sudo().create({
            'name': 'Test restricted document', 'model_id': self.env['ir.model']._get('res.partner').id,
            'domain_force': "[('id', '!=', %d)]" % document.id,
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Restricted task', 'user_ids': [(6, 0, [user.id])],
            'transaction_model_name': 'res.partner', 'transaction_id': document.id,
        })
        assignment = self.env['approval.task.user'].sudo().create_approval_task_user(task)
        with self.assertRaises(AccessError):
            assignment.with_user(user).action_approval_transaction()

    def test_assignment_aging_uses_assignment_and_completion_dates(self):
        from unittest.mock import patch
        from odoo import fields

        Assignment = self.env['approval.task.user'].sudo()
        active = Assignment.create({'name': 'Active aging', 'assigned_date': '2025-01-01 09:00:00'})
        completed = Assignment.create({'name': 'Completed aging', 'active': False,
                                       'assigned_date': '2025-01-01 09:00:00',
                                       'done_date': '2025-01-04 09:00:00'})
        unknown = Assignment.create({'name': 'Unknown aging', 'active': False,
                                     'assigned_date': '2025-01-01 09:00:00'})
        with patch.object(fields.Datetime, 'now', return_value=fields.Datetime.to_datetime('2025-01-10 09:00:00')):
            self.assertEqual(active.aging, 9)
            self.assertEqual(completed.aging, 3)
            self.assertFalse(unknown.aging_display)

    def test_waiting_and_manager_actions_have_search_views(self):
        for xmlid in ('current_user_waiting_approval_task_user_action', 'approval_task_user_manager_action'):
            action = self.env.ref('amr_approval.' + xmlid)
            self.assertEqual(action.search_view_id.model, 'approval.task.user')
            arch = self.env['approval.task.user'].get_view(action.search_view_id.id, 'search')['arch']
            self.assertIn('requester_id', arch)
            self.assertIn('company_id', arch)

    def test_manager_search_filters_active_and_completed_assignments(self):
        from lxml import etree
        from odoo.tools.safe_eval import safe_eval

        Assignment = self.env['approval.task.user'].sudo()
        active = Assignment.create({'name': 'Active filter example'})
        completed = Assignment.create({'name': 'Completed filter example', 'active': False})
        action = self.env.ref('amr_approval.approval_task_user_manager_action')
        arch = Assignment.get_view(action.search_view_id.id, 'search')['arch']
        root = etree.fromstring(arch)
        context = safe_eval(action.context)
        records = Assignment.with_context(**context)
        for name, expected, excluded in (
            ('active_assignments', active, completed),
            ('completed_assignments', completed, active),
        ):
            domain = safe_eval(root.xpath("//filter[@name='%s']" % name)[0].get('domain'))
            result = records.search(domain + [('id', 'in', (active | completed).ids)])
            self.assertIn(expected, result)
            self.assertNotIn(excluded, result)

    def test_obsolete_waiting_server_action_is_removed(self):
        menu = self.env.ref('amr_approval.current_user_waiting_approval_task_user_menu')
        self.assertEqual(menu.action._name, 'ir.actions.act_window')
        self.assertFalse(self.env.ref(
            'amr_approval.current_user_waiting_approval_task_user_server_action',
            raise_if_not_found=False,
        ))

    def test_backfill_starts_after_supplied_task_id(self):
        approver = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Resume backfill approver', 'login': 'resume_backfill_approver',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id,
                                  self.env.ref('amr_approval.group_approval_task_user').id])],
        })
        tasks = self.env['approval.task'].sudo().create([
            {'name': name, 'user_ids': [(6, 0, [approver.id])]}
            for name in ('Before cursor', 'At cursor', 'After cursor')
        ])
        self.env['approval.task.user'].action_backfill_pending_assignments(last_id=tasks[1].id)
        assignments = self.env['approval.task.user'].sudo().search([
            ('task_id', 'in', tasks.ids), ('user_id', '=', approver.id),
        ])
        self.assertEqual(assignments.mapped('task_id'), tasks[2])
