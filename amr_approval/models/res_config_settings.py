# -*- coding: utf-8 -*-

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    # Deprecated settings block; scheduled for removal in the next release (start).
    antareja_application_name = fields.Char(config_parameter='antareja.application_name')
    module_antareja_sync_api = fields.Boolean("Sync Service API")
    module_antareja_notification = fields.Boolean("Notification")

    module_antareja_notification_whatsapp = fields.Boolean("Notification Whatsapp")
    module_antareja_whatsapp_migration = fields.Boolean("WhatsApp Migration")
    module_auth_admin_sso_notification = fields.Boolean("Ignore Admin User on Notification")

    module_antareja_approval_admin_user = fields.Boolean("Ignore Admin User on Approval")
    module_antareja_approval_hr_employee_hierarchy = fields.Boolean("Employee Approval Hierarchy")
    module_auth_admin_sso_approval = fields.Boolean("Ignore Admin User on Approval")
    module_amr_approval_mobile_client = fields.Boolean(string="Mobile Client")

    module_antareja_doa = fields.Boolean("Delegation of Authority (DoA)")
    module_antareja_approval_ceria_mobile_intra = fields.Boolean("Ceria Apprval Mobile Intra")
    module_antareja_notification_ceria_mobile_intra = fields.Boolean("Ceria Notification Mobile Intra")
    group_approval_demo = fields.Boolean(
        string="Approval Demo",
        implied_group="amr_approval.group_approval_demo",
    )
    # Deprecated settings block; scheduled for removal in the next release (end).
    reminder_server_action_id = fields.Many2one(
        'ir.actions.server',
        string='Daily Approval Reminder Action',
        config_parameter='amr_approva.reminder_server_action_id',
        domain="[('model_id.model', '=', 'reminder.task')]",
        ondelete='set null',
        groups='base.group_system',
    )
    group_approval_task_user = fields.Boolean(
        string="Approval Task per User",
        implied_group="amr_approval.group_approval_task_user",
    )
    group_approval_task_user_backward = fields.Boolean(
        string="Approval Task per User Backward",
        implied_group="amr_approval.group_approval_task_user_backward",
    )
    module_amr_approval_doa = fields.Boolean("Doa Need Approval")
    module_amr_approval_demo = fields.Boolean(string="Approval Demo")


    @api.constrains('reminder_server_action_id')
    def _check_reminder_server_action_model(self):
        for settings in self:
            action = settings.reminder_server_action_id
            if action and action.model_id.model != 'reminder.task':
                raise ValidationError(_("The reminder action must target the Reminder Task model."))
