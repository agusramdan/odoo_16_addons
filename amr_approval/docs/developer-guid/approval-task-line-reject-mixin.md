# Model `approval.task.line.reject.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_task_line.py`](../../models/approval_task_line.py#L505).

## Class `ApprovalTaskLineRejectMixin`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `reject_reason` | `Text` |
| `reject_to_method` | `Selection` |
| `matrix_rule_line_model` | `Char` |
| `matrix_rule_line_id` | `Integer` |
| `reject_to_matrix_rule_line_id` | `Integer` |
| `reject_to_task_id` | `Many2one` |

### Method

- `reject_method_legacy(self, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
