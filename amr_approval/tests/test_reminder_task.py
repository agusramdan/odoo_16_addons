from datetime import timedelta

from lxml import etree
from odoo import fields
from odoo.exceptions import AccessError, ValidationError
from odoo.tests.common import TransactionCase, tagged
from odoo.tools import mute_logger


@tagged('post_install', '-at_install')
class TestReminderTask(TransactionCase):

    def _make_approval_template(self, reminder_interval_number):
        templates = self.env['approval.template'].sudo()
        template = templates.search([('model_id.model', '=', 'approval.demo')], limit=1)
        values = {
            'reminder_interval_number': reminder_interval_number,
            'reminder_interval_type': 'days',
        }
        if template:
            template.write(values)
            return template
        return templates.create({
            **values,
            'model_id': self.env['ir.model']._get('approval.demo').id,
            'approval_task_line_model_id': self.env['ir.model']._get('approval.task.line').id,
            'state_field': 'state',
            'state_waiting_approvals': 'waiting_approval',
            'state_approved': 'approved',
            'state_rejected': 'rejected',
        })

    def _make_user(self, login):
        return self.env['res.users'].with_context(no_reset_password=True).create({
            'name': login,
            'login': login,
            'groups_id': [(6, 0, [self.env.ref('base.group_user').id])],
        })

    def _make_assignment(self, name, user, reminder_next_datetime, active=True, notification=True,
                        approval_instance=None):
        task_values = {'name': name}
        if approval_instance:
            task_values['approval_instance_id'] = approval_instance.id
        task = self.env['approval.task'].sudo().create(task_values)
        return self.env['approval.task.user'].sudo().create({
            'task_id': task.id,
            'user_id': user.id,
            'name': name,
            'document': 'Approval',
            'description': 'Approval needs review',
            'url': '/web#id=%s' % task.id,
            'requester_id': self.env.user.id,
            'active': active,
            'notification': notification,
            'reminder_next_datetime': reminder_next_datetime,
        })

    def _select_reminder_action(self, code):
        model = self.env['ir.model'].search([('model', '=', 'reminder.task')], limit=1)
        action = self.env['ir.actions.server'].create({
            'name': 'Test reminder action',
            'model_id': model.id,
            'state': 'code',
            'code': code,
        })
        self.env['res.config.settings'].create({
            'reminder_server_action_id': action.id,
        }).execute()
        return action

    def test_reminder_task_line_links_assignment_source(self):
        task = self.env['approval.task'].sudo().create({'name': 'Reminder source task'})
        assignment = self.env['approval.task.user'].sudo().create({
            'task_id': task.id,
            'user_id': self.env.user.id,
            'name': 'APR-REM-001',
            'notification': True,
        })
        reminder = self.env['reminder.task'].sudo().create({
            'receiver_id': self.env.user.id,
        })

        line = self.env['reminder.task.line'].sudo().create({
            'reminder_task_id': reminder.id,
            'approval_task_user_id': assignment.id,
            'name': assignment.name,
            'document': 'Approval',
        })

        self.assertEqual(line.approval_task_user_id, assignment)
        self.assertEqual(reminder.reminder_task_line_ids, line)
        self.assertEqual(line.name, 'APR-REM-001')

    def test_settings_rejects_action_for_another_model(self):
        approval_task_model = self.env['ir.model'].search([
            ('model', '=', 'approval.task'),
        ], limit=1)
        action = self.env['ir.actions.server'].create({
            'name': 'Wrong model reminder action',
            'model_id': approval_task_model.id,
            'state': 'code',
            'code': 'pass',
        })

        with self.assertRaises(ValidationError):
            self.env['res.config.settings'].create({
                'reminder_server_action_id': action.id,
            })

    def test_cron_groups_due_assignments_per_receiver_and_runs_action(self):
        receiver_a = self._make_user('reminder_receiver_a')
        receiver_b = self._make_user('reminder_receiver_b')
        now = fields.Datetime.from_string(fields.Datetime.now())
        due_at = fields.Datetime.to_string(now - timedelta(days=1))
        future_at = fields.Datetime.to_string(now + timedelta(days=1))
        due_a1 = self._make_assignment('APR-REM-A1', receiver_a, due_at)
        due_a2 = self._make_assignment('APR-REM-A2', receiver_a, due_at)
        due_b1 = self._make_assignment('APR-REM-B1', receiver_b, due_at)
        future = self._make_assignment('APR-REM-FUTURE', receiver_a, future_at)
        inactive = self._make_assignment('APR-REM-INACTIVE', receiver_a, due_at, active=False)
        no_notification = self._make_assignment(
            'APR-REM-NOTIFY-OFF', receiver_a, due_at, notification=False,
        )
        missing_receiver_task = self.env['approval.task'].sudo().create({
            'name': 'Reminder assignment without receiver',
        })
        missing_receiver = self.env['approval.task.user'].sudo().create({
            'task_id': missing_receiver_task.id,
            'name': 'APR-REM-NO-RECEIVER',
            'notification': True,
            'reminder_next_datetime': due_at,
        })
        missing_task = self.env['approval.task.user'].sudo().create({
            'user_id': receiver_a.id,
            'name': 'APR-REM-NO-TASK',
            'notification': True,
            'reminder_next_datetime': due_at,
        })
        action = self._select_reminder_action("record.write({'name': 'action-ran'})")

        self.env['reminder.task'].sudo().cron_reminder()

        reminders = self.env['reminder.task'].sudo().search([])
        self.assertEqual(len(reminders), 2)
        self.assertEqual(set(reminders.mapped('receiver_id').ids), {receiver_a.id, receiver_b.id})
        reminder_a = reminders.filtered(lambda reminder: reminder.receiver_id == receiver_a)
        reminder_b = reminders.filtered(lambda reminder: reminder.receiver_id == receiver_b)
        self.assertEqual(set(reminder_a.reminder_task_line_ids.mapped('approval_task_user_id').ids),
                         {due_a1.id, due_a2.id})
        self.assertEqual(reminder_b.reminder_task_line_ids.mapped('approval_task_user_id'), due_b1)
        line_a1 = reminder_a.reminder_task_line_ids.filtered(
            lambda line: line.approval_task_user_id == due_a1
        )
        self.assertEqual(line_a1.name, due_a1.name)
        self.assertEqual(line_a1.description, due_a1.description)
        self.assertEqual(line_a1.url, due_a1.url)
        self.assertEqual(line_a1.requester_id, due_a1.requester_id)
        self.assertEqual(line_a1.transaction_display_name, due_a1.transaction_display_name)
        self.assertEqual(set(reminders.mapped('state')), {'sent'})
        self.assertEqual(set(reminders.mapped('server_action_id').ids), {action.id})
        self.assertEqual(set(reminders.mapped('name')), {'action-ran'})
        self.assertNotIn(future.id, reminders.reminder_task_line_ids.mapped('approval_task_user_id').ids)
        self.assertNotIn(inactive.id, reminders.reminder_task_line_ids.mapped('approval_task_user_id').ids)
        self.assertNotIn(no_notification.id, reminders.reminder_task_line_ids.mapped('approval_task_user_id').ids)
        self.assertNotIn(missing_receiver.id, reminders.reminder_task_line_ids.mapped('approval_task_user_id').ids)
        self.assertNotIn(missing_task.id, reminders.reminder_task_line_ids.mapped('approval_task_user_id').ids)

    def test_success_advances_each_assignment_by_template_interval_once(self):
        receiver = self._make_user('reminder_schedule_receiver')
        template = self._make_approval_template(reminder_interval_number=3)
        instance = self.env['approval.instance'].sudo().create({
            'approval_template_id': template.id,
            'transaction_model_name': 'approval.demo',
        })
        now = fields.Datetime.from_string(fields.Datetime.now())
        due_at = fields.Datetime.to_string(now - timedelta(days=1))
        assignment = self._make_assignment(
            'APR-REM-SCHEDULE', receiver, due_at, approval_instance=instance,
        )
        self._select_reminder_action("record.write({'name': 'action-ran'})")

        self.env['reminder.task'].sudo().cron_reminder()

        reminder = self.env['reminder.task'].sudo().search([
            ('receiver_id', '=', receiver.id),
        ], limit=1)
        attempt_datetime = fields.Datetime.from_string(reminder.reminder_datetime)
        self.assertEqual(assignment.reminder_count, 1)
        self.assertEqual(assignment.reminder_last_datetime, reminder.reminder_datetime)
        self.assertEqual(
            fields.Datetime.from_string(assignment.reminder_next_datetime),
            attempt_datetime + timedelta(days=3),
        )
        self.assertEqual(reminder.reminder_task_line_ids.reminder_count, 1)

        self.env['reminder.task'].sudo().cron_reminder()

        self.assertEqual(self.env['reminder.task'].sudo().search_count([
            ('receiver_id', '=', receiver.id),
        ]), 1)

    def test_failed_action_keeps_assignment_due_without_automatic_retry(self):
        receiver = self._make_user('reminder_failure_receiver')
        due_at = fields.Datetime.to_string(
            fields.Datetime.from_string(fields.Datetime.now()) - timedelta(days=1)
        )
        assignment = self._make_assignment('APR-REM-FAIL', receiver, due_at)
        self._select_reminder_action("record.write({'name': 'partial-action-write'})\nresult = 1 / 0")

        with mute_logger('odoo.addons.amr_approval.models.reminder_task'):
            self.env['reminder.task'].sudo().cron_reminder()

        reminder = self.env['reminder.task'].sudo().search([
            ('receiver_id', '=', receiver.id),
        ], limit=1)
        self.assertEqual(reminder.state, 'failed')
        self.assertTrue(reminder.error_message)
        self.assertNotEqual(reminder.name, 'partial-action-write')
        self.assertEqual(assignment.reminder_count, 0)
        self.assertFalse(assignment.reminder_last_datetime)
        self.assertEqual(
            fields.Datetime.from_string(assignment.reminder_next_datetime),
            fields.Datetime.from_string(due_at),
        )

        with mute_logger('odoo.addons.amr_approval.models.reminder_task'):
            self.env['reminder.task'].sudo().cron_reminder()

        self.assertEqual(self.env['reminder.task'].sudo().search_count([
            ('receiver_id', '=', receiver.id),
        ]), 1)

    def test_manual_retry_reuses_batch_and_action_saved_on_it(self):
        receiver = self._make_user('reminder_retry_receiver')
        template = self._make_approval_template(reminder_interval_number=2)
        instance = self.env['approval.instance'].sudo().create({
            'approval_template_id': template.id,
            'transaction_model_name': 'approval.demo',
        })
        due_at = fields.Datetime.to_string(
            fields.Datetime.from_string(fields.Datetime.now()) - timedelta(days=1)
        )
        assignment = self._make_assignment(
            'APR-REM-RETRY', receiver, due_at, approval_instance=instance,
        )
        saved_action = self._select_reminder_action('result = 1 / 0')
        with mute_logger('odoo.addons.amr_approval.models.reminder_task'):
            self.env['reminder.task'].sudo().cron_reminder()
        reminder = self.env['reminder.task'].sudo().search([
            ('receiver_id', '=', receiver.id),
        ], limit=1).with_user(self.env.ref('base.user_admin'))
        line_ids = reminder.reminder_task_line_ids.ids

        saved_action.write({'code': "record.write({'name': 'stored-action-ran'})"})
        new_action = self._select_reminder_action("record.write({'name': 'new-setting-action-ran'})")
        reminder.action_retry()

        self.assertEqual(reminder.state, 'sent')
        self.assertEqual(reminder.server_action_id, saved_action)
        self.assertNotEqual(reminder.server_action_id, new_action)
        self.assertEqual(reminder.name, 'stored-action-ran')
        self.assertEqual(reminder.reminder_task_line_ids.ids, line_ids)
        self.assertEqual(assignment.reminder_count, 1)
        self.assertEqual(assignment.reminder_last_datetime, reminder.reminder_datetime)

    def test_cron_is_active_daily_at_0800_wib(self):
        cron = self.env.ref('amr_approval.reminder_approval_cron')
        nextcall = fields.Datetime.from_string(cron.nextcall)

        self.assertTrue(cron.active)
        self.assertEqual(cron.model_id.model, 'reminder.task')
        self.assertEqual((cron.interval_number, cron.interval_type), (1, 'days'))
        self.assertEqual((nextcall.hour, nextcall.minute), (1, 0))

    def test_cron_without_action_logs_and_leaves_due_assignment_unchanged(self):
        receiver = self._make_user('reminder_unconfigured_receiver')
        due_at = fields.Datetime.to_string(
            fields.Datetime.from_string(fields.Datetime.now()) - timedelta(days=1)
        )
        assignment = self._make_assignment('APR-REM-NO-ACTION', receiver, due_at)
        self.env['ir.config_parameter'].sudo().set_param(
            'amr_approval.reminder_server_action_id', False,
        )

        with self.assertLogs('odoo.addons.amr_approval.models.reminder_task', level='ERROR'):
            self.env['reminder.task'].sudo().cron_reminder()

        self.assertFalse(self.env['reminder.task'].sudo().search([]))
        self.assertEqual(assignment.reminder_count, 0)
        self.assertFalse(assignment.reminder_last_datetime)
        self.assertEqual(
            fields.Datetime.from_string(assignment.reminder_next_datetime),
            fields.Datetime.from_string(due_at),
        )

    def test_admin_menu_exposes_status_and_retry_and_batches_are_admin_only(self):
        action = self.env.ref('amr_approval.reminder_task_action')
        menu = self.env.ref('amr_approval.reminder_task_menu')
        form = self.env.ref('amr_approval.reminder_task_view_form')
        form_arch = etree.fromstring(form.arch_db.encode('utf-8'))
        retry_buttons = form_arch.xpath("//button[@name='action_retry' and @type='object']")

        self.assertEqual(action.res_model, 'reminder.task')
        self.assertIn(self.env.ref('base.group_system'), menu.groups_id)
        self.assertTrue(form_arch.xpath("//field[@name='state'][@widget='statusbar']"))
        self.assertTrue(form_arch.xpath("//field[@name='error_message']"))
        self.assertEqual(len(retry_buttons), 1)
        self.assertEqual(retry_buttons[0].get('groups'), 'base.group_system')

        user = self._make_user('reminder_read_forbidden')
        with self.assertRaises(AccessError):
            self.env['reminder.task'].with_user(user).search([])

    def test_regular_user_cannot_retry_failed_batch_directly(self):
        user = self._make_user('reminder_retry_forbidden')
        reminder = self.env['reminder.task'].sudo().create({
            'name': 'Failed reminder for access test',
            'receiver_id': user.id,
            'state': 'failed',
        })

        with self.assertRaises(AccessError):
            reminder.with_user(user).action_retry()

    def test_reminder_action_setting_is_visible_to_system_administrators_only(self):
        user = self._make_user('reminder_settings_forbidden')
        settings_manager = self._make_user('reminder_settings_manager')
        settings_manager.write({
            'groups_id': [(4, self.env.ref('base.group_erp_manager').id)],
        })

        admin_fields = self.env['res.config.settings'].fields_get(['reminder_server_action_id'])
        user_fields = self.env['res.config.settings'].with_user(user).fields_get([
            'reminder_server_action_id',
        ])
        manager_fields = self.env['res.config.settings'].with_user(settings_manager).fields_get([
            'reminder_server_action_id',
        ])

        self.assertIn('reminder_server_action_id', admin_fields)
        self.assertNotIn('reminder_server_action_id', user_fields)
        self.assertNotIn('reminder_server_action_id', manager_fields)

    def test_regular_user_cannot_run_reminder_cron_directly(self):
        user = self._make_user('reminder_cron_forbidden')

        with self.assertRaises(AccessError):
            self.env['reminder.task'].with_user(user).cron_reminder()
