# Delegation: B Opens an Assignment and Approves the Approval

- Case ID: `amr_approval:delegation-b-approve`
- Addon: `amr_approval`
- Odoo version: `16`
- References: `tests/test_user_delegation.py::test_delegate_can_open_waiting_assignment`; `tests/test_user_delegation.py::test_delegated_approve_links_actor_assignment_to_audit`
- Approval: Approved
- Fixture: `fixtures/seed_delegation_approval.mjs`

## Goal

Verify that user B can find an assignment created from A's delegation to B, open the approval form from that assignment, and approve the request as B.

## Actors

| role in test | username | groups |
| --- | --- | --- |
| Delegated approver B | `acceptance_delegate_b` | `base.group_user`, `amr_approval.group_approval_task_user` |

## Preconditions

- Use an Odoo 16 database created for one acceptance session with `amr_approval` installed.
- Users A and B are internal users. B belongs to **Approval Task per User**.
- An active delegation from A to B applies to the company being used.
- One approval is pending, with an active assignment for A and a delegate assignment for B.
- Test data uses a unique session marker. The runner prepares users, delegation, approval, and assignments before the browser session starts.

## Exploration boundaries

- Start as B at **Approval → Waiting Approval**.
- Explore the UI as needed, but use only the assignment marked for this session and do not change other data.
- Do not change configuration, delegation, groups, or production records. Do not reject or reset this approval.

## Acceptance criteria

1. B sees exactly one active assignment with the session marker; the assignment identifies the test document awaiting approval.
2. B can open the approval form from that assignment.
3. The **Approve** button is available to B. After B approves, the approval status is **Approved**.
4. After reloading the list, the test assignment no longer appears in B's **Waiting Approval** list.
5. The **Audit Log** tab identifies B as the decision actor with the **Approve** action.

## Evidence and reporting

Record each criterion's status, the account/role used, the session marker, final status, and relevant UI evidence. Capture a screenshot or trace only when needed to assess a result or diagnose a failure. Do not store passwords or tokens in the report.
