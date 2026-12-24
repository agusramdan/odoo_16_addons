# Specification: Super User Approval

## Purpose

Administrators can designate multiple accounts that may approve or reject any type of approval using the Super User Approval privilege, including documents they submitted themselves and cross-company approvals.

## Requirements

- Store the account ID list as JSON in the `amr_approval.super_user_approval` configuration parameter. User selection through Settings remains to be implemented.
- `approval.template.line.check_action_right` does not check whether a task is active and does not restrict the document model. Standard approver or delegation checks still take precedence.
- Existing business validation, status rules, and workflow transitions remain in force. Decisions follow the normal workflow and process only the current stage.
- Designating an account as a super user does not grant general edit rights, additional document access, or access to the Manager Approval menu. Those rights continue to follow the existing configuration.
- The audit records the actual acting account and sets `is_super_user_approval` only when the special privilege is used. No assignments or notifications are created automatically for all tasks.
- Removing an account from the parameter revokes the privilege at the next check without changing the audit history.

## Status and verification

Configuration checks in `check_action_right`, the marker field on `approval.audit.log`, and the end-to-end approve/reject paths on `approval.demo` have been tested. The tests cover instance actions and task-line actions, final status, the audit actor, and the super-user marker. User selection through Settings and verification against other business models are still required. Existing tests also cover regular users, invalid parameters, privilege revocation, and archived tasks. Add tests for delegation, staged workflows, and model-specific validation for every model that adopts this feature.
