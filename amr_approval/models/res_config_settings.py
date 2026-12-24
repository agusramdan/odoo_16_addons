# -*- coding: utf-8 -*-

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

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
