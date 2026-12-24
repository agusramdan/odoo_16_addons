# Model `approval.task.line.assignment.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L282).

## Class `ApprovalTaskLineAssignmentMixin`

Odoo description: **Mixin : Approval Task Line Assignment**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `responsible_user_id` | `Many2one` — relation `res.users` |

### Method

- `search_responsible_user(self, user_id)`
- `revoke_assignment(self)`
- `do_assignment(self, new_user_id, reason=None)`
- `action_assignment(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
