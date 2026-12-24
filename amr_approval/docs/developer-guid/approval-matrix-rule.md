# Model `approval.matrix.rule`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_matrix_rule.py`](../../models/approval_matrix_rule.py#L73).

## Class `ApprovalMatrixRule`

Odoo description: **Approval Matrix Rule**.

- **Type:** `_name` declaration
- **Inheritance:** `rule.condition.mixin, approval.matrix.rule.mixin, mail.thread, mail.activity.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `active` | `Boolean` |
| `priority` | `Integer` |
| `name` | `Char` |
| `approval_matrix_rule_line` | `One2many` — relation `approval.matrix.rule.line` |
| `requester_group_ids` | `Many2many` — relation `res.groups` |
| `note` | `Text` |
| `code` | `Text` |

### Method

- `get_approval_matrix_rule(self, **kwargs)`
- `get_approval_task_line(self, **kwargs)`
- `prepare_list_approval_task_line(self, **kwargs)`
- `_get_eval_context(self, **kwargs)`
- `_check_python_code(self)`
- `_run_action_code_multi(self, eval_context)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
