# Plan: Daily Approval Reminders

Status: implementation completed based on the TDD seam approved by the Owner on 2026-12-17 UTC. The `amr_approval` suite passed 75/75 provisionally on a clean database and during update. The verification gate is `PASSED_WITH_WAIVER`: the Owner waived Testcontainers and addon-wide coverage specifically for this task snapshot. Coverage remains unmeasured. The Owner instructed that the changes and documentation be committed and pushed on 2026-12-18 UTC. See `amr_approval/docs/daily-approval-reminders/verification/waiver.md`, `amr_approval/docs/daily-approval-reminders/verification/review-report.md`, and `amr_approval/docs/daily-approval-reminders/verification/test-report.md`.

## TASK-01: Baseline and specification

- [x] Inspect the existing assignment, reminder, template interval, configuration, cron, and notification models and flows.
- [x] Record the current behavior and business rules.
- [x] Write a versioned specification containing acceptance criteria, an ADR, and intent.

## TASK-02: Batch and line models

- [x] Add lifecycle status, stored action, attempt timestamps, and error information to `reminder.task`.
- [x] Replace the source-assignment M2M with an O2M to `reminder.task.line`; add the source FK and snapshot fields.
- [x] Prepare administrator ACLs and views/menus for status and retry of failed batches.

## TASK-03: Configuration and scheduler

- [x] Add a global Settings action targeting the `reminder.task` model and validate the model.
- [x] Schedule an active daily cron at 08:00 WIB on the correct model.
- [x] Implement the due filter, grouping by recipient, batch creation, and duplicate prevention for pending/processing/failed batches.
- [x] Run the server action once per batch with the appropriate active record and recipient context.
- [x] Update source-assignment schedules only when the action succeeds; log failures and leave the schedule unchanged.

## TASK-04: Retry and status

- [x] Implement administrator retry on the same batch using the stored action.
- [x] Ensure `sent` means the action executed without an exception; track email delivery separately through `mail.mail`.

## TASK-05: TDD and verification

- [x] After agreeing on the seam, write the first failing test for due-assignment grouping, then implement the smallest slice.
- [x] Continue with one test/implementation slice at a time for no action, success, exception, retry, settings validation, and cron.
- [x] Run the repository-required tests, existing regression tests, and relevant Odoo integration tests. The full suite passed 75/75 provisionally on update and fresh install; blocked runner results are recorded in `amr_approval/docs/daily-approval-reminders/verification/test-report.md`.
- [x] Report addon-wide coverage separately, or document the required blocker/waiver. Coverage remains unmeasured because the runner requires `/workspace` and a Python 3.7.3 image that is unavailable; the Owner approved WAIVER-02 specifically for this task snapshot. Measurement is still required before release.

## TASK-06: Review and documentation

- [x] Review the diff against the specification, ADR, acceptance criteria, security, and ORM performance.
- [x] Update developer model/API documentation if required by the generator or source contract.
- [x] Record review and test results. Commit/push after the Owner gives the instruction.
