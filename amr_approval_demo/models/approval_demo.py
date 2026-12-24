# -*- coding: utf-8 -*-

from odoo import models


class ApprovalDemo(models.Model):
    _name = 'approval.demo'
    _inherit = [_name, 'approval.instance.able.mixin']

    def get_internal_action_id(self):
        return 'amr_approval.action_approval_demo'

    def get_internal_menu_id(self):
        return 'amr_approval.approval_demo_menu'
