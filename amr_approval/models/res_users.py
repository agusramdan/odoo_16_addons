# -*- coding: utf-8 -*-

import logging

from odoo import _, api, models

_logger = logging.getLogger(__name__)


class ResUsers(models.Model):
    _inherit = 'res.users'

    def write(self, vals):
        groups_before = {user.id: set(user.groups_id.ids) for user in self.sudo()} if 'groups_id' in vals else {}
        result = super().write(vals)
        if 'groups_id' in vals:
            affected_groups = set()
            for user in self.sudo():
                affected_groups.update(groups_before[user.id] ^ set(user.groups_id.ids))
            tasks = self.env['approval.task'].sudo().search([('group_ids', 'in', list(affected_groups))])
            tasks._sync_recipient_assignments()
        if 'company_ids' in vals:
            delegations = self.env['user.delegation'].sudo().search([
                ('state', '=', 'active'), '|', ('delegator_id', 'in', self.ids), ('delegatee_id', 'in', self.ids),
            ])
            delegations._sync_approval_assignments(delegations.mapped('delegator_id'))
        return result

    def get_phone_number(self):
        partner = self.partner_id

        if 'hr.employee' in self.env:
            employees = self.env['hr.employee'].sudo().search([
                ('user_id', '=', self.id)
            ])

            for emp in employees:
                try:
                    phone_number = partner.format_phone_number(
                        emp.mobile_phone
                    )
                except Exception:
                    _logger.exception(
                        "Failed to get employee mobile phone. "
                        "Employee ID: %s, User ID: %s",
                        emp.id,
                        self.id,
                    )
                    continue

                if phone_number:
                    return phone_number

        return partner.get_phone_number()

    @api.model
    def _has_group_id(self, group_id):
        """Checks whether user belongs to given group.
        """
        self._cr.execute(
            "SELECT 1 FROM res_groups_users_rel WHERE uid=%s AND gid=%s",
            (self._uid, group_id),
        )
        return bool(self._cr.fetchone())

    def user_has_any_group(self, groups):
        user = self.env.user
        return any(user.has_group_id(group.id) for group in groups)

    def has_group_id(self, group_id):
        uid = self.id
        if uid and uid != self._uid:
            self = self.with_user(uid)

        return self._has_group_id(group_id)

    def get_users_for_notification(self, company=None):
        if not self:
            return self
        if company:
            result = self.browse()
            for user in self:
                if company.id in user.company_ids.ids:
                    result |= user
        else:
            result = self
        if result.env.context.get("__user_with_delegatee_notification"):
            return result
        result = result.get_notification_users(company_id=company)
        return result.with_context(__user_with_delegatee_notification=True)

    def get_users_for_approval(self, company=None):
        if not self:
            return self
        if company:
            result = self.browse()
            for user in self:
                if company.id in user.company_ids.ids:
                    result |= user
        else:
            result = self

        if result.env.context.get("__user_with_delegator_approval"):
            return result
        # Tambahkan delegatee user
        result = result | result.get_delegatee(company_id=company)
        return result.with_context(__user_with_delegatee_approval=True)

    def has_delegate_group_ext_id(self, group_ext_id):
        group = self.env.ref(group_ext_id, raise_if_not_found=False)
        return group and self.has_delegate_group_id(group.id)

    @api.model
    def has_delegate_group_id(self, group_id: int):
        """
        metode ini akan di override di modul amr_doa_activate
        """
        return False

    def get_notification_users(self, company_id=None):
        """
        metode ini akan di override di modul amr_doa_activate
        """
        return self

    def get_delegation(self, delegator_ids, company_id=None):
        """
        metode ini akan di override di modul amr_doa_activate
        """
        return self.env['user.delegation'].browse()

    def get_delegatee(self, company_id=None):
        """
        metode ini akan di override di modul amr_doa
        """
        return self.browse()

    def get_delegators(self, company_id=None):
        """
        metode ini akan di override di modul amr_doa_activate
        """
        return self.browse()

    @api.model
    def get_delegate_user_group(self):
        """Get all delegations user group for this proxy user."""
        return {
            'user_ids': [],
            'group_ids': [],
            'user_delegate_ids': []
        }

    def get_notification_user_ids(self, company_id=None):
        """
        Override method to return the user itself as a notification recipient.
        This is useful for cases where the user needs to receive notifications
        about their own actions or changes.
        """

        uid = self.id
        if uid and uid != self._uid:
            self = self.with_user(uid)

        return self.env['user.delegation'].get_notification_user_ids(delegator_ids=[self._uid], company_id=company_id)

    def send_odoobot_message(self, message):
        result = None
        for user in self:
            # user.partner_id.send_odoobot_message(message)
            try:
                with self.env.cr.savepoint():
                    if self._uid == user.id:
                        partner = user.partner_id
                    else:
                        partner = user.partner_id.with_user(user)
                    result = partner.send_odoobot_message(message)
            except Exception:
                _logger.info('User #%i %s error chanel.', user.id, user.name)
        return result

    def prepare_dict_approval_task_line(self, **kwargs):
        if not self:
            return {}
        line = self._context.get('approval_matrix_rule_line')
        if line:
            res = line.prepare_dict_approval_task_line(**kwargs) or {}
        else:
            res = {}
        if len(self.ids) > 1:
            res.update({
                'type_approval': 'multi_user',
                'user_ids': self.ids,
            })
        else:
            res.update({
                'type_approval': 'user',
                'user_id': self.id,
            })

        return res
