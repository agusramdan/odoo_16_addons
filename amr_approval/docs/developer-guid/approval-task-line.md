# Model `approval.task.line`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_task_line.py`](../../models/approval_task_line.py#L529).

## Class `ApprovalTaskLine`

Odoo description: **Approval Task Line**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `sequence` | `Integer` |
| `name` | `Char` |
| `approval_instance_id` | `Many2one` — relation `approval.instance` |
| `requester_id` | `Many2one` — relation `res.users` |
| `reject_to_method` | `Selection` |
| `reject_to_task_id` | `Many2one` — relation `approval.task.line` |
| `reject_to_task_line_id` | `Many2one` — relation `approval.task.line` |
| `migration_res_id` | `Integer` |
| `migration_model` | `Char` |

### Method

- `write(self, vals)`
- `name_get(self)`
- `get_users(self)`
- `get_groups(self)`
- `get_company(self,**kwargs)`
- `prepare_approval_task_dict(self)`
- `set_approved_status(self, **kwargs)`
- `set_rejected_status(self, **kwargs)`
- `_set_waiting_status(self, **kwargs)`
- `get_all_approval_task_line(self, transaction_id=None, transaction_model_name=None)`
- `get_next_approval_task_line(self, transaction_id=None, transaction_model_name=None)`
- `get_approval_instance(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
