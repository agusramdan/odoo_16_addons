# Model `approval.type.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L416).

## Class `ApprovalTypeMixin`

Odoo description: **Mixin : Approval Access Type**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `name` | `Char` |
| `type_approval` | `Selection` |
| `user_id` | `Many2one` — relation `res.users` |
| `group_id` | `Many2one` — relation `res.groups` |
| `user_ids` | `Many2many` — relation `res.users` |
| `group_ids` | `Many2many` — relation `res.groups` |
| `company_id` | `Many2one` — relation `res.company` |
| `assign_responsible_rule` | `Selection` |
| `responsible_user_id` | `Many2one` — relation `res.users` |

### Method

- `get_users(self)`
- `get_groups(self)`
- `prepare_approval_task_dict(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
