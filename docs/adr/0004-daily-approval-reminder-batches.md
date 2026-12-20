# Recipient-Scoped Daily Reminder Batches

One `reminder.task` represents one recipient and one reminder run. Each assignment being reminded is stored in a `reminder.task.line` that references the source assignment and stores a snapshot. This preserves one delivery unit and one status per recipient without duplicating assignment data in a many-to-many relation.

The server action is selected globally in Settings, and each batch stores the action used. Batch status records the action execution result, not email delivery, because an action can use different channels and an email may still be queued in `mail.mail` after the action finishes. The cron does not retry failed batches; an administrator retries the same batch with its recorded action so configuration changes do not silently change the retry target.

Alternatives considered were one batch per assignment, automatic retries, and a status that claims an email was delivered. One batch per assignment splits a recipient's digest; automatic retries risk duplicate delivery after partial external side effects; and an email-delivery status cannot represent all permitted server actions.
