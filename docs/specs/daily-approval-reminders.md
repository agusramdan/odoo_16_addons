# Specification: Daily Approval Assignment Reminders

The Owner accepted this design in the conversation on 2026-12-17 UTC.

The cron runs daily at 08:00 WIB. It selects active, notification-enabled assignments that have a user and task and satisfy `reminder_next_datetime <= now`. Assignments are grouped by recipient into one `reminder.task` per recipient per run. Each batch has one-to-many lines; each line references a source assignment and stores a snapshot.

A global `ir.actions.server` action is selected in Settings. Its target model must be `reminder.task`; all action states are allowed. The selected action is stored on each batch. If no action is configured, the cron logs an error and skips batch creation. Batch statuses are pending, processing, sent, and failed; `sent` means the action completed without an exception, not that an email was delivered.

If the action fails, the batch becomes failed, its assignments remain due, and the cron does not retry it automatically. An administrator can retry that batch using its stored action. On success, each source assignment's count is incremented by one, its last-attempt time is updated, and its next reminder time is calculated from the template's reminder interval starting at the attempt time.

## Acceptance criteria

The Owner's approval of the following criteria is recorded in the conversation on 2026-12-17 UTC.

- **AC-01** The cron is active and scheduled daily at 08:00 WIB (01:00 UTC).
- **AC-02** Process only active, notification-enabled assignments with a user and task and `reminder_next_datetime <= now`.
- **AC-03** Group due assignments by recipient; create one line per source assignment in each batch.
- **AC-04** Each line stores a source relation and the assignment-field snapshot needed for list/detail views, and the parent provides a one-to-many relation; remove the old many-to-many relation.
- **AC-05** Settings stores one global server action whose model is `reminder.task`; do not restrict its state.
- **AC-06** Without an action, the cron logs an error, creates no batches, and does not change due source assignments.
- **AC-07** Status displays pending/processing/sent/failed; `sent` means the action completed without an exception and does not claim successful email delivery.
- **AC-08** Successful action execution updates each assignment's count, last datetime, and next datetime according to the template interval, starting from the attempt time.
- **AC-09** An action exception marks the batch failed, stores error information, does not advance the source schedule, and does not create an automatic duplicate batch on the next cron run.
- **AC-10** An administrator can retry the same failed batch; retry uses the action stored on that batch and updates source assignments only on success.
- **AC-11** An administrator can view batch status, action, recipient, timestamps, error, and line snapshots through an Odoo view.
- **AC-12** The global setting applies to all companies.
