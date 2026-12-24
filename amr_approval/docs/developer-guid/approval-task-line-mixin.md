# Model `approval.task.line.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_task_line.py`](../../models/approval_task_line.py#L23).

## Class `ApprovalTaskLineMixin`

Odoo description: **Approval Task Line Integration Mixin**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `transaction_id` | `Integer` |
| `transaction_model_name` | `Char` |
| `approval_instance_id` | `Many2one` — relation `approval.instance` |
| `approval_task_id` | `Many2one` — relation `approval.task` |
| `reject_to_method` | `Selection` |
| `requester_id` | `Many2one` — relation `res.users` |
| `user_execution_id` | `Many2one` — relation `res.users` |
| `started_task_time` | `Datetime` |
| `date_execution` | `Datetime` |
| `reject_reason` | `Text` |
| `sign_title` | `Char` |
| `approval_user_ids` | `Many2many` — relation `res.users`, compute `_compute_approval_user_ids` |
| `user_delegation_id` | `Many2one` — relation `user.delegation`, compute `_compute_user_delegation` |

### Method

- `_compute_approval_user_ids(self)`
- `_compute_user_delegation(self)`
- `get_user_delegation(self)`
- `get_reject_to_task_line(self)`
- `get_approval_start_task(self, start_task=None)`
- `get_approval_instance(self)`
- `get_all_approval_task_line(self, transaction_id=None, transaction_model_name=None)`
- `get_previous_approval_task_line(self, transaction_id=None, transaction_model_name=None)`
- `get_last_approval_task_line(self, transaction_id=None, transaction_model_name=None)`
- `get_next_approval_task_line(self, transaction_id=None, transaction_model_name=None)`
- `register_approval_task(self, **kwargs)`
- `register_to_approval_task(self, **kwargs)`
- `_create_approval_audit_log(self, **kwargs)`
- `create_approval_audit_log_approved(self, **kwargs)`
- `create_approval_audit_log_rejected(self, **kwargs)`
- `send_approval_notification(self, **kwargs)`
- `send_reminder_notification(self, **kwargs)`
- `send_rejected_notification(self, **kwargs)`
- `send_approved_notification(self, **kwargs)`
- `send_notification(self, **kwargs)`
- `get_users_for_notification(self, **kwargs)`
- `set_approved_status(self, **kwargs)`
- `set_rejected_status(self, **kwargs)`
- `_set_waiting_status(self, **kwargs)`
- `action_approve(self, **kwargs)`
- `action_reject(self, **kwargs)`
- `do_approve(self, **kwargs)`
- `before_approve(self, **kwargs)`
- `after_approve(self, **kwargs)`
- `reject_method_legacy(self, reason=None, **kwargs)`
- `do_reject(self, reason=None, **kwargs)`
- `before_reject(self, **kwargs)`
- `after_reject(self, **kwargs)`
- `reject_from_popup_reject(self, **kwargs)`
- `create_approval_task_line(self, approval_task_line, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
