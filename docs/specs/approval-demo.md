# Specification: Approval Demo

## Problem

The team needs a sample document to test the approval process end to end without depending on the configuration and dependencies of a business document such as Payment Request.

## Solution

The base `approval.demo` model, form, list, menu, access rules, and `group_approval_demo` setting remain in `amr_approval`. The optional `amr_approval_demo` addon, which depends on `amr_approval`, adds the `approval.instance.able.mixin` integration and the `approval.template` and `approval.document` configuration. Once the demo addon is installed and the feature is enabled in Settings, users can test demo documents through the real approval workflow without creating configuration manually.

## Agreed behavior

1. An administrator can enable and disable the feature through Settings.
2. Members of the demo group can create and view all demo documents. Regular users outside the group cannot access the documents or their menu.
3. The form lets the requester enter document information and select one approver from the demo group. The requester may select themselves.
4. A document starts in Draft and can be submitted for approval. Submission uses the existing approval mechanism and creates a task that the approver can find through the applicable Waiting Approval menu.
5. Only the designated approver, while still authorized, can approve or reject the document. The result is reflected on the document and its pending task.
6. The statuses displayed in this workflow are Draft, Waiting Approval, Approved, and Rejected. A rejected document can be reset to Draft for another test.
7. After `amr_approval_demo` is installed, the feature is ready to use as soon as it is enabled; administrators do not need to create a template or approval configuration manually.
8. Disabling the feature does not delete documents or history. The data is available again when the feature is re-enabled.
9. Uninstalling `amr_approval_demo` removes the template and demo-document configuration, including generated form views, but does not delete `approval.demo` records or stored history.

## Implementation decisions

- Use the existing `approval.demo` model as the starting point and keep the base business model in `amr_approval`.
- Add `approval.instance.able.mixin` to the demo model from `amr_approval_demo`, together with the required template and task-line configuration. Do not replace the workflow with a standalone status-change simulation.
- Add the demo-document form, list, and menu, along with the `group_approval_demo` group and setting.
- Enforce access at the model and action levels, not only through menu visibility. Read access to all demo documents does not grant approval rights to users who are not approvers.
- Restrict the approver selection to members of the demo group. Requester and approver are distinct concepts, even when they refer to the same user.
- Preserve compatibility with the existing `cancel` and `error` statuses; no new workflows are required for them.
- Do not show the existing print button or report composer until their report dependencies are available; both methods currently reference addons that are not available in the workspace.
- Delegation integration and Payment Request testing remain separate and are outside this change.

## Testing and acceptance

- Test through Odoo forms/actions and the approval operations used by users, with a real workflow and test database.
- Test group activation and deactivation, menu and record access, approver selection, and access denial for users outside the group.
- Test creation, submission, task visibility in Waiting Approval, approval, rejection, and resetting a rejected document to Draft.
- Verify that users other than the approver cannot approve or reject even when they can view the demo document, and that the requester can be their own approver.
- Verify that data and history remain available after the feature is disabled and re-enabled. Test the workflow without manual configuration or report dependencies.
- Test installing the demo addon on a new database and upgrading a database with existing configuration under the old XML IDs; ensure each database has exactly one template and one document.
- Ensure tests assert behavior and access rights; do not mock the internal approval mechanism.

## Out of scope

- Delegation module integration or testing, and Payment Request integration or testing.
- Report, PDF, or report-composer development.
- New workflows for the `cancel` and `error` statuses, and multiple approvers on one document.

## Approver membership changes

If the designated approver leaves `group_approval_demo` while the document is still Waiting Approval, that user can no longer access the demo document. The document remains pending until the requester or an administrator assigns a replacement who belongs to the demo group. The pending task must move to the new approver without deleting existing history. Test this scenario, including denial of actions by the former approver and task availability for the replacement.

An approver may be replaced while the document is Waiting Approval only if the previous approver is no longer a member of the demo group. If the previous approver is still a member, neither the requester nor an administrator can replace them in this status.

When an approver is replaced, close the task assigned to the previous approver and create a task for the new approver within one transaction. The history must show the previous approver, the replacement, and the assignment change; replacement must not delete existing approval history. Test that a failed replacement does not leave the document with inconsistent assignments.

When a document is submitted, the approver's `approval.task.user` record must be available immediately within the submission transaction. An administrator can inspect the assignment before the approver opens the Waiting Approval menu. Tests must verify this availability and ensure that opening the menu later does not create a duplicate.
