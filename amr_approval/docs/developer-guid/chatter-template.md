# Model `chatter.template`

This document summarizes the model declarations and API defined by the addon. Source: [`chatter_template.py`](../../models/chatter_template.py#L28).

## Class `ChatterTemplate`

Odoo description: **Chatter Template**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `active` | `Boolean` |
| `name` | `Char` |
| `model_id` | `Many2one` — relation `ir.model` |
| `model` | `Char` — related `model_id.model` |
| `chatter_type` | `Selection` |
| `body` | `Text` |
| `code` | `Text` |

### Method

- `get_chatter_message(self, res_id=False, **kwargs)`
- `_get_eval_context(self)`
- `_check_python_code(self)`
- `_run_action_code_multi(self, eval_context)`
- `send_message_post(self, transaction_object, message, **kwargs)`
- `run_action_chatter(self, eval_context)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
