# Delegation Approval Test Scenarios

Use this document in a separate test session to verify delegation changes in `amr_approval`, including `approval.task.user` assignments and their links to `approval.audit.log`.

## Preparation

- Use an isolated Odoo test database and ensure `amr_approval` is upgraded to the commit under test. Record the database name, commit, addon version, and test time. Do not reset or modify a production database.
- Ensure the browser host can reach Odoo. The address and stack instructions are in [`odoo-devenv`](../../../../.agents/skills/odoo-devenv/SKILL.md) and the [worktree reference](../../../../.agents/skills/odoo-devenv/references/worktree-guide.md); verify them again before testing.
- Prepare an administrator, requester, approver/delegator A, delegate B, delegator C, and unauthorized user D. Prepare companies 1 and 2 for multi-company scenarios.
- Enable **Approval Task per User** for B. Ensure each test role has read access to the relevant document so delegation results are not confused with document ACL failures.
- Use a test document that follows the generic `approval.instance.able.mixin` → `approval.instance` → `approval.template` → `approval.template.line` router and supports delegation. Do not assume that `approval.demo` supports actions by a delegate: that model restricts actions to the selected approver.
- Ensure the applicable `approval.document`, template, and template line configuration exists. Create test data with a unique `DELEGATION-TEST-` marker; do not include credentials in results or screenshots.
- Check the **Update Approval Delegations** scheduled action. The job is scheduled every 15 minutes; in the test database an administrator may run it manually to verify activation and expiration.
- Test integration with an external delegation addon only if it is available and installed. Record its name and version; if unavailable, mark this part **Blocked/Not tested**, not passed.

## Scenarios and expected results

1. **Assignment during active delegation.** Create an active A → B delegation for the applicable company and document. Submit a document to A. As B, open Waiting Approval, which uses `approval.task.user`. B's assignment appears once, and the administrator can see assignments for both A and B.
2. **Show Detail and approve.** As B, open the document from the assignment through Show Detail and approve it. The document and task reach the expected status; the assignment is no longer active. The approval audit records B as the actor, A as the delegator, and links `approval_task_user_id` to B's assignment.
3. **Reject and audit.** Repeat with a new document and reject it. Verify that the status and rejection reason match the configuration, and that the rejection audit references B's assignment and correctly records B and A.
4. **Delegation created after a task is waiting.** Submit a task to A before creating the delegation. Activate A → B. B's assignment appears on the existing task without duplication. After revoking and recreating the delegation, the old assignment record remains inactive with `done_date`, and the new assignment uses a different record.
5. **Revocation.** Revoke A → B while the task is still waiting. Verify that B's assignment no longer appears in the active list, its history remains available to administrators, and B cannot open or act on the task through a direct action. A retains the rights granted by the task.
6. **Expiration and scheduled activation.** Test a delegation that passes its end date and run the scheduled action. Verify that delegation status and the active list are updated, the old assignment is retained, and B's access is denied. Also test a delegation in Prepared status that becomes effective: after the job runs, a new assignment appears. Record that the list may lag until the job runs (up to 15 minutes), while action access must be checked when the action is taken.
7. **Overlapping delegations.** Use a task genuinely assigned to both A and C, with active delegations A → B and C → B. Verify that assignments can be distinguished by delegation. Revoke A → B; only A's related assignment ends. B can still act through C → B, and the audit points to the correct assignment and delegator C.
8. **Document restrictions.** Restrict A → B to specific documents. B can open and act on a listed document. Show Detail and direct approve/reject are denied for an unlisted document or when its document type cannot be determined. Check the list and assignment history after changing the configuration.
9. **Multi-company.** Verify that a delegation whose company differs from the task's company grants no access, even if A and B belong to both companies. Also test removing B's access to the task company and granting it again: the earlier assignment ends, and a new assignment is created when B becomes eligible again. Verify that direct actions do not bypass company boundaries.
10. **Unauthorized user.** Verify that D cannot see B's assignment or open or act on its task. Ensure document read access is checked separately from delegation rights.
11. **External addon, if available.** Repeat scenarios 1–10 with the external delegation addon installed, without mocks. Record behavioral and configuration differences, including conflicts with that addon's overrides.

## Reporting

For each scenario, record **Passed**, **Failed**, or **Blocked**, reproduction steps, accounts/roles, related documents and assignments, actual and expected results, and evidence that contains no credentials. Include the database, commit, addon version, time, and test configuration/data changes. Do not claim the full integration passed if browser or external-addon scenarios are blocked. Payment Request testing remains out of scope.
