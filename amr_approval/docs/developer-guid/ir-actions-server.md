# Model `ir.actions.server`

This document summarizes the model declarations and API defined by the addon. Source: [`actions_server.py`](../../models/actions_server.py#L7).

## Class `ServerActions`

- **Type:** `_inherit` extension
- **Inheritance:** `ir.actions.server`

### Field

| Name | Type and primary relation |
|---|---|
| `state` | `Selection` |
| `notification_type` | `Selection` — compute `_compute_notification_type` |
| `notification_template_id` | `Many2one` — relation `notification.template` |
| `chatter_type` | `Selection` — compute `_compute_chatter_type` |
| `chatter_template_id` | `Many2one` — relation `chatter.template` |

### Method

- `_compute_notification_type(self)`
- `_compute_chatter_type(self)`
- `_check_notif_approval_capability(self)`
- `run_action_notif_approval(self, action, eval_context=None)`
- `run_action_chatter(self, action, eval_context=None)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
