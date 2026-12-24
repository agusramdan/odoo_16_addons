# Implementation Notes

## Design and approval

The Owner approved the specification, ADR, acceptance criteria, and TDD seams in the conversation on 2026-12-17 UTC. The approved seams are cron processing, retry of a failed batch with its stored action, and validation of the action model in Settings.

## Red-Green slices

1. The test for a line-to-assignment relation failed because `reminder.task` was not in the registry. Importing the model and adding a one-to-many relation and source foreign key made the test pass.
2. The Settings action-validation test failed because the field was missing. Adding the global configuration field, domain, and target-model constraint made it pass.
3. The test grouping due assignments by recipient failed because the cron did not create batches. Adding the filter, grouping, snapshot lines, server action, and batch status made it pass.
4. The schedule-update test failed because the count and next time did not advance. Updating source assignments and lines after successful action execution made it pass.
5. The action-failure test verifies database rollback, failed status, an unchanged source schedule, and no automatic retry.
6. The initial retry test failed because `action_retry` was unavailable. Implementing administrator retry on the same batch with its stored action made it pass.
7. The cron schedule test failed because the record was inactive and targeted the wrong model. An active daily cron on `reminder.task` at 01:00 UTC made it pass.
8. Tests for menu access, status forms, ACLs, and retry guided the addition of views and administrator rights. Non-administrator access tests and action-configuration restrictions also passed after the field and cron were restricted.

## Implementation

- `reminder.task` stores status, attempt time, server action, error, and one-to-many lines. Each line stores the source assignment and a snapshot for batch details.
- The cron selects active, notification-enabled assignments that are due, groups them by recipient, creates one batch per recipient, and runs the stored action.
- The action runs in a savepoint. The source schedule is updated only when the action succeeds. A failed batch continues to prevent automatic duplicates until an administrator retries it.
- Settings stores one global action targeting `reminder.task`; only system administrators can change it. The due datetime field is indexed for cron searches.
- Views, menus, ACLs, the specification, ADR, glossary, and developer guide were aligned. Incorrect demo XML references were fixed so fresh installation can load the addon.

## Regression fixes

The first full-suite run produced 6 failures and 14 errors. A focused run identified root causes in delegate synchronization when `approval_model` was empty, template lookup using a nonexistent field, recipient fallback for templates without a line, failure to recheck assignment access, and the legacy group restriction on the Waiting Approval menu.

The fixes preserve explicit task recipients, reconcile active assignment identities with eligible delegations, restore access checks when opening an approval, and remove the legacy group restriction when updating the module. An empty model/template line is now handled safely.

After the fixes, `TestUserDelegationSearch` passed 13/13, `TestWaitingApprovalMenu` passed 37/37, and all 75 `amr_approval` tests passed on module update and fresh installation using Odoo 16/PostgreSQL 15. These results are provisional because they ran in a locally controlled Docker environment, not an independent runner.

Testcontainers integration/browser verification was waived through WAIVER-01, and whole-addon coverage was waived through WAIVER-02, with the Owner's approval for this task snapshot only. Coverage remains unmeasured, and the Testcontainers results remain blocked/not run. The local suite remains provisional; the waivers do not change those actual results.

## Commit status

This reminder task has not been committed. The earlier commit instruction referred to a previous documentation task; this task remains in the working tree for review.
