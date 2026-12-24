# Model `rule.condition.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`rule_condition.py`](../../models/rule_condition.py#L14).

## Class `RuleCondition`

Odoo description: **Capture rule condition**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `condition_select` | `Selection` |
| `condition_range` | `Char` |
| `condition_python` | `Text` |
| `condition_range_min` | `Float` |
| `condition_range_max` | `Float` |

### Method

- `is_satisfy_condition(self, localdict)`
- `_check_python_code(self)`
- `action_open_condition_editor(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
