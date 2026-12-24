# Implementation Plan: Migrate Approval Assignments by User

Reference: [Migration specification](spec-migrate-approval-assignments.md). Keep the change limited to the wizard, menu, and related documentation.

## Current state

The Python and XML wizard covers the Manager menu, optional user filter, and skipped-task counts. Wizard tests cover group filtering and existing migration behavior.

## Implementation results

The wizard and menu have been updated. On a temporary Odoo 16 development database, the module update succeeded and seven wizard integration tests passed, covering group matching, recipients, company boundaries, menu, access, and repeated migration. The temporary database has been removed. Browser testing of the form has not been verified; addon-wide coverage has not been measured.

## Work steps

1. **Review menu and access.** Confirm that the menu is under Manager after the module update and that the migration action and method remain restricted to system administrators. Preserve the existing XML ID so the old menu is updated.
2. **Review user filtering.** Confirm that the user can be unset or one user can be selected. In both scopes, enforce at least one matching group on the server; a task assigned directly to a user without a matching group must not pass. Ensure task selection and execution results are consistent, including when the user is changed or cleared.
3. **Review processing and summary.** Preserve active-task and allowed-company boundaries, recipients used by the migration helper, assignment dates, and duplicate protection. Calculate `skipped` according to the specification scope; a user with no matching groups results in zero processed tasks.
4. **Add relevant verification.** Extend wizard tests for both scopes with and without a filter, matching and nonmatching groups, direct recipients without a matching group, and users without matches. Verify that all recipients of eligible tasks receive assignments, result counts are correct, and reruns do not duplicate assignments. Include inactive tasks and disallowed companies, and verify administrator and non-administrator access.
5. **Verify Odoo integration.** Update the module in a suitable development environment, check menu placement and access, form-filter changes, and migration results on sample data. Run relevant tests and record actual results or blockers.
6. **Review documentation and diff.** Align the user guide and glossary with verified behavior. Preserve existing working-tree changes and record verification limitations.

## Definition of done

All acceptance criteria in the specification are met, relevant tests and integration checks pass, and results are recorded. If a check cannot be run, report it with the reason; do not claim the behavior was verified.
