# Model `approval.task.assignment.history`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_task_assignment.py`](../../models/approval_task_assignment.py#L11).

## Class `ApprovalTaskAssignmentHistory`

Odoo description: **Approval Task Assignment History**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `task_line_id` | `Integer` |
| `task_line_model` | `Char` |
| `from_user_ids` | `Many2many` — relation `res.users` |
| `new_user_id` | `Many2one` — relation `res.users` |
| `reason` | `Text` |
| `reassigned_by` | `Many2one` — relation `res.users` |

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
