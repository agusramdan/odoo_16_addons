# Model `res.users`

This document summarizes the model declarations and API defined by the addon. Source: [`res_users.py`](../../models/res_users.py#L10).

## Class `ResUsers`

- **Type:** `_inherit` extension
- **Inheritance:** `res.users`

### Method

- `get_phone_number(self)`
- `_has_group_id(self, group_id)`
- `user_has_any_group(self, groups)`
- `has_group_id(self, group_id)`
- `get_users_for_notification(self, company=None)`
- `get_users_for_approval(self, company=None)`
- `has_delegate_group_ext_id(self, group_ext_id)`
- `has_delegate_group_id(self, group_id: int)`
- `get_notification_users(self, company_id=None)`
- `get_delegation(self, delegator_ids, company_id=None)`
- `get_delegatee(self, company_id=None)`
- `get_delegators(self, company_id=None)`
- `get_delegate_user_group(self)`
- `get_notification_user_ids(self, company_id=None)`
- `send_odoobot_message(self, message)`
- `prepare_dict_approval_task_line(self, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
