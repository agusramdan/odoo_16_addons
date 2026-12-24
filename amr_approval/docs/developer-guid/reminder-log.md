# Model `reminder.log`

This document summarizes the model declarations and API defined by the addon. Source: [`reminder_log.py`](../../models/reminder_log.py#L9).

## Class `ReminderLog`

Odoo description: **Reminder Log**.

- **Type:** `_name` declaration
- **Inheritance:** `approval.transaction.able.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `name` | `Char` |
| `notification_log_id` | `Many2one` — relation `notification.log` |
| `request_approval_task_date` | `Datetime` |
| `reminder_count` | `Integer` |
| `reminder_datetime` | `Datetime` |
| `receiver_id` | `Many2one` — relation `res.users` |

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
