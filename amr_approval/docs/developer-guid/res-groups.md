# Model `res.groups`

This document summarizes the model declarations and API defined by the addon. Source: [`res_groups.py`](../../models/res_groups.py#L9).

## Class `ResGroups`

- **Type:** `_inherit` extension
- **Inheritance:** `res.groups`

### Method

- `get_users_for_notification(self, company=None)`
- `get_users_for_approval(self, company=None)`
- `prepare_dict_approval_task_line(self, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
