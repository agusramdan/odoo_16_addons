# Model `approval.matrix.rule.line`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_matrix_rule.py`](../../models/approval_matrix_rule.py#L157).

## Class `ApprovalMatrixRuleLine`

- **Type:** `_name` declaration
- **Inheritance:** `rule.condition.mixin, approval.responsible.line.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `approval_matrix_rule_id` | `Many2one` — relation `approval.matrix.rule` |
| `sequence` | `Integer` |
| `name` | `Char` |
| `type_approval` | `Selection` |
| `user_ids` | `Many2many` — relation `res.users` |
| `group_ids` | `Many2many` — relation `res.groups` |
| `reject_to_method` | `Selection` |
| `reject_to_line_id` | `Many2one` — relation `approval.matrix.rule.line` |
| `model_id` | `Many2one` — relation `ir.model`, related `responsible_rule_id.model_id` |
| `responsible_mode` | `Selection` |
| `responsible_field` | `Char` |
| `responsible_function` | `Char` |
| `responsible_code` | `Text` |
| `responsible_strategy` | `Selection` |
| `responsible_custom` | `Text` |

### Method

- `create(self, vals_list)`
- `write(self, vals)`
- `get_responsible_object(self, raise_exception=True, **kwargs)`
- `get_custom_responsible_strategy_prepare_list_approval_task_line()`
- `prepare_list_approval_task_line(self, **kwargs)`
- `prepare_dict_approval_task_line(self, **kwargs)`
- `action_open_line(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
