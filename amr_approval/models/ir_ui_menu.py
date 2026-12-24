from odoo import api, models


class IrUiMenu(models.Model):
    _inherit = 'ir.ui.menu'

    @api.model
    def _visible_menu_ids(self, debug=False):
        visible = super()._visible_menu_ids(debug=debug)
        if self.env.user.has_group('amr_approval.group_approval_task_user'):
            menu = self.env.ref('amr_approval.current_user_waiting_approval_menu', raise_if_not_found=False)
            if menu:
                visible = visible - {menu.id}
        return visible
