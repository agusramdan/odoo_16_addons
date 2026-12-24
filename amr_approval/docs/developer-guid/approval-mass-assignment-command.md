# Model `approval.mass.assignment.command`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_task_assignment.py`](../../models/approval_task_assignment.py#L31).

## Class `ApprovalMassAssignmentCommand`

Odoo description: **Mass Assignment Command**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `name` | `Char` |
| `execution_type` | `Selection` |
| `scheduled_at` | `Datetime` |
| `mode` | `Selection` |
| `responsible_model` | `Char` |
| `responsible_id` | `Integer` |
| `old_user_id` | `Many2one` — relation `res.users` |
| `new_user_id` | `Many2one` — relation `res.users` |
| `state` | `Selection` |
| `executed_at` | `Datetime` |

### Method

- `_cron_execute_mass_assignment(self)`
- `action_execute(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
