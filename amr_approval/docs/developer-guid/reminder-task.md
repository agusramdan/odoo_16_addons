# Model `reminder.task`

`reminder.task` is a reminder batch for one approval recipient. The model is imported by [`models/__init__.py`](../../models/__init__.py) and declared in [`models/reminder_task.py`](../../models/reminder_task.py).

## `ReminderTask` fields

| Field | Type | Purpose |
|---|---|---|
| `name` | Char | Batch label. |
| `notification_log_id` | Many2one to `notification.log` | Optional notification log reference. |
| `reminder_datetime` | Datetime | Time of the latest attempt. |
| `receiver_id` | Many2one to `res.users` | Recipient for this batch. |
| `reminder_task_line_ids` | One2many to `reminder.task.line` | Approval assignments included in the batch. |
| `state` | Selection | `pending`, `processing`, `sent`, or `failed`. Labels are Pending (UI: Menunggu), Processing (UI: Diproses), Sent (UI: Berhasil), and Failed (UI: Gagal). |
| `server_action_id` | Many2one to `ir.actions.server` | Action used for this batch and its retries. |
| `error_message` | Text | Error from a failed action attempt. |
| `notification_to_user_id` | Related Many2one to `res.users` | Recipient exposed for notification templates. |
| `notification_to_partner_id` | Related Many2one to `res.partner` | Recipient's partner exposed for notification templates. |

## `ReminderTaskLine` fields

Each line links to its parent batch through `reminder_task_id` and to the source `approval.task.user` assignment through `approval_task_user_id`. The remaining assignment values are snapshots, so a line can still show the approval details if the source assignment is later deleted.

The snapshot fields are `assigned_date`, `name`, `document`, `description`, `url`, `date`, `aging`, `aging_display`, `user_type`, `delegator_id`, `delegation_id`, `requester_id`, `transaction_display_name`, and `reminder_count`.

## Configuration and processing

The global `reminder_server_action_id` setting is declared on [`res.config.settings`](../../models/res_config_settings.py) and shown in the Approval Addons settings view. Only system administrators can configure it. The selected server action must target `reminder.task`; its action state is not restricted.

The active cron in [`data/ir_cron.xml`](../../data/ir_cron.xml) runs daily at 08:00 WIB (01:00 UTC). It selects active assignments with notifications enabled, a recipient and task, and `reminder_next_datetime` less than or equal to the attempt time. It groups due assignments by recipient, creates one batch per recipient, then creates one snapshot line per assignment.

If no action is configured, the cron logs an error and leaves due assignments unchanged. An action that completes without raising an exception moves its batch to `sent` and advances each source assignment's reminder count, last-attempt time, and next reminder time using the approval template interval. `sent` records action execution only; email delivery remains tracked on `mail.mail`.

If an action raises an exception, its database changes are rolled back to a savepoint, the batch becomes `failed`, and source schedules remain unchanged. The cron does not retry failed batches. A system administrator can use `action_retry` on that same batch; it runs the `server_action_id` stored on the batch even if Settings now points to another action.

## Access

Only `base.group_system` has access to reminder batches. Batch lines are read-only to that group, and the Approval Reminders menu is also limited to system administrators. See [`security/ir.model.access.csv`](../../security/ir.model.access.csv) and [`views/reminder_task_views.xml`](../../views/reminder_task_views.xml).

The accepted behavior and acceptance criteria are in [`daily-approval-reminders.md`](../../../docs/specs/daily-approval-reminders.md); the batch-model decision is recorded in [ADR 0004](../../../docs/adr/0004-daily-approval-reminder-batches.md).
