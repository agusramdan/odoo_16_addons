# Intent: Daily Approval Assignment Reminders

## Purpose

Send daily reminders that collect all due `approval.task.user` records by recipient, create batches and snapshot lines, and dispatch each batch through the server action selected in Settings.

## Impact

The change affects existing Odoo workflows, model schemas, cron jobs, administrator configuration, status and retry views, model security, and tests. This is a brownfield change to the `amr_approval` addon.

## Owner Decisions

The Owner approved the following domain decisions in the conversation on 2026-12-17 UTC and requested implementation based on the specification, ADR, plan, and TDD:

- Daily dispatch at 08:00 WIB; select assignments that are due, active, notification-enabled, and have an available recipient and task.
- Create one batch per recipient, with one line and a snapshot for each source assignment.
- Configure one global action in Settings, restricted to the `reminder.task` model, without restricting the action state.
- Batch statuses are Pending, Processing, Sent, and Failed. Sent means the action completed without an exception.
- A failed action does not advance the schedule and is not retried automatically; an administrator can retry the same batch.
- Store the action on the batch so retries use the same action.
- If no action is configured, log an error and do not create a batch.
- Calculate the next schedule from the approval template's reminder interval, starting at the successful attempt time.
