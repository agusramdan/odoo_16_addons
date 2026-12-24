# Executive Summary: Approval Task per User

## Executive summary

**Approval Task per User** provides an approval list based on each user's assignments. The feature is controlled through Settings and the `Approval Task per User` group. `approval.task` continues to store workflow tasks, while `approval.task.user` stores one assignment record per recipient.

The new menu searches for assignment records already available to the current user. Since opening the list no longer prepares missing records, list completeness depends on assignment provisioning and migration of older tasks.

## Before and after

| Aspect | Before the menu change | After enabling the feature |
| --- | --- | --- |
| Waiting Approval lookup | The `approval.task` list used `search_filter_user_have_access_to_approval` to determine eligible tasks. In the general path, it considered user and group relations and delegators, and could check document access for each candidate. | The window action displays `approval.task.user` with the domain `[('user_id', '=', uid)]`. Odoo filters inactive records by default. The menu does not search `approval.task` to build the list. |
| Approver experience | Users saw tasks that passed the applicable search and checks. | Users see active assignment records already available to them and can open the document through **Show Detail**. Approval rights are checked again when the document is opened. |
| Administrator monitoring | The manager menu focused on the approval-task list. | **Approval → Manager → Approval Assignments** displays existing assignment records to system administrators with read-only access. |
| Data access | The old list relied on access checks for the task and, depending on context, its related document. | Members of the feature group can read only their own assignment records. System administrators can read all assignment records; this does not automatically grant approval rights. |
| Activation and compatibility | Waiting Approval used the `approval.task` list. | Feature-group members use the new list; users outside the group continue to use the `approval.task` list. |
| Existing tasks | Tasks that passed the old search could appear in the old list. | A task appears in the new list only if an active `approval.task.user` record exists for the recipient. Opening the menu does not create missing records. |

## Search complexity and Allowed Cost Center

In the general path, `search_filter_user_have_access_to_approval` searches tasks through task-user and task-group relations, considers delegators, and combines the results. When the context requests document-access checks, each candidate is checked against the source document's ACLs and record rules.

**Allowed Cost Center** can add to the cost of those checks when a cost-center record rule applies to the source document: being an approver does not always mean that a user may read the document. Cost center is one factor; user, group, and delegation relations also contribute to complexity. Rule configuration depends on the addon and database; the analytic-account rule in the `allowed_cost_center` addon is inactive by default.

The new list query is simpler because it retrieves existing assignments for a user. This does not remove the requirement to satisfy ACLs and record rules for the source document. Access must still be checked when opening the document, and assignment provisioning must keep recipient data complete and accurate.

## Performance estimate

A direct search on per-recipient records **may** make Waiting Approval faster than the old search, which calculated candidates across several relations. The benefit depends on data volume, indexes, access configuration, and assignment-maintenance cost.

No benchmark currently proves an improvement or percentage. Compare both menus on the same dataset and configuration, including relevant cost-center rules, before setting a performance target or making a performance claim.

## Limitations and follow-up

- Initial recipient-record creation when a task is created still depends on whether the task creator belongs to a particular group. Tasks without recipient records do not appear in the new list; assignment provisioning and preparation of older data remain to be completed.
- The administrator list also includes only assignment records that have already been created and may not cover every pending task.
- The assignment-history design, `assigned_date`, `done_date`, and KPI data sources are documented in the specification but are not claimed to be fully implemented. KPI dashboards are planned separately.
- Delegation and Payment Request integration testing are outside the current test scope. A demo approval flow to help test the real workflow is still planned.
- Concurrent access was tested on an earlier record-preparation flow. The current menu no longer performs that preparation, and that test is not retained as an automated test.

## Verification

A total of **19 Odoo tests related to the feature** passed on an isolated test database after the menu was switched to a window action. List tests used existing assignment records as fixtures; these results do not prove that all recipient records for old and new tasks have been created or migrated.
