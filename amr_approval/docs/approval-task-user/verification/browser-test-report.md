# Browser Test Report — Approval Task per User

## Reverification run — 15 December 2026, 10:33 UTC

- **Account/role:** Administrator (Odoo session label)
- **Feature setting:** unchanged; still in the same active state as the previous run.
- **Scenario run:** reopened the Waiting Approval route (`menu_id=1132`, `action=1444`, `model=approval.task.user`) and refreshed the browser.
- **Actual result:** the list appeared again with pager **1–80 / 4,108**; visible records included Payment Request. No details were opened and no records were changed.
- **Status:** PASS for route availability and reload as administrator; **BLOCKED** for per-user verification because the browser provides only an Administrator session and no regular test account is available.
- **Required regular accounts:** approver A (feature group), approver B (feature group), and user C (no group), plus one test task that can be reassigned.

It was not possible to check whether the legacy and per-user menus differ by group, whether A's tasks are hidden from B, or whether a user outside the group is denied. No credentials were available in the browser session; no accounts, groups, configuration, or tasks were changed.

## Latest run — 15 December 2026, 09:50 UTC

- **URL/database:** `https://erp-amr_approval-test13.amr_approvalrima.com` / Testing Environment (`erp-amr_approval-12869`)
- **Account/role:** Administrator
- **Feature status at start:** **Approval Task per User enabled** (verified under Settings > Approval Addons; no configuration changes were made in this run).

| Scenario | Status | Actual result and evidence |
|---|---|---|
| Feature status and settings reload | PASS | Checkbox remained enabled after reopening settings. The feature was left enabled, matching the initial state for this run. |
| Waiting Approval menu | PASS (limited) | Menu opened on `model=approval.task.user`, `menu_id=1132`, `action=1444`. This verifies the administrator menu route. |
| Repeated Waiting Approval load | PASS (stable count) | After reload and refresh, the pager consistently showed **1–80 / 4,108**. The list showed Payment Request tasks for various requesters; no details were opened, as required by the prompt. A stable count does not prove per-approver filtering. |
| Administrator Approval Assignments menu | PASS | Menu opened (`action=1446`, `model=approval.task.user`). |
| Repeated Approval Assignments load | PASS (stable count, partial) | After refresh, the pager showed **1–80 / 10,000+**. A screenshot from the latest run is attached to the conversation. Several top rows showed the same task shared by multiple users (including several accounts labeled Admin); all were `Primary` and active. Without test accounts/data, it was not possible to determine whether this distribution matches the intended approver groups. No data was changed. |
| Legacy/per-user menu by group | BLOCKED | The only available session was Administrator. The views for an approver with and without the group could not be compared. |
| Task isolation, recipient changes, document access, completion | BLOCKED | Requires approver accounts and approved test data. No Payment Request was opened or changed. |
| Repeat scenarios with a second test dataset | BLOCKED | No dedicated test data was available for a second assignment and approver; no records were created or changed. |

**Important note:** In an earlier run the setting was recorded as disabled and was later restored to its initial state. In the latest run the checkbox appeared enabled. This may have changed after the earlier test; the state observed in this session was treated as the initial state and was not changed.

**Limits of these results:** The administrator sees a broad administrative list. Counts of 4,108 and 10,000+ reflect only the records visible in this administrator session and count stability on refresh, not per-user filtering. Isolation and end-to-end behavior have not been tested.

### Regular user accounts required

This run did not use a non-administrator account. To complete per-user testing, prepare the following regular test accounts (do not share passwords in the report):

| Test account | Expected group membership | Check |
|---|---|---|
| Approver A | Belongs to the feature group | Per-user Waiting Approval menu is available; only A's active tasks are visible. |
| Approver B | Belongs to the feature group | A's tasks are hidden from B; B's own tasks are visible if any exist. |
| Regular user C | Does not belong to the feature group | Per-user Waiting Approval menu is unavailable, and direct access is denied or returns no data. |

Use one approved test task to test reassignment from A to B: A loses the task after refresh, B receives it, and there is no duplicate. Then verify that A and B cannot open each other's tasks. Restore test group membership or recipients afterward. All these steps remain **BLOCKED** until regular accounts and a test task are available.

- **Date:** 15 December 2026
- **URL:** https://erp-amr_approval-test13.amr_approvalrima.com
- **Displayed database:** Testing Environment (`erp-amr_approval-12869`)
- **Account:** Administrator
- **Scope:** Check administrator UI after upgrade, temporarily enable the feature, inspect menus/lists, then restore the original configuration.

## Summary

The **Approval Task per User** option was available after the upgrade. Enabling it under **Settings > Approval Addons** saved successfully, and the checkbox appeared enabled on verification. With the feature enabled, the administrator's **Waiting Approval** menu opened on `approval.task.user`, but the list contained no records. The **Approval Assignments** menu also opened but was empty. After the inspection, the feature was restored to its initial disabled state and the change was saved.

The activation and menu-display checks passed. Assignment data, recipient isolation, and the approve/reject flow cannot be marked as passed because no test records were available and no approver account other than Administrator was used.

## Scenario results

| Scenario | Status | Result |
|---|---|---|
| Feature setting available | PASS | **Settings > Approval Addons** displayed “Approval Task per User”. |
| Administrator activation | PASS | The checkbox was enabled and saved. It appeared enabled on a subsequent check. |
| Waiting Approval menu with feature enabled | PASS (limited) | The menu opened on `approval.task.user` (`menu_id=1132`, `action=1444`). This proves visible menu routing, not data completeness or approver access rights. |
| Waiting Approval list with feature enabled | FAIL / no data | After reload, the table remained empty; no approval records were available for detail or action checks. |
| Administrative Approval Assignments menu | PASS | The administrator menu opened while the feature was enabled. |
| Approval Assignments list contents | FAIL / no data | The table displayed no assignment records; only an empty placeholder row was visible. |
| Cross-user assignment isolation | BLOCKED | Requires test assignments and login as another approver. |
| Document opening, approve/reject, and history dates | BLOCKED | No test approval record was available; no document was changed or completed. |
| Restore initial configuration | PASS | The checkbox was disabled again, saved, and rechecked with no “Unsaved changes” indicator. |

## Screenshots

- Initial feature setting disabled: [admin-settings.png](screenshots/admin-settings.png)
- Approval Assignments before activation (empty): [admin-assignments.png](screenshots/admin-assignments.png)
- Waiting Approval while feature enabled (empty): [admin-waiting-after-activation.png](screenshots/admin-waiting-after-activation.png)
- Approval Assignments while feature enabled (empty): [admin-assignments-after-activation.png](screenshots/admin-assignments-after-activation.png)

## Notes

The feature was enabled temporarily to inspect administrator UI behavior, then restored to disabled. No assignment, business document, or approval was created, modified, approved, or rejected. Since no records were available and the session used only an Administrator account, these results do not prove per-approver task distribution or the end-to-end approval workflow.
