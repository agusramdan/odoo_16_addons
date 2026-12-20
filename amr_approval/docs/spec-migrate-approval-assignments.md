# Specification: Migrate Approval Assignments by User

## Purpose

Let administrators select approval tasks for migration based on a user's groups, and move access to the migration wizard under the **Approval → Manager** menu.

## Access and scope

- The **Migrate Approval Assignments** menu is under **Manager** and is available only to system administrators. Running the migration also requires system-administrator rights.
- The wizard provides **All active tasks** and **Selected tasks** scopes. The latter requires at least one task to be selected.
- Only active tasks can be processed. A task must have no company or belong to one of the companies allowed for the administrator running the wizard.
- **Filter by User** is optional and accepts one user. When empty, no group filtering is applied.

## Filtering and migration rules

When a user is selected, a task passes the filter if at least one task group matches one of the user's groups. Apply this filter to both scopes. A task that lists the user directly but has no matching group does not pass the filter.

The selected user determines which tasks are processed; it does not restrict assignment recipients. Group filtering uses the task's groups. Synchronize assignment recipients from the active approval workflow configuration: direct users and group members resolved by the workflow lines. The legacy `user_ids` field on `approval.task` alone does not provide recipients when the workflow resolves no users. Do not duplicate existing active assignments and preserve assignment history. The wizard follows existing behavior for delegations: it does not add delegates as extra recipients during this migration.

The wizard provides a **New Assigned** option, unchecked by default. When unchecked, new assignments use the task's approval-request date as their assignment date, including when that date is empty. When checked, new assignments retain the date supplied when synchronization creates them. This option applies only to new assignments; it does not change existing active assignment dates or history.

If the selected user has no group matching any task, the migration completes with zero tasks processed.

## Migration results

The wizard displays counts for tasks processed, assignments created, old assignments archived, tasks skipped, and tasks without recipients. Archive old assignments when workflow reconciliation no longer expects them; retain their history. For **Selected tasks**, the skipped-task count includes selected tasks that are inactive, outside the allowed companies, or do not match the group filter. For **All active tasks**, it counts active tasks in the company scope that do not match the group filter; if no user filter is selected, the count is zero.

## Acceptance criteria

1. An administrator opens the wizard from **Approval → Manager → Migrate Approval Assignments**; a non-system-administrator cannot run the migration.
2. Without a selected user, both scopes process tasks according to the existing behavior and company boundaries.
3. With a selected user, active tasks with at least one matching group are processed; tasks without a matching group, including tasks that list only a direct user, are skipped.
4. Under **Selected tasks**, process only selected eligible tasks. Reject an empty selection.
5. For tasks that pass the filter, create missing assignments for all direct users and group members resolved by active approval workflow lines, not just for the selected user. If the workflow resolves no recipients, create no assignments. The wizard does not add delegates.
6. Rerunning the migration does not duplicate existing active assignments or delete history. With **New Assigned** unchecked, a new assignment date follows the task request date, including an empty value. When checked, retain the synchronization date. This option does not change dates on existing assignments.
7. The summary counts processed and skipped tasks, created and archived assignments, and tasks without recipients. If no group matches, no tasks are processed and no assignments are created.

## Verification status

The implementation was tested on Odoo 16 using a temporary development database. Seven wizard tests passed, including group filtering, recipients, company boundaries, access, menu, and rerun behavior. Browser testing of the form has not been verified.
