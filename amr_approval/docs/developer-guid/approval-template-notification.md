# Model `approval.template.notification`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_template_notification.py`](../../models/approval_template_notification.py#L13).

## Class `ApprovalTemplateNotification`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `approval_template_id` | `Many2one` — relation `approval.template` |
| `model` | `Char` — related `approval_template_id.model` |
| `approval_task_line_model` | `Char` — related `approval_template_id.approval_task_line_model_id.model` |
| `action_id` | `Many2one` — relation `ir.actions.server` |
| `notification_type` | `Selection` |

### Method

- `send_notification(self, notification_type, notification_to_users, res_id=None, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
