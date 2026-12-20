status: PASSED_WITH_WAIVER
iteration: 2
review_status: APPROVED
review_iteration: 2
tested_base: cc31d7b4e9e32d8c1a0f14a945f6c09b937dbfcd
working_tree: uncommitted
source_test_snapshot_sha256: 102d84b4e514a04af507f6f603e0dcae9e0a352c91d634a8f3e6a1678f9d13e1

# Verification report

## Summary

All 12 reminder tests and the full `amr_approval` regression suite passed in a manually controlled Odoo 16/PostgreSQL 15 Docker environment. On a clean database, Odoo reported **0 failures and 0 errors among 75 tests** (85 test jobs in the stats line). The run is supplemental and provisional because it was not independently attested.

The first full run on this task snapshot had 6 failures and 14 errors. The follow-up work fixed invalid approval-model lookups, delegation assignment reconciliation, an empty-template setup path, access checks, and legacy menu visibility. The full suite then passed both as an addon update and on a fresh install.

The Owner-approved Testcontainers and whole-addon coverage waivers cover the unmet verification requirements for this task snapshot. The runner still cannot start against Odoo 16, browser verification was not run, and coverage was not measured. These actual results remain blocked/not run; neither waiver changes them into passes. The verification gate is **PASSED_WITH_WAIVER**. PR handoff still requires the repository's commit criterion to be satisfied; no task commit was authorized or created.

## Acceptance criteria

| AC | Result | Evidence |
|---|---|---|
| AC-01 | Provisional pass | `test_cron_is_active_daily_at_0800_wib` checks the active daily `reminder.task` cron and its 01:00 UTC next call. |
| AC-02 | Provisional pass | `test_cron_groups_due_assignments_per_receiver_and_runs_action` covers due, future, inactive, notification-disabled, no-recipient, and no-task assignments. |
| AC-03 | Provisional pass | The grouping test checks one batch per receiver and one line per due assignment. |
| AC-04 | Provisional pass | The source-link and grouping tests check the O2M relation and copied snapshot values. |
| AC-05 | Provisional pass | `test_settings_rejects_action_for_another_model`; successful server-action tests use a `code` action, not only `notif_approval`. |
| AC-06 | Provisional pass | `test_cron_without_action_logs_and_leaves_due_assignment_unchanged`. |
| AC-07 | Provisional pass | Success and failure tests assert batch `sent`/`failed`; email delivery remains separate. |
| AC-08 | Provisional pass | `test_success_advances_each_assignment_by_template_interval_once` checks reminder count, last/next time, and duplicate suppression. |
| AC-09 | Provisional pass | `test_failed_action_keeps_assignment_due_without_automatic_retry` checks rollback, error, unchanged schedule, and no auto retry. |
| AC-10 | Provisional pass | `test_manual_retry_reuses_batch_and_action_saved_on_it` checks the same batch/lines, saved action, and success-only source update. |
| AC-11 | Provisional pass | `test_admin_menu_exposes_status_and_retry_and_batches_are_admin_only` checks menu, form state/error/retry, and ACL behavior. |
| AC-12 | Source-verified, not separately runtime-tested | Settings uses a global `config_parameter` with no company-specific storage. |

## Commands and results

### Full addon suite on a clean database

Environment: `reminder-tdd-odoo16-testenv:latest` (local image ID `38b6b46bf7ba`) with `postgres:15-alpine`, mounted addon snapshot above. This is a direct Docker run, not Testcontainers.

```sh
docker run --rm --network reminder-dev-net \
  -v /home/paseo-dev/paseo/home/.paseo/worktrees/3qn1gkkr/cmpsup-eos-00013:/mnt/extra-addons \
  -e HOST=reminder-dev-db -e USER=odoo -e PASSWORD=odoo \
  reminder-tdd-odoo16-testenv:latest odoo \
  --db_host=reminder-dev-db --db_port=5432 --db_user=odoo --db_password=odoo \
  --database=reminder_full_fresh_final \
  --addons-path=/usr/lib/python3/dist-packages/odoo/addons,/mnt/extra-addons \
  --test-enable --test-tags=/amr_approval --stop-after-init \
  -i amr_approval --log-level=test
```

Result: **0 failures, 0 errors of 75 tests**. The Odoo stats line reports 85 test jobs. `/tmp/reminder-full-fresh-final.log` contains the run output.

### Full addon suite after module update

The same environment ran `--test-enable --test-tags=/amr_approval --stop-after-init -u amr_approval` against the temporary regression database. Result: **0 failures, 0 errors of 75 tests**. `/tmp/reminder-full-suite-final.log` contains the run output.

Focused regression runs also passed: `TestUserDelegationSearch` **13/13** and `TestWaitingApprovalMenu` **37/37**. The reminder class contributes 12 tests to the full suite. All direct Docker outcomes remain provisional because the runner/result collection was not independently attested.

### Regression defects corrected

- A task without `approval_model` now yields an empty approval-line recordset during recipient synchronization.
- Template lookup uses the existing model-based search API; it no longer searches for a nonexistent `transaction_model_name` field.
- Recipient sync reconciles active assignment identities against the current eligible delegation set and archives obsolete assignments.
- An empty template line falls back to explicit task recipients, and `create_approval_task_user` retains its default delegation behavior.
- Opening an assignment again checks both assignment access and current task approval rights.
- The legacy Waiting Approval menu remains available to users without the per-user feature group, including after module update clears its old group restriction.

Review update: the two explicit assignment read checks in `action_approval_transaction` were subsequently removed. The test results above describe the earlier code snapshot and do not verify the current code. Task and document access checks remain separate.

## Testcontainers gate

Attempted the prescribed command:

```sh
docker exec cmpsup-eos-00013-odoo-1 python3 \
  /mnt/extra-addons/.agents/skills/odoo-testcontainers/scripts/run_test.py \
  --repo /mnt/extra-addons --odoo-version 16 \
  --module amr_approval --mode integration
```

Actual result: argument validation rejected Odoo 16; the runner only accepts Odoo 13 and PostgreSQL 10. No Testcontainers integration run started. Browser tests were not run. WAIVER-01 in `amr_approval/docs/daily-approval-reminders/verification/waiver.md` covers this task's Testcontainers integration and browser/UI verification; it does not change their actual blocked/not-run results.

## Whole-addon statement coverage gate

Attempted the prescribed command:

```sh
sh .agents/skills/odoo-unit-test/scripts/run_tests_in_docker.sh \
  --coverage --coverage-min 80 --addon amr_approval
```

Result: exit 2, `Cannot map /workspace to a Docker-host path; run from the configured development container.` The repository has no `.devcontainer/Dockerfile.unittest` or `amr_approval/tests/unit/`. The documented runner requires Python 3.7.3 while this addon targets Odoo 16; the direct Odoo 16 image has no `coverage` module. Coverage was not measured. WAIVER-02 in `amr_approval/docs/daily-approval-reminders/verification/waiver.md` waives the threshold for this task snapshot; it does not turn the unmeasured result into a pass.

## Other checks and cleanup

- `git diff --check`: pass.
- Fresh database install and full regression suite: pass provisionally.
- Test database container `reminder-dev-db` and network `reminder-dev-net` were removed after the runs. Local test images remain cached.
- No commit was created for this task.

## Gate status

Reminder behavior and full addon tests pass provisionally. Testcontainers integration/browser checks and whole-addon coverage are waived for this task snapshot under `amr_approval/docs/daily-approval-reminders/verification/waiver.md`; their actual results remain blocked/not run and unmeasured. The verification gate is **PASSED_WITH_WAIVER**. Whole-addon coverage should be measured with an Odoo 16-compatible runner before release. PR handoff is not complete because the task changes remain uncommitted and no task commit was authorized.
