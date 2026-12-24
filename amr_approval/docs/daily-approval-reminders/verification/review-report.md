status: APPROVED
iteration: 2
reviewer: Codex self-review
reviewed_base: cc31d7b4e9e32d8c1a0f14a945f6c09b937dbfcd
working_tree: uncommitted
source_test_snapshot_sha256: 102d84b4e514a04af507f6f603e0dcae9e0a352c91d634a8f3e6a1678f9d13e1

# Review report

## Scope and verdict

Reviewed the current working-tree changes for daily approval reminders, XML demo load-order fixes needed for a clean addon install, and the matching developer documentation. After the first full regression run, the review also covered fixes for delegate assignment reconciliation, empty approval models/templates, assignment access checks, and the legacy Waiting Approval menu restriction. The review covered production code, tests, access controls, XML views/data, the spec, ADR, plan, glossary, and runtime notes. No unresolved code or security findings remain in this review iteration.

`APPROVED` applies to the static and security review of the current implementation snapshot. Direct Odoo regression tests pass provisionally. The Owner waived the Testcontainers integration/browser checks and whole-addon coverage for this task snapshot; the actual Testcontainers result remains blocked/not run and coverage remains unmeasured. These outcomes are recorded in `amr_approval/docs/daily-approval-reminders/verification/test-report.md` and `amr_approval/docs/daily-approval-reminders/verification/waiver.md`.

## Changed-file map

| Files | Review rules |
|---|---|
| `amr_approval/__manifest__.py` | Manifest, module structure, stable-version changes |
| `amr_approval_demo/data/approval_demo_template_data.xml`, `amr_approval/data/ir_cron.xml` | Views/actions/data records, stable-version changes |
| `amr_approval/models/__init__.py` | Imports, module structure, stable-version changes |
| `amr_approval/models/approval_task.py`, `amr_approval/models/approval_task_user.py`, `amr_approval/models/reminder_task.py`, `amr_approval/models/res_config_settings.py` | Imports, naming/layout, static translations, recordsets/domains/context, methods, transactions/exceptions, fields, ORM performance, security, stable-version changes |
| `amr_approval/security/ir.model.access.csv` | Access rights and stable-version changes |
| `amr_approval/tests/__init__.py`, `amr_approval_demo/tests/test_approval_demo.py`, `amr_approval/tests/test_reminder_task.py` | Imports, tests, stable-version changes |
| `amr_approval/views/menuitem.xml`, `amr_approval/views/reminder_task_views.xml`, `amr_approval/views/res_config_settings_views.xml` | Views/actions/data records and stable-version changes |
| `amr_approval/docs/developer-guid/reminder-task.md`, `docs/specs/daily-approval-reminders.md`, `docs/adr/0004-daily-approval-reminder-batches.md`, `GLOSSARY.md` | Documentation source consistency and links |
| `amr_approval/docs/daily-approval-reminders/as-is-architecture.md`, `business-rules.md`, `implementation-notes.md`, `docs/specs/daily-approval-reminders-intent.md`, `docs/specs/daily-approval-reminders.md`, `docs/specs/daily-approval-reminders-plan.md` | SDLC artifacts and owner-approved behavior traceability |

No files under `static/` changed, so web-specific rules do not apply. No related enterprise half was identified in this standalone addon checkout.

## Review checks

- Cron eligibility, per-recipient grouping, source snapshots, stored action, success schedule advancement, failure rollback, duplicate suppression, and manual retry match the approved spec and ADR.
- The selected action is model-checked in Settings and checked again before execution. Its state is unrestricted as requested.
- Only system administrators can configure the executable action, read/write reminder batches, see the reminder menu, and retry. `cron_reminder` is marked private for RPC and also checks the system group.
- `sudo()` is limited to system-owned config lookup, the fixed due-assignment search, batch/line creation, and source updates for that batch. No caller-controlled model or domain is elevated.
- The searched due datetime is indexed; the low-cardinality batch state is not indexed.
- The action and source schedule updates run in one savepoint. A raised action error rolls back database changes before the batch is marked failed.
- The reminder model is now imported by the addon. The cron targets that model. Fresh-install blockers in demo XML references and load order were corrected and exercised by an isolated Odoo 16 install.
- The developer guide's fields and behavior now match the model and settings implementation.
- Recipient synchronization now compares active assignment identity keys with the current recipient/delegation set, so company, document, expiry, and revocation changes archive assignments that are no longer valid.
- Tasks without an `approval_model` return an empty approval-line recordset; template search uses `search_template_by_model`; an empty template line falls back to explicit task recipients.
- Assignment actions again enforce assignment ACL/rules and current task approval rights before opening the document.
- The legacy waiting menu's old group restriction is cleared on module update, preserving the approved behavior for users without the per-user menu feature.
- Focused and complete Odoo suite results after these fixes are recorded as provisional in `amr_approval/docs/daily-approval-reminders/verification/test-report.md`. Coverage remains unmeasured under WAIVER-02, and Testcontainers/browser checks are waived under WAIVER-01 in `amr_approval/docs/daily-approval-reminders/verification/waiver.md`.
- `git diff --check` reported no whitespace errors.

## Findings

None blocking or non-blocking.

## Guidelines read

`odoo-guidelines`: Module structure and file naming; Manifest; Imports; Naming and model layout; Translate only static literals; Recordsets, domains and context; Computes, onchange and constraints; Methods and extension points; Transactions and exceptions; Fields; Views, actions and data records; Anchor view inheritance on names; Access rights; Batch ORM calls; Performance conventions; Tests; Plain ASCII punctuation; Changes in a stable version.

`odoo-security`: Access control; Field-level access; Default to private methods; Don't over-sudo; ORM/parameterized SQL; domain injection; eval; related fields; public methods; mutable defaults; complex return values.
