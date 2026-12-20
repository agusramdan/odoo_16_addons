# Browser Test Prompt: Approval Demo and Assignment Audit

You are an Odoo 16 tester. Test the Approval Demo, Waiting Approval menu, assignment history, and approve/reject audit through a browser in workspace `cmpsup-eos-00013`.

## Environment and constraints

- Use an isolated test database. Workspace instructions are available in [`odoo-devenv`](../../../../.agents/skills/odoo-devenv/SKILL.md) and the [worktree reference](../../../../.agents/skills/odoo-devenv/references/worktree-guide.md); the listed internal address is `http://odoo-cmpsup-eos-00013:8069`. Verify the correct address, database, and service state before starting.
- Ensure `amr_approval` is upgraded to the code under test. Record the commit and database. If the target is not a test database or cannot be identified with confidence, stop before changing data and request the correct test environment.
- Use administrator and test accounts that are available or created specifically for testing. Do not include passwords in reports, screenshots, or logs.
- Create documents with names prefixed by `BROWSER-TEST-` and a unique marker so they can be found again. Record any required configuration changes.
- Full delegation testing is deferred for now; do not claim it passed. Payment Request testing is also out of scope.
- Do not reset the database, delete existing data, or change production configuration. If a step cannot be completed through the available interface or permissions, record it as blocked.

## Preparation

1. Sign in as an administrator. Confirm that **Approval Demo** and **Approval Task per User** are available in Settings, and enable them for the scenarios that require them.
2. Prepare a requester, approver A, approver B, and a user outside the demo group. Configure group membership so the two Waiting Approval menus can be tested separately. Ensure the requester and approvers used for demo documents can access the demo feature.
3. Confirm that the **Approval Demo**, **Waiting Approval**, administrator **Approval Assignments**, and audit-list menus are available to the appropriate roles. Record menu names if labels differ in this environment.
4. Inspect the generated button configuration for Approval Demo in `approval.document`. The base form must have the appropriate Request Approval, Approve, Reject, and Reset To Draft actions without duplicate buttons. Do not change template configuration or manually create buttons as a testing prerequisite.

## Scenarios

1. **Access and creation.** As the requester, create a Draft demo document and select approver A from the demo-group members. Confirm that demo-group members can read the document and users outside the group cannot access the menu or record. Confirm that approver selection is limited to demo-group members.
2. **Request and immediate assignment.** Submit the document. Confirm that its status becomes Waiting Approval and that the administrator can see approver A's assignment before A opens the Waiting Approval menu. Open the menu as A and confirm exactly one assignment appears for the document.
3. **Approve through the new menu.** As A, open the document from the Waiting Approval menu that uses `approval.task.user` through Show Detail, then approve it. Confirm that the document is Approved, the assignment no longer appears as an active task, and the assignment history remains available to the administrator.
4. **Approval audit.** As an administrator, open the audit list and show the **Approval Assignment** column if it is hidden. Confirm that the new approval audit identifies the document, A as the actor, and A's correct assignment. Confirm that the inactive assignment remains traceable.
5. **Reject and resubmit.** Create a new document for A. As A, reject it; confirm the Rejected status and that the rejection audit points to A's assignment. As the requester, reset it to Draft and submit it again. Confirm that the old assignment and audit remain and exactly one new assignment is active.
6. **Legacy menu and direct access.** Use an approver outside the Approval Task per User group but with demo access to test the legacy Waiting Approval menu that uses `approval.task`. Make a decision through that menu. Test another document opened directly through the Approval Demo menu. For both paths, confirm that the decision audit points to the acting user's assignment.
7. **Deny another user's action and test self-approval.** Confirm that B can read the demo document but cannot approve or reject a document assigned to A. Create another document with the requester as the approver and confirm the requester can approve it.
8. **Approver replacement.** On a Waiting Approval document assigned to A, confirm that neither the requester nor administrator can replace A while A remains in the demo group. Remove A from the demo group on the test account, then select B as requester or administrator. Confirm that A can no longer act, A's assignment becomes inactive, B's assignment becomes active and appears in B's Waiting Approval list, and both records remain in history. As B, approve and confirm that the audit points to B's assignment.
9. **Disable and re-enable.** As an administrator in the test database, disable the demo feature and confirm users who no longer belong to its group cannot access it. Re-enable it and confirm that documents, assignment history, and audit history remain available. Preserve or restore the environment's original configuration afterward.

## Reporting

For each scenario, report **Passed**, **Failed**, or **Blocked**; the account/role used; brief steps; observed and expected results; and relevant screenshot or record references without credentials. Include the database, commit, test time, configuration changes, and any blockers or test data created.

For failures, provide reproduction steps and the error message. Do not conclude that the feature passed if a scenario is blocked. Explicitly state that full delegation testing and Payment Request testing were not performed.
