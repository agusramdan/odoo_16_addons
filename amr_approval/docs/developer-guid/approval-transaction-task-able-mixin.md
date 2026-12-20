# Model `approval.transaction.task.able.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_transaction_task.py`](../../models/approval_transaction_task.py#L12).

## Class `ApprovalTransactionTask`

Odoo description: **Approval integration for instances that need approval**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `access_approval` | `Boolean` — compute `compute_access_approval` |
| `approval_line_for_document` | `Many2many` — relation `approval.audit.log`, compute `_compute_approval_line_for_document` |
| `notification_to_user_id` | `Many2one` — relation `res.users`, compute `_compute_notification_to_user_id` |
| `approval_task_id` | `Many2many` — relation `approval.task`, compute `_compute_approval_task` |

### Method

- `compute_access_approval(self)`
- `_compute_approval_line_for_document(self)`
- `_compute_notification_to_user_id(self)`
- `done_approval_transaction_task(self, **kwargs)`
- `unregister_approval_task(self,skip_create_approval_log=True, **kwargs)`
- `setup_approval_transaction_task(self, **kwargs)`
- `register_approval_task(self, **kwargs)`
- `get_internal_number(self)`
- `get_internal_document(self)`
- `get_internal_description(self)`
- `_find_action_id(self, action_xmlid=None)`
- `_find_menu_id(self, menu_xmlid=None, action_id=None)`
- `get_internal_url(self, menu_xmlid=None, cids=None, skip_if_no_company=True, action_xmlid=None)`
- `register_to_approval_task(self, **kwargs)`
- `_compute_approval_task(self)`
- `get_approval_transaction_task(self)`
- `send_notification_approval(self, **kwargs)`
- `create_approval_log(self, **kwargs)`
- `unlink(self)`
- `action_reject(self)`
- `write(self, vals)`
- `reject_from_popup_reject(self, **kwargs)`
- `get_next_approval_task_line(self)`
- `is_status_waiting_approval(self)`
- `get_all_approval_task_line(self)`
- `get_approval_users_signature(self)`
- `get_all_to_approve_ids(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
