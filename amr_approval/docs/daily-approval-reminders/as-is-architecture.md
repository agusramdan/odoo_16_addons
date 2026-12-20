# Current State: Approval Reminders

- `amr_approval/models/reminder_task.py` declares `reminder.task` with `receiver_id`, `reminder_datetime`, notification fields, and a many-to-many relation to `approval.task.user`. `send_reminder()` is empty. `cron_reminder()` searches for assignments whose reminder time is in the past but takes no action. This file is not imported by `models/__init__.py`, so the model is not registered when the addon loads.
- The same file declares `reminder.task.line` with a basic assignment snapshot, but it has no foreign key to `approval.task.user` and is not connected through a one-to-many relation. The line's compute fields refer to methods that are not declared on the line model.
- `approval.task.user` stores `active`, `notification`, `user_id`, `task_id`, `reminder_count`, `reminder_last_datetime`, and `reminder_next_datetime`.
- `approval.task.send_reminder()` updates the schedule on `approval.task` and sends through the existing approval-template flow, not through a `reminder.task` batch.
- `approval.template.get_next_reminder_datetime()` calculates the schedule from the template interval and an optional start time.
- `amr_approval/data/ir_cron.xml` declares an inactive reminder cron every 15 minutes on `approval.task.user`, while the `cron_reminder()` method is on `reminder.task`; that method is also unavailable on the cron's target model.
- `res.config.settings` does not yet provide a reminder-action selector. The `ir.actions.server` model already supports several specialized states, and `notification.template` can create `mail.mail` records; channel logs store errors separately.
- No dedicated view, action, menu, or ACL was found for `reminder.task` or `reminder.task.line`. Existing references to these models are limited to generated developer documentation and Python declarations.
- Fresh installation is blocked by demo XML ID references that do not match IDs in the views/actions and by manifest ordering that loads demo data before those views. A minimal fix is required before integration tests can create a clean database.

## Change impact

The change requires linking the cron to the correct model, storing action configuration, adding batch status and retry action, defining line sources, granting administrator access, and providing views to monitor and retry failed batches.
