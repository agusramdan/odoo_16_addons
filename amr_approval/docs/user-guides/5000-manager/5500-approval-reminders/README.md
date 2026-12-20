# Approval Reminders

Use Approval Reminders to review daily reminder batches and retry failed processing.

## Configure the daily action

1. Open **Approval → Configuration → Settings → Approval Addons**.
2. Select a **Daily Reminder Action** whose target model is `reminder.task`.
3. Save the settings.

The selected action is global. The scheduled job runs at 08:00 WIB, finds due active assignments with notifications enabled, and groups them by recipient. Each batch stores the server action used to process it.

## Review or retry a batch

Open **Approval → Manager → Approval Reminders**. The source state labels are **Menunggu** (pending), **Diproses** (processing), **Berhasil** (sent), and **Gagal** (failed). **Berhasil** means the server action completed without an exception; it does not confirm email delivery. Mail delivery status is tracked separately.

A failed action leaves assignment reminder schedules unchanged. Only system administrators can retry a failed batch. Retry uses the action stored on that batch even if the Settings selection has changed. On success, assignment reminder counts and dates advance according to the template interval.

If no valid action is configured, the scheduled job logs an error, creates no batch, and leaves due assignments unchanged. Runtime behavior has not been verified in a live ERP session.
