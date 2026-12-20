# Model `notification.log`

This document summarizes the model declarations and API defined by the addon. Source: [`notification_log.py`](../../models/notification_log.py#L12).

## Class `NotificationLog`

Odoo description: **Notification Log**.

- **Type:** `_name` declaration
- **Inheritance:** `approval.transaction.able.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `name` | `Char` |
| `user_id` | `Many2one` — relation `res.users` |
| `notification_template_id` | `Many2one` — relation `notification.template` |
| `receiver_id` | `Many2one` — relation `res.users` |
| `payload` | `Text` |
| `mail_id` | `Integer` |
| `mail_model` | `Char` |
| `mail_error` | `Text` |
| `chat_id` | `Integer` |
| `chat_model` | `Char` |
| `chat_error` | `Text` |
| `mobile_id` | `Integer` |
| `mobile_model` | `Char` |
| `mobile_error` | `Text` |
| `payload_error` | `Text` |
| `notif_error` | `Text` |
| `res_id` | `Integer` |

### Method

- `send(self)`
- `send_payload(self)`
- `_show_message(self, model, res_id)`
- `send_mail(self)`
- `send_chat(self)`
- `send_mobile(self)`
- `action_show_mail(self)`
- `action_show_chat(self)`
- `action_show_mobile(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
