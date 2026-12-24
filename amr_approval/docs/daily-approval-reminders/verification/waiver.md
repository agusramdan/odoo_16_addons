# Approved verification waivers

These waivers apply only to the daily approval reminder task and the source/test snapshot identified below. They waive verification requirements, not implementation behavior or the actual results of checks.

- Addon: `amr_approval`
- Task: daily approval reminder batches
- Source/test snapshot SHA-256: `102d84b4e514a04af507f6f603e0dcae9e0a352c91d634a8f3e6a1678f9d13e1`
- Owner identity: user/Owner (account identity not available in this workspace)

## WAIVER-01: Testcontainers integration and browser/UI verification

- **Requirement and scope:** Run the task's applicable integration and browser/UI verification using the repository's Testcontainers workflow.
- **Reason and evidence:** The prescribed runner rejects Odoo 16 because it only supports Odoo 13 and PostgreSQL 10. No Testcontainers integration run started, and browser tests were not run. The direct Odoo 16 Docker suite is supplemental and provisional; it is not a substitute for this requirement.
- **Risk:** Container-specific integration behavior and browser/UI behavior are not independently verified for this task.
- **Mitigation:** The complete `amr_approval` suite, including the reminder tests, passed on a clean database and module update in the manually controlled Odoo 16/PostgreSQL 15 Docker environment. Those results remain provisional and do not prove the waived checks.
- **Follow-up:** Run integration and browser/UI verification in an Odoo 16-compatible isolated runner before release when that runner is available.
- **Due:** Before release.
- **Decision:** Approved by the Owner in this conversation on 2026-12-17 UTC. Translated approval: “For now, treat tests that use Testcontainers as waived.” This is task-scoped and does not waive other tests or future changes.

## WAIVER-02: Whole-addon statement coverage threshold

- **Requirement and scope:** Measure at least 80% statement coverage for all production Python files in `amr_approval`, using the `odoo-unit-test` coverage runner.
- **Reason and evidence:** The prescribed command, `sh .agents/skills/odoo-unit-test/scripts/run_tests_in_docker.sh --coverage --coverage-min 80 --addon amr_approval`, exited 2 because it could not map `/workspace` to a Docker host path. This checkout has no `.devcontainer/Dockerfile.unittest` or `amr_approval/tests/unit/`; the documented runtime requires Python 3.7.3 while the addon targets Odoo 16, and the direct Odoo 16 test image has no `coverage` module. No coverage percentage or complete coverage denominator was produced.
- **Risk:** The required 80% whole-addon threshold is unverified; the passing functional suite does not establish coverage.
- **Mitigation:** All 12 reminder tests and the full addon suite passed provisionally in the manually controlled Odoo 16/PostgreSQL 15 environment. The code was also reviewed, but neither activity substitutes for coverage measurement.
- **Follow-up:** Measure whole-addon coverage with an Odoo 16-compatible runner and address any shortfall before release.
- **Due:** Before release.
- **Decision:** Approved by the Owner in this conversation on 2026-12-17 UTC. Translated approval: “Approve a coverage waiver specifically for this task.” This is task-scoped to the source/test snapshot above and does not waive coverage for later changes or other tasks.
