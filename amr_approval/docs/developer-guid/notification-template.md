# Model `notification.template`

This document summarizes the model declarations and API defined by the addon. Source: [`notification_template.py`](../../models/notification_template.py#L32).

## Class `NotificationTemplate`

Odoo description: **Notification Template**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `active` | `Boolean` |
| `name` | `Char` |
| `model_id` | `Many2one` — relation `ir.model` |
| `model` | `Char` — related `model_id.model` |
| `auto_delete` | `Boolean` |
| `send_mobile` | `Boolean` — compute `_compute_send_mobile` |
| `send_email` | `Boolean` |
| `send_chat` | `Boolean` |
| `body_chat` | `Text` |
| `send_firebase` | `Boolean` |
| `send_whatsapp` | `Boolean` |
| `send_telegram` | `Boolean` |
| `notification_type` | `Selection` |
| `scope` | `Char` |
| `template_email` | `Many2one` — relation `mail.template` |
| `template_wa` | `Many2one` — relation `mail.template` |
| `template_chatter` | `Many2one` — relation `mail.template` |
| `approval_email_layout_xmlid` | `Many2one` — relation `ir.model.data` |
| `title` | `Char` |
| `body` | `Char` |
| `image` | `Char` |
| `body_html` | `Text` |
| `body_whatsapp` | `Text` |
| `body_telegram` | `Text` |
| `code` | `Text` |
| `template_chat` | `Many2one` — relation `mail.template` |

### Method

- `_compute_send_mobile(self)`
- `create(self, vals_list)`
- `write(self, vals)`
- `ensure_res_id(self, **kwargs)`
- `ensure_record(self, **kwargs)`
- `get_test_email(self)`
- `get_test_wa(self)`
- `get_wa_scope_default(self)`
- `send_notification_to_users(self, users, res_id, **kwargs)`
- `send_notification_to_user(self, notification_to_user, res_id, notif_log, **kwargs)`
- `prepare_data_eval_context(self, data, notification_to_user=None, res_id=None, **kwargs)`
- `prepare_data_email_eval_context(self, data, notification_to_user=None, res_id=None, **kwargs)`
- `get_chatter_message(self, res_id=False, **kwargs)`
- `get_notification_payload(self, notification_to_user, res_id, **kwargs)`
- `send_notification_payload(self, notification_to_user, payload, notif_log, **kwargs)`
- `get_email_fields(self)`
- `setup_email_values(self, values)`
- `render_qweb_template(self, xmlid, values)`
- `send_notification_email(self, notification_to_user, payload, notif_log, **kwargs)`
- `send_notification_chat(self, notification_to_user, payload, notif_log, **kwargs)`
- `send_notification_mobile(self, notification_to_user, payload, notif_log, **kwargs)`
- `_get_eval_context(self)`
- `_check_python_code(self)`
- `_run_action_code_multi(self, eval_context)`
- `send_message_post(self, transaction_object, message, **kwargs)`
- `get_company(self, **kwargs)`
- `get_approval_email_layout_xmlid(self, **kwargs)`
- `run_action_notif_approval(self, eval_context)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
