from datetime import timedelta

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase, tagged


@tagged('post_install', '-at_install')
class TestUserDelegationSearch(TransactionCase):
    def _demo_approval_document(self):
        return self.env['approval.document'].sudo().create({
            'name': 'Demo Approval',
            'code': 'delegation_demo_approval',
            'model_id': self.env['ir.model']._get('approval.demo').id,
        })

    def _delegated_approval(self, suffix):
        internal = self.env.ref('base.group_user')
        feature = self.env.ref('amr_approval.group_approval_task_user')
        users = self.env['res.users'].with_context(no_reset_password=True)
        delegator, delegate = users.create([
            {'name': 'Delegator', 'login': 'delegator_e2e_' + suffix,
             'groups_id': [(6, 0, [internal.id, feature.id])]},
            {'name': 'Delegate', 'login': 'delegate_e2e_' + suffix,
             'groups_id': [(6, 0, [internal.id, feature.id])]},
        ])
        today = fields.Date.today()
        delegation = self.env['user.delegation'].sudo().create({
            'delegator_id': delegator.id, 'delegatee_id': delegate.id,
            'start_date': today, 'end_date': today, 'state': 'active',
        })
        template = self.env['approval.template'].sudo().create({
            'model_id': self.env['ir.model']._get('approval.instance').id,
            'approval_task_line_model_id': self.env['ir.model']._get('approval.task.line').id,
            'state_field': 'transaction_status', 'state_waiting_approvals': 'waiting',
            'state_approved': 'approved', 'state_rejected': 'rejected',
        })
        template_line = self.env.ref('amr_approval.approval_template_line')
        template.approval_template_line_id = template_line
        document = self.env['approval.instance'].sudo().create({
            'name': 'Delegated workflow', 'transaction_status': 'waiting',
            'transaction_model_name': 'res.partner', 'transaction_id': delegator.partner_id.id,
        })
        instance = self.env['approval.instance'].sudo().create({
            'transaction_model_name': 'approval.instance', 'transaction_id': document.id,
            'requester_id': delegator.id,
        })
        task = self.env['approval.task'].sudo().create({
            'name': 'Delegated task', 'user_ids': [(6, 0, delegator.ids)],
            'approval_model': 'approval.task.line',
            'transaction_model_name': 'approval.instance', 'transaction_id': document.id,
            'approval_instance_id': instance.id, 'company_id': self.env.company.id,
        })
        instance.approval_task_id = task
        line = self.env['approval.task.line'].sudo().with_context(
            __skip_auto_register_approval_task_line_status=True).create({
                'name': 'Delegated line', 'approval_instance_id': instance.id,
                'approval_task_id': task.id, 'transaction_model_name': 'approval.instance',
                'transaction_id': document.id, 'user_ids': [(6, 0, delegator.ids)],
                'type_approval': 'multi_user', 'status_approval': 'waiting_approval',
            })
        task.approval_res_id = line.id
        self.env['approval.task.user'].sudo().create_approval_task_user(task)
        assignment = self.env['approval.task.user'].with_user(delegate).search([
            ('task_id', '=', task.id), ('user_id', '=', delegate.id),
        ])
        return delegator, delegate, delegation, document, instance, task, line, assignment

    def test_delegate_can_open_waiting_assignment(self):
        delegator, _delegate, _delegation, _document, _instance, _task, _line, assignment = self._delegated_approval('open')
        self.assertEqual(len(assignment), 1)
        action = assignment.action_approval_transaction()
        self.assertEqual(action['res_model'], 'res.partner')
        self.assertEqual(action['res_id'], delegator.partner_id.id)

    def test_delegated_approve_links_actor_assignment_to_audit(self):
        delegator, delegate, delegation, document, instance, _task, line, assignment = self._delegated_approval('approve')
        self.assertEqual(len(assignment), 1)
        self.assertEqual(assignment.action_approval_transaction()['res_id'], delegator.partner_id.id)
        instance.with_user(delegate).action_approve()
        self.assertEqual(line.status_approval, 'approved')
        audit = self.env['approval.audit.log'].sudo().search([
            ('transaction_model_name', '=', 'approval.instance'), ('transaction_id', '=', document.id),
            ('action_type', '=', 'approve'),
        ])
        self.assertEqual(len(audit), 1)
        self.assertEqual(audit.user_id, delegate)
        self.assertEqual(audit.delegator_user_id, delegator)
        self.assertEqual(audit.user_delegation_id, delegation)
        self.assertEqual(audit.approval_task_user_id, assignment)

    def test_delegated_reject_links_actor_assignment_to_audit(self):
        delegator, delegate, delegation, document, instance, _task, line, assignment = self._delegated_approval('reject')
        self.assertEqual(len(assignment), 1)
        self.assertEqual(assignment.action_approval_transaction()['res_id'], delegator.partner_id.id)
        instance.with_user(delegate).do_reject(reason='Needs revision')
        self.assertEqual(line.status_approval, 'rejected')
        audit = self.env['approval.audit.log'].sudo().search([
            ('transaction_model_name', '=', 'approval.instance'), ('transaction_id', '=', document.id),
            ('action_type', '=', 'reject'),
        ])
        self.assertEqual(len(audit), 1)
        self.assertEqual(audit.user_id, delegate)
        self.assertEqual(audit.delegator_user_id, delegator)
        self.assertEqual(audit.user_delegation_id, delegation)
        self.assertEqual(audit.approval_task_user_id, assignment)

    def test_revoked_or_expired_delegation_cannot_open_assignment(self):
        _delegator, delegate, delegation, _document, instance, _task, _line, assignment = self._delegated_approval('revoked')
        self.assertEqual(len(assignment), 1)
        delegation.action_button_revoke()
        self.assertFalse(self.env['approval.task.user'].with_user(delegate).search([('id', '=', assignment.id)]))
        self.assertTrue(assignment.sudo().with_context(active_test=False).done_date)
        with self.assertRaises(AccessError):
            assignment.action_approval_transaction()
        with self.assertRaises(UserError):
            instance.with_user(delegate).action_approve()
        with self.assertRaises(UserError):
            instance.with_user(delegate).do_reject(reason='Needs revision')

    def test_expired_delegation_is_removed_from_waiting_list_by_cron(self):
        _delegator, delegate, delegation, _document, _instance, _task, _line, assignment = self._delegated_approval('expired')
        yesterday = fields.Date.today() - timedelta(days=1)
        delegation.write({'start_date': yesterday, 'end_date': yesterday})
        self.env['user.delegation'].sudo().cron_update_delegation_state()
        self.assertEqual(delegation.state, 'expired')
        self.assertFalse(self.env['approval.task.user'].with_user(delegate).search([('id', '=', assignment.id)]))
        self.assertTrue(assignment.sudo().with_context(active_test=False).done_date)

    def test_revoking_one_overlapping_delegation_keeps_other_assignment(self):
        delegator, delegate, first, document, instance, task, line, first_assignment = self._delegated_approval('overlap')
        second_delegator = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Second delegator', 'login': 'delegator_e2e_overlap_second',
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])],
        })
        today = fields.Date.today()
        second = self.env['user.delegation'].sudo().create({
            'delegator_id': second_delegator.id, 'delegatee_id': delegate.id,
            'start_date': today, 'end_date': today, 'state': 'active',
        })
        task.write({'user_ids': [(4, second_delegator.id)]})
        line.with_context(__skip_auto_register_approval_task_line_status=True).write({
            'type_approval': 'multi_user', 'user_ids': [(6, 0, (delegator | second_delegator).ids)],
        })
        task.action_sync_recipient_assignments()
        assignments = self.env['approval.task.user'].with_user(delegate).search([('task_id', '=', task.id)])
        self.assertEqual(set(assignments.mapped('delegation_id').ids), {first.id, second.id})
        first.action_button_revoke()
        remaining = self.env['approval.task.user'].with_user(delegate).search([('task_id', '=', task.id)])
        self.assertEqual(remaining.mapped('delegation_id'), second)
        self.assertFalse(first_assignment.sudo().with_context(active_test=False).active)
        self.assertTrue(remaining.action_approval_transaction())
        instance.with_user(delegate).action_approve()
        audit = self.env['approval.audit.log'].sudo().search([
            ('transaction_model_name', '=', 'approval.instance'), ('transaction_id', '=', document.id),
            ('action_type', '=', 'approve'),
        ])
        self.assertEqual(audit.approval_task_user_id, remaining)
        self.assertEqual(audit.delegator_user_id, second_delegator)

    def test_new_delegation_creates_new_assignment_for_existing_task(self):
        delegator, delegate, first, _document, _instance, task, _line, old = self._delegated_approval('reassign')
        first.action_button_revoke()
        today = fields.Date.today()
        second = self.env['user.delegation'].sudo().create({
            'delegator_id': delegator.id, 'delegatee_id': delegate.id,
            'start_date': today, 'end_date': today, 'state': 'active',
        })
        current = self.env['approval.task.user'].with_user(delegate).search([('task_id', '=', task.id)])
        self.assertEqual(len(current), 1)
        self.assertEqual(current.delegation_id, second)
        self.assertNotEqual(current, old)
        self.assertTrue(old.sudo().with_context(active_test=False).done_date)

    def test_cron_activates_prepared_delegation_for_existing_task(self):
        delegator, delegate, first, _document, _instance, task, _line, old = self._delegated_approval('prepared')
        first.action_button_revoke()
        today = fields.Date.today()
        prepared = self.env['user.delegation'].sudo().create({
            'delegator_id': delegator.id, 'delegatee_id': delegate.id,
            'start_date': today, 'end_date': today, 'state': 'prepared',
        })
        self.assertFalse(self.env['approval.task.user'].with_user(delegate).search([('task_id', '=', task.id)]))
        self.env['user.delegation'].sudo().cron_update_delegation_state()
        self.assertEqual(prepared.state, 'active')
        current = self.env['approval.task.user'].with_user(delegate).search([('task_id', '=', task.id)])
        self.assertEqual(current.delegation_id, prepared)
        self.assertNotEqual(current, old)

    def test_delegation_does_not_grant_access_outside_task_company(self):
        _delegator, delegate, _delegation, _document, instance, task, _line, assignment = self._delegated_approval('company')
        other_company = self.env['res.company'].sudo().create({'name': 'Other delegation company'})
        delegate.sudo().write({'company_id': other_company.id, 'company_ids': [(6, 0, other_company.ids)]})
        self.assertFalse(task.with_user(delegate).check_current_task_access(raise_exception=False))
        self.assertFalse(self.env['approval.task.user'].with_user(delegate).search([('id', '=', assignment.id)]))
        self.assertTrue(assignment.sudo().with_context(active_test=False).done_date)
        with self.assertRaises(AccessError):
            assignment.action_approval_transaction()
        with self.assertRaises(UserError):
            instance.with_user(delegate).action_approve()
        delegate.sudo().write({'company_id': task.company_id.id, 'company_ids': [(6, 0, task.company_id.ids)]})
        restored = self.env['approval.task.user'].with_user(delegate).search([('task_id', '=', task.id)])
        self.assertEqual(len(restored), 1)
        self.assertNotEqual(restored, assignment)

    def test_delegation_company_must_match_task_company(self):
        delegator, delegate, delegation, _document, instance, task, _line, assignment = self._delegated_approval('delegation_company')
        other_company = self.env['res.company'].sudo().create({'name': 'Delegation restricted company'})
        (delegator | delegate).sudo().write({'company_ids': [(4, other_company.id)]})
        delegation.write({'company_id': other_company.id})
        self.assertFalse(task.with_user(delegate).check_current_task_access(raise_exception=False))
        self.assertFalse(self.env['approval.task.user'].with_user(delegate).search([('id', '=', assignment.id)]))
        with self.assertRaises(UserError):
            instance.with_user(delegate).action_approve()

    def test_document_limited_delegation_cannot_open_unlisted_document(self):
        _delegator, delegate, delegation, _document, instance, _task, _line, assignment = self._delegated_approval('restricted')
        delegation.write({
            'document_option': 'selected',
            'document_ids': [(6, 0, self._demo_approval_document().ids)],
        })
        with self.assertRaises(AccessError):
            assignment.action_approval_transaction()
        with self.assertRaises(UserError):
            instance.with_user(delegate).action_approve()
        with self.assertRaises(UserError):
            instance.with_user(delegate).do_reject(reason='Needs revision')

    def test_document_limited_delegation_allows_listed_document(self):
        delegator, delegate, delegation, _document, instance, task, line, assignment = self._delegated_approval('listed')
        approval_document = self.env['approval.document'].sudo().create({
            'name': 'Delegated document', 'code': 'delegation_allowed_document',
            'model_id': self.env['ir.model']._get('approval.instance').id,
        })
        task.write({'approval_document_id': approval_document.id})
        instance.write({'approval_document_id': approval_document.id})
        delegation.write({'document_option': 'selected', 'document_ids': [(6, 0, approval_document.ids)]})
        self.assertEqual(assignment.action_approval_transaction()['res_id'], delegator.partner_id.id)
        instance.with_user(delegate).action_approve()
        self.assertEqual(line.status_approval, 'approved')

    def test_filters_accept_recordsets_and_use_existing_group_and_document_fields(self):
        users = self.env['res.users'].with_context(no_reset_password=True)
        internal = self.env.ref('base.group_user')
        group = self.env.ref('amr_approval.group_approval_task_user')
        delegators = users.create([
            {'name': 'Delegator A', 'login': 'delegator_search_a', 'groups_id': [(6, 0, [internal.id, group.id])]},
            {'name': 'Delegator B', 'login': 'delegator_search_b', 'groups_id': [(6, 0, [internal.id])]},
        ])
        delegatees = users.create([
            {'name': 'Delegate A', 'login': 'delegate_search_a', 'groups_id': [(6, 0, [internal.id])]},
            {'name': 'Delegate B', 'login': 'delegate_search_b', 'groups_id': [(6, 0, [internal.id])]},
        ])
        document = self._demo_approval_document()
        today = fields.Date.today()
        model = self.env['user.delegation'].sudo()
        common = {'start_date': today - timedelta(days=1), 'end_date': today + timedelta(days=1), 'state': 'active'}
        selected = model.create(dict(common, delegator_id=delegators[0].id, delegatee_id=delegatees[0].id,
                                     document_option='selected', document_ids=[(6, 0, document.ids)]))
        all_documents = model.create(dict(common, delegator_id=delegators[1].id, delegatee_id=delegatees[1].id))
        result = model.get_all_delegations(delegator_id=delegators, delegatee_id=delegatees,
                                           group_id=group, company_id=self.env.company, document_id=document)
        self.assertEqual(result, selected)
        self.assertEqual(model.get_all_delegations(delegator_id=delegators.ids, delegatee_id=delegatees[1].id,
                                                    document_id=document), all_documents)
        other_document = self.env['approval.document'].sudo().create({
            'name': 'Other document', 'code': 'delegation_search_other',
            'model_id': self.env.ref('base.model_res_partner').id,
        })
        self.assertEqual(model.get_all_delegations(delegator_id=delegators, document_id=other_document), all_documents)
        model.create({'delegator_id': delegators[0].id, 'delegatee_id': delegatees[1].id,
                      'start_date': today - timedelta(days=3), 'end_date': today - timedelta(days=2),
                      'state': 'active'})
        self.assertEqual(model.get_all_delegations(delegator_id=delegators[0]), selected)
        self.assertFalse(model.get_all_delegations(delegator_id=users.browse()))
        self.assertFalse(model.get_all_delegations(delegatee_id=[]))
