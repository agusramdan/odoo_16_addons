from lxml import etree

from odoo import fields
from odoo.exceptions import AccessError, UserError
from odoo.tests.common import TransactionCase, tagged
from odoo.addons.amr_approval_demo.hooks import pre_init_hook
from odoo.tools.safe_eval import safe_eval


@tagged('post_install', '-at_install')
class TestApprovalDemo(TransactionCase):
    def test_install_hook_transfers_legacy_configuration_xmlids(self):
        template = self.env.ref('amr_approval_demo.approval_demo_template')
        document = self.env.ref('amr_approval_demo.approval_demo_document')
        self.env.cr.execute("""
            UPDATE ir_model_data
               SET module = 'amr_approval'
             WHERE module = 'amr_approval_demo'
               AND name IN ('approval_demo_template', 'approval_demo_document')
        """)
        self.env.invalidate_all()

        pre_init_hook(self.env.cr)
        self.env.invalidate_all()

        self.assertEqual(self.env.ref('amr_approval_demo.approval_demo_template'), template)
        self.assertEqual(self.env.ref('amr_approval_demo.approval_demo_document'), document)

    def _make_demo_users(self):
        group = self.env.ref('amr_approval.group_approval_demo')
        internal = self.env.ref('base.group_user')
        users = self.env['res.users'].with_context(no_reset_password=True)
        return [users.create({'name': name, 'login': login,
                              'groups_id': [(6, 0, [internal.id, group.id])]})
                for name, login in [('Requester', 'flow_requester'),
                                    ('Approver', 'flow_approver'),
                                    ('Replacement', 'flow_replacement')]]

    def _create_demo(self, requester, name, approver=None):
        approver = approver or requester
        self.env.ref('amr_approval_demo.approval_demo_template').write({
            'code': "response['approval_line'] = [{'type_approval': 'user', 'user_id': %s}]" % approver.id,
        })
        return self.env['approval.demo'].with_user(requester).create({'name': name})






    def test_audit_uses_delegation_to_disambiguate_actor_assignment(self):
        requester, actor, another = self._make_demo_users()
        task = self.env['approval.task'].sudo().create({'name': 'Delegated task'})
        delegations = self.env['user.delegation'].sudo()
        today = fields.Date.today()
        first = delegations.create({'delegator_id': requester.id, 'delegatee_id': actor.id,
                                    'start_date': today, 'end_date': today})
        second = delegations.create({'delegator_id': another.id, 'delegatee_id': actor.id,
                                     'start_date': today, 'end_date': today})
        assignments = self.env['approval.task.user'].sudo()
        one = assignments.create({'task_id': task.id, 'user_id': actor.id, 'user_type': 'delegate',
                                  'delegation_id': first.id, 'delegator_id': requester.id})
        assignments.create({'task_id': task.id, 'user_id': actor.id, 'user_type': 'delegate',
                            'delegation_id': second.id, 'delegator_id': another.id})
        logs = self.env['approval.audit.log']
        log = logs.create_audit_log(action_type='approve', approval_task=task,
                                    user_execution=actor, user_delegation=first)
        self.assertEqual(log.approval_task_user_id, one)
        self.assertEqual(log.user_id, actor)
        self.assertEqual(log.delegator_user_id, requester)
        self.assertEqual(log.delegatee_user_id, actor)
        ambiguous = logs.create_audit_log(action_type='reject', approval_task=task, user_execution=actor)
        self.assertFalse(ambiguous.approval_task_user_id)


    def test_feature_can_be_disabled_and_reenabled_without_losing_documents(self):
        internal = self.env.ref('base.group_user')
        user = self.env['res.users'].with_context(no_reset_password=True).create({
            'name': 'Feature toggle user', 'login': 'feature_toggle_user',
            'groups_id': [(6, 0, [internal.id])],
        })
        settings = self.env['res.config.settings']
        settings.create({'group_approval_demo': True}).execute()
        demo = self.env['approval.demo'].with_user(user).create({'name': 'Persistent demo'})
        settings.create({'group_approval_demo': False}).execute()
        with self.assertRaises(AccessError):
            self.env['approval.demo'].with_user(user).browse(demo.id).read(['name'])
        settings.create({'group_approval_demo': True}).execute()
        self.assertEqual(demo.with_user(user).read(['name'])[0]['name'], 'Persistent demo')

    def test_approval_buttons_are_generated_from_document_configuration(self):
        form = self.env.ref('amr_approval.view_approval_demo_form')
        template = self.env.ref('amr_approval_demo.approval_demo_template')
        document = self.env.ref('amr_approval_demo.approval_demo_document')
        self.assertEqual(document.view_id, form)
        self.assertFalse(template.generate_view_id)
        self.assertFalse(etree.fromstring(form.arch_db).xpath('//button'))
        generated = etree.fromstring(document.generate_view_id.arch_db)
        buttons = generated.xpath('//button[@name="approval_action"]')
        self.assertEqual(
            {button.get('context') for button in buttons},
            {"{'approval_action':'request_approval'}", "{'approval_action':'approve'}",
             "{'approval_action':'reject'}", "{'approval_action':'reset_to_draft'}"},
        )
        combined = self.env['approval.demo'].get_view(view_id=form.id, view_type='form')
        self.assertEqual(len(etree.fromstring(combined['arch']).xpath('//button[@name="approval_action"]')), 4)

    def test_template_configures_demo_approver(self):
        requester, approver, _replacement = self._make_demo_users()
        feature_group = self.env.ref('amr_approval.group_approval_task_user')
        approver.write({'groups_id': [(4, feature_group.id)]})
        self.assertNotIn(feature_group, requester.groups_id)

        demo = self._create_demo(requester, 'Template approver', approver)
        demo.action_request_approval()
        task = self.env['approval.task'].sudo().search([
            ('transaction_model_name', '=', 'approval.demo'), ('transaction_id', '=', demo.id),
        ])
        self.assertTrue(task)
        task_line = self.env[task.approval_model].browse(task.approval_res_id)
        self.assertEqual(task_line.user_id, approver)

        assignments = self.env['approval.task.user'].sudo().search([
            ('task_id', '=', task.id), ('user_id', '=', approver.id), ('active', '=', True),
        ])
        self.assertEqual(assignments.mapped('user_id'), approver)

    def test_only_demo_group_can_access_demo_documents(self):
        group = self.env.ref('amr_approval.group_approval_demo')
        internal = self.env.ref('base.group_user')
        users = self.env['res.users'].with_context(no_reset_password=True)
        member = users.create({'name': 'Demo member', 'login': 'demo_member',
                               'groups_id': [(6, 0, [internal.id, group.id])]})
        outsider = users.create({'name': 'Demo outsider', 'login': 'demo_outsider',
                                 'groups_id': [(6, 0, [internal.id])]})
        demo = self.env['approval.demo'].with_user(member).create({'name': 'Demo document'})
        self.assertEqual(demo.name, 'Demo document')
        with self.assertRaises(AccessError):
            self.env['approval.demo'].with_user(outsider).search([])

    def test_demo_menu_is_visible_only_to_feature_group(self):
        group = self.env.ref('amr_approval.group_approval_demo')
        internal = self.env.ref('base.group_user')
        users = self.env['res.users'].with_context(no_reset_password=True)
        member = users.create({'name': 'Demo menu member', 'login': 'demo_menu_member',
                               'groups_id': [(6, 0, [internal.id, group.id])]})
        outsider = users.create({'name': 'Demo menu outsider', 'login': 'demo_menu_outsider',
                                 'groups_id': [(6, 0, [internal.id])]})
        menu = self.env.ref('amr_approval.approval_demo_menu')
        self.assertIn(menu.id, self.env['ir.ui.menu'].with_user(member)._visible_menu_ids())
        self.assertNotIn(menu.id, self.env['ir.ui.menu'].with_user(outsider)._visible_menu_ids())
        self.assertEqual(menu.action.res_model, 'approval.demo')
