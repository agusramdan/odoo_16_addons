# Waiting Approval

Use this menu to find approval tasks assigned to the current user.

## Open and review a task

1. Open **Approval → Approval → Waiting Approval**.
2. Select a task and choose **Show Detail**.
3. Review the business document and use the approval action available on its form.

The addon declares a standard action on `approval.task`, filtered to tasks where the current user has approval access. When **Approval Task per User** is enabled for the user, the menu uses the `approval.task.user` action instead and hides the standard menu for members of that feature group. The per-user action filters assignments to the current user.

The per-user list displays document type, name, description, requester, assignment date, and aging. Its record rule limits feature-group users to their own assignment records. Document access is checked separately when a task is opened. A missing assignment does not get created by opening this menu.

## If a task is missing

Ask an administrator to check the active assignment, the selected Waiting Approval action, the user's feature-group membership, and access to the underlying document. Approval buttons and status transitions vary by business model and template.
