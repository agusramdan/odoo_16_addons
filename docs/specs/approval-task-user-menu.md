# Specification: User-Specific Approval Menu

## Problem statement

Users need to find approvals waiting for their action, including delegated approvals. The current menu uses `approval.task`, while the `approval_task_user` feature provides one record per recipient. Recipient-specific records are not always available for older tasks or tasks created by users who do not belong to that group.

## Solution

Add `amr_approval.current_user_waiting_approval_task_user_menu` as a counterpart to the existing menu. The new menu uses `approval.task.user` for users in the feature group; users outside the group continue to use the existing `approval.task` menu. The list must include all older and new tasks that are still pending, follow the applicable recipients and delegations, and preserve the existing approval workflow.

## User stories

1. As an administrator, I want to enable the feature through the existing settings and group so authorized users can use the recipient-specific list.
2. As a user in the group, I want to view my approvals in a recipient-specific list so I can find my work easily.
3. As a user outside the group, I want to keep using the existing list so my work is not disrupted.
4. As the primary recipient, I want to see older tasks that are still pending when the feature is enabled so I do not miss an approval.
5. As the primary recipient, I want to see new tasks regardless of whether the task creator belongs to the group so my list is complete.
6. As a delegate, I want to see tasks delegated to me while the delegation is active so I can act on time.
7. As a user, I want the list to reflect delegations being added, revoked, or expiring so I see only tasks I am currently authorized to handle.
8. As a user, I want to open the related document and approve or reject it according to my current rights so the workflow can proceed.
9. As a user, I want completed tasks to disappear from the pending list so it remains relevant.
10. As a user, I want access to recipient records restricted to my own records so other recipients' data is protected.
11. As an approval administrator, I want to view all recipient records so I can monitor approvals.
12. As an approval administrator, I must not be able to modify or delete records belonging to other users so action rights remain restricted.
13. As an administrator, I want synchronization to be rerunnable without creating duplicate records so the list remains accurate.

## Implementation decisions

- The scope includes the existing `amr_approval.current_user_waiting_approval_menu` and the new counterpart, `amr_approval.current_user_waiting_approval_task_user_menu`. Menus with the same name in other modules are out of scope.
- Show the new menu to users in the feature group and the existing menu to users outside the group, so each user sees one applicable menu.
- Use the existing `approval_task_user` group and setting. Select the menu model based on each user's group membership.
- When the feature is disabled for a user, preserve the current `approval.task` menu behavior.
- Create and synchronize `approval.task.user` records for every recipient of a pending task, including existing tasks, regardless of the task creator's group. Repeated synchronization must be idempotent.
- For active tasks, derive recipients from the approval workflow configuration (`approval.template.line` and the applicable approval line) and its active delegations. Runtime assignment creation or synchronization must not use the legacy `approval.task.user_ids` and `approval.task.group_ids` fields. Keep those fields only as input sources for wizards and historical migration processes.
- Tasks without an applicable template line must not receive recipients from legacy fields. Historical migrations that read legacy fields must remain explicit and separate from runtime synchronization, and must not change the recipient source for new tasks.
- Reconcile recipient records with applicable delegations, including when a delegation expires; reflect task status changes in the list.
- Use Odoo record rules to restrict regular users to their own assignment records. Approval administrators may read all records but may not modify or delete another user's records. System processes may maintain the records they require.
- Preserve approval-right checks when opening, approving, and rejecting tasks; read access for an administrator does not itself grant approval rights.
- Verify the exact approval-administrator group, synchronization when a delegation expires, and handling of overlapping delegation records against the existing implementation during development.

## Testing decisions

- Test user-visible behavior through Odoo menu actions and approval operations, not internal record-creation details.
- Test users inside and outside the group; old and new tasks; creators outside the group; active, revoked, and expired delegations; completed tasks; and repeated synchronization. Runtime fixtures must assign recipients through approval workflow configuration or lines, not through `approval.task.user_ids` or `approval.task.group_ids`.
- Verify runtime reconciliation does not derive recipients from legacy fields, including for tasks without a template line. Test reading `user_ids` and `group_ids` only as part of historical migration tests.
- Test record rules for cross-user read access, administrator read access, and administrators being denied modification or deletion of another user's records.
- Verify that opening a document and approving or rejecting it still respects applicable rights. Inspect relevant approval test patterns in other modules before choosing fixtures; `amr_approval` had no tests directory when this specification was written.

## Out of scope

- Changing an approval menu with the same local ID in another module.
- Redesigning the approval workflow or granting new approval rights to administrators.

## Notes

These decisions describe the agreed behavior; they do not claim that the behavior is already available. Action selection and migration mechanisms must remain compatible with existing settings and data.

## Design seams

- Place the recipient-reconciliation interface in the `approval.task.user` module. Callers provide tasks; the module determines applicable recipients and delegations, then reconciles records idempotently. Task creation and preparation of older tasks use the same interface; callers do not determine recipient-record details themselves.
- Keep the menu interface as an Odoo action. The recipient-specific menu action must show only tasks the current user can still approve, and opening a document must use the applicable task-access checks.
- Reconciliation and direct access checks must account for time-based changes because a delegation can expire without a record changing. Periodic reconciliation alone does not guarantee immediate access revocation.
- Test behavior at the menu-action and record-rule seams. Do not replace access rules with a menu domain alone; system processes that need broader access must use it in a controlled way.

## Scope clarification: delegation

Delegation is a separate feature. Changes in `amr_approval` include synchronizing assignments when a delegation is created, changed, revoked, or deleted, and periodic updates for activation and expiration. The job runs every 15 minutes; while it is pending, access rights are still checked against the delegation's current state when an action is taken. Integration with an external delegation addon requires separate testing.

Retesting in `amr_approval` covers delegate assignment, Show Detail, approval and rejection through the router, audit links to the acting user's assignment and the delegator, revocation and expiration, overlapping delegations, and document and company restrictions. Integration with an active external delegation addon remains unverified.

## Testing scope clarification: Payment Request

Integration testing against the Payment Request business document is outside the current test scope. Feature testing uses the standard approval workflow in an isolated Odoo database; its results do not indicate that Payment Request integration has been verified.

## Demo document for testing

The `approval.demo` document is planned as a separate way to test approval flows and the Waiting Approval menu without Payment Request. Its behavior and scope boundaries are described in the [approval demo specification](approval-demo.md).

## Demo assignment availability for administrators

For an approval demo document, the `approval.task.user` record must be available immediately after successful submission so an administrator can monitor it before the approver opens the menu. Opening the menu later must not create a duplicate. See the [approval demo specification](approval-demo.md).

## Assignment history and timestamps for KPIs

`approval.task.user` is the per-recipient assignment history and is retained after an assignment ends. An active record means the assignment is in progress; changing it to inactive means the assignment is considered complete. A completed assignment does not by itself mean that its recipient approved or rejected the document.

Create recipient records as soon as a task is assigned. Add `assigned_date` as the recorded start time of an assignment and `done_date` as the recorded completion time, set when the assignment changes from active to inactive. `create_date` records when the row was created, and `write_date` can change on later updates; neither is the basis for KPI duration. Administrators must be able to view active and inactive history.

If several users are assigned to one task and only one makes a decision, all assignments may end. Determine the decision actor from `approval.audit.log`; do not infer it from the closure of a recipient record. KPI design must distinguish assignment counts and durations from the number of approval actions actually performed.

### Linking decisions to assignments

- A new audit log for an approval or rejection links to the acting user's `approval.task.user` record, whether the document was opened from the new menu, the existing menu, or directly. Other assignments that end at the same time are not treated as the decision actor's assignment.
- When a delegate acts, link to the acting delegate's assignment and keep the delegator in the audit record. If the actor has multiple assignments for the same task, use delegation information from the action to identify the correct assignment.
- If the assignment is unavailable or cannot be determined unambiguously, allow approval or rejection to proceed and leave the assignment link on the audit empty. Do not select an arbitrary assignment.
- Keep the decision-to-assignment link traceable after the assignment becomes inactive or the source task is deleted. Do not automatically backfill audit logs created before this change.

If the same user is assigned again after a previous assignment ends, create a new assignment record. Keep the previous record and its `done_date` so each period can be traced and calculated separately.

For records that became inactive before `done_date` was available, leave `done_date` empty if the completion time cannot be proven. Do not use `write_date` or migration time as an estimate without evidence; KPIs must treat an unknown completion time as unknown.

If the source `approval.task` is deleted, retain the `approval.task.user` history and keep it traceable to the source document. This protection must include the document identity data needed for tracing, not rely only on a task relation that may be lost.

For the first KPI phase, assignment duration is elapsed calendar time between `assigned_date` and `done_date`, including weekends and holidays. Calculate duration only when both timestamps are known. Working-hours calculations are out of scope for the first phase.

For older data, populate `assigned_date` only when the actual assignment time can be proven. Otherwise, leave it empty and treat the KPI duration as unknown. This phase provides accurate history data and an administrator list; dashboards or KPI reports are a separate phase.

The source for `assigned_date` is `request_approval_task_date` on the `approval.task` from which the assignment originated, provided that this value genuinely represents the recipient's assignment time. If the source is unavailable or cannot be shown to represent that assignment, leave `assigned_date` empty and do not treat the duration as known.

If a new recipient is assigned to the same task after the initial assignment, the new recipient's `assigned_date` is the time they were actually assigned, not the initial assignment time of another recipient. For example, if the task starts at 09:00 and a new recipient is assigned at 11:00, the new recipient's `assigned_date` is 11:00. Use the task's `request_approval_task_date` only when it matches that recipient's assignment time; later assignment changes must not alter the earlier recipient's historical timestamp.

## Required change: direct Waiting Approval lookup

The Waiting Approval menu for members of `group_approval_task_user` must display `approval.task.user` through a direct domain based on the current user and active assignment status. Opening or loading the list must not call `search_filter_user_have_access_to_approval`, search `approval.task` to calculate the list, or create and synchronize recipient records at the same time.

Previously, the menu used a server action that searched `approval.task` and prepared missing recipient records. The menu now uses a direct window action based on the user; the server action and old method have been removed.

Before switching the menu to direct lookup, ensure recipient assignments for active tasks are created and maintained when tasks are assigned or changed, and that relevant older tasks are handled through a separate preparation process. That process must be idempotent and safe under concurrent access. Keep ended assignments as history and exclude them from the active list. Record rules and access checks when opening a document still apply; the menu domain is not a substitute for security.

Tests must prove that the user's list contains the correct active assignments, excludes other users' and completed assignments, and remains complete after migration and assignment changes. Also verify that loading the list action does not search older tasks to calculate its results. Compare performance of the old and new menus on the same dataset, including the effect of relevant indexes; do not state an improvement magnitude before measuring it.

**Action change status:** The menu is now connected directly to an XML window action with the domain `[('user_id', '=', uid)]`. By default, Odoo's `active_test` behavior excludes inactive records. This change does not itself create or migrate missing recipient records; complete assignment provisioning remains separate work.

## View and document-access improvements

- Move the `approval.task.user` search and tree view definitions into a dedicated view file, following the relevant search patterns and capabilities of `approval.task`; link them to the existing user and manager actions.
- Support searching by document name, document type, company, and requester, and grouping by requester, company, and document type. The manager view also provides recipient and active/inactive status filters and shows both statuses by default.
- Provide a **Show Detail** action. Assignment buttons and other status checks are out of scope until their behavior and permissions are agreed.
- Display aging and colors as in the task list: calculate from `assigned_date` and, for completed assignments, stop at `done_date`. Do not show aging when a required timestamp is unknown.
- Do not hide an assignment from the user's list solely because ACLs or record rules restrict access to its source document. The recipient may see the assignment name and description according to assignment-record access rights. Opening the source document must still comply with its ACLs and record rules. Administrator access to history remains subject to the agreed policy.
