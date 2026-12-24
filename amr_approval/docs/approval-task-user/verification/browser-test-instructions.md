Run repeated browser testing against the following Odoo application:

URL: https://erp-amr_approval-test13.amr_approvalrima.com

## Objective

Verify the per-user Waiting Approval feature against the codebase changes. Run each scenario end to end, record actual results, and do not mark a scenario as passed unless it was actually run.

## Testing rules

- Use only databases and test data that are authorized for modification.
- Do not delete data or change production configuration.
- If a step requires another account, use an available test account. Record if the account or access is unavailable.
- Reload the page after each configuration or assignment change before checking the result.
- Record the account/role, steps, expected result, actual result, and PASS/FAIL/BLOCKED status.
- For each finding, include reproduction steps and the visible error message.
- Repeat the core scenarios once after the first pass to check consistency and duplication.

## Scenarios

1. **Administrator enables the feature**
   a. Sign in as an administrator and open Settings > Approval Addons.
   b. Record the initial status (enabled/disabled) of “Approval Task per User” and identify the test account to use.
   c. Enable the feature, click Save, and reload the page.
   d. Confirm that the setting remains enabled and no error is shown.
   e. Open the test approver's user record and add the feature group if needed. Record the group change.
   f. Check several internal test accounts to confirm that enabling the group has the expected effect; do not modify non-test accounts.
   g. Record the configuration before and after the test. After all scenarios, restore the initial feature and test-account group settings if needed, then verify restoration.

2. **Menu access by group**
   a. Prepare two regular internal accounts (not administrators): approver A, who belongs to the feature group, and user B, who does not. Record both logins and group memberships; do not modify non-test accounts.
   b. Sign in as approver A. Confirm that the per-user Approval > Waiting Approval menu is visible and the legacy Waiting Approval menu is not shown at the same time.
   c. Sign in as user B. Confirm that the legacy menu remains available and the per-user menu is hidden.
   d. Confirm that regular users do not gain access to the administrative Approval Assignments menu unless the access configuration under test explicitly permits it.

3. **Waiting Approval list**
   a. As approver A, open Waiting Approval.
   b. Confirm that only A's active assignments appear; record the test task and row count.
   c. Sign in as approver B (another regular account in the feature group) and confirm A's task is hidden. Verify that B's task appears if one exists.
   d. Confirm that completed tasks are hidden. Reload the page and reopen the menu several times.
   e. Confirm that the list remains consistent and does not create duplicate assignment rows.

4. **Open a document**
   a. Click **Show Detail** on a task row.
   b. Confirm that the related document opens correctly.
   c. Try with an account that is not authorized to open the document or task.
   d. Confirm that access is denied and the document content is not opened.

5. **Change task recipient**
   a. As an administrator or authorized user, change the recipient or approver group for a pending test task.
   b. Confirm that the new recipient sees the task after reloading.
   c. Confirm that the removed recipient can no longer see or open the task.
   d. Confirm that the change does not create duplicate active assignments.

6. **Complete a task**
   a. Complete one approval using the application's available workflow.
   b. Confirm that the completed task no longer appears in Waiting Approval.
   c. If the administrative **Approval Assignments** view is available, confirm that history shows active/inactive status and the appropriate assignment and completion dates.
   d. Do not treat assignment closure as evidence of who approved or rejected; verify the actor in approval history if available.

7. **Data access boundaries**
   a. As regular approver A, try to access B's test task using available application navigation; confirm that access and document content are denied.
   b. As a regular user outside the feature group, try to access the per-user Waiting Approval URL/menu directly; confirm access is denied or no data is returned.
   c. As an administrator, confirm that the administrative list is readable.
   d. Confirm that administrator read access does not automatically grant the right to approve or reject a task that is not assigned to them.

8. **Repeatability**
   a. Repeat scenarios 2, 3, and 5 with different test data or after an approved test-data reset.
   b. Compare the two runs, especially row counts, task recipients, document access, and task status.
   c. Report any differences between runs.

## Report format

- Test time:
- Accounts and roles:
- Scenario:
- Steps:
- Expected result:
- Actual result:
- Status: PASS / FAIL / BLOCKED
- Evidence: page URL, record name, or error message (do not share passwords/tokens)
- Reproduction notes:

Do not test the Demo Approval or Payment Request workflow as part of this test unless requested separately. The specification mentions Demo Approval, but the changes under review do not show that the full demo UI and workflow are available. Report if that feature is required but cannot be found.
