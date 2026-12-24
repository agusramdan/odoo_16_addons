# Model `ir.config_parameter.able.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`ir_config_parameter.py`](../../models/ir_config_parameter.py#L10).

## Class `IrConfigParameterSync`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `config_param_name` | `Char` |

### Method

- `open_config_parameter(self)`
- `get_value_config_param(self, config_param_name=None, value_without_config_param=None)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
