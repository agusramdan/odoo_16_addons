# Migrate Approval Assignments

Use this administrator-only wizard to create missing per-recipient assignments for eligible active approval tasks.

## Run the migration

1. Open **Approval → Manager → Migrate Approval Assignments**.
2. Choose **All active tasks** or **Selected tasks**. For Selected tasks, choose at least one task.
3. Optionally set **Filter by User**. A task passes this filter when at least one task group matches a group of the selected user. A directly assigned user without a matching task group does not pass.
4. Review **New Assigned**. When unchecked, new assignments use the task's approval-request date, including an empty value. When checked, retain the date supplied during synchronization. Existing assignment dates are not changed.
5. Choose **Migrate** and review the result counts.

The wizard processes active tasks with no company or a company allowed for the current administrator. The selected user filters tasks; it does not restrict which users receive assignments. Recipients come from active approval workflow configuration. The wizard does not add delegates as extra recipients. Existing active assignments are not duplicated, and ended assignments remain in history.

The result reports processed and skipped tasks, created and archived assignments, and tasks without recipients. For selected tasks, skipped records include tasks outside allowed companies, inactive tasks, and group-filter mismatches. For all active tasks, skipped records are group-filter mismatches when a user filter is set.

Confirm the scope before migrating because the operation changes assignment data. Only system administrators can run it.
