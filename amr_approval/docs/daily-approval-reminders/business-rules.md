# Agreed Business Rules: Daily Approval Reminders

1. Create reminders only for assignments that are active, allow notifications, have a recipient and task, and are due according to `reminder_next_datetime`.
2. The cron checks assignments once daily at 08:00 WIB. The reminder interval for each assignment continues to come from the approval template.
3. Combine all tasks due for the same recipient into one daily batch; the batch contains one line per source assignment.
4. Select the global dispatch action in Settings. The action must target `reminder.task`, but its state is not restricted to a notification-specific state.
5. Without a configured action, create no new batch and do not change the source reminder date; the cron logs a configuration error.
6. Batch status tracks the action execution lifecycle. Sent does not claim that an email was delivered; actual email status continues to come from `mail.mail`.
7. An action failure creates a Failed batch, does not advance the source schedule, and does not trigger an automatic retry. An administrator retries the same batch using the action stored on it.
8. On success, update each assignment's count, last-attempt time, and next reminder time based on the attempt time and template interval.
9. Pending, processing, and failed batches prevent the same assignment from being automatically batched again; a successful batch may be followed by another reminder after the assignment becomes due again.

The Owner accepted these rules in the conversation on 2026-12-17 UTC.
