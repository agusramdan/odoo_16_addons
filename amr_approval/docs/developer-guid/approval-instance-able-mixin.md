# Model `approval.instance.able.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_instance_able.py`](../../models/approval_instance_able.py#L10).

## Class `ApprovalInstanceAbleMixin`

- **Type:** `_name` declaration
- **Inheritance:** `approval.transaction.task.able.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `approval_document_id` | `Many2one` — relation `approval.document`, compute `_compute_approval_document_id` |
| `approval_template_id` | `Many2one` — relation `approval.template`, compute `_compute_approval_template_id` |
| `approval_template_line_id` | `Many2one` — relation `approval.template.line`, compute `_compute_approval_template_id` |
| `approval_instance_id` | `Many2one` — relation `approval.instance`, compute `_compute_approval_instance_id` |
| `access_approval` | `Boolean` — compute `_compute_access_approval` |
| `access_requester` | `Boolean` — compute `_compute_access_requester` |
| `approval_task_line` | `One2many` — relation `approval.task.line`, related `approval_instance_id.approval_task_line` |
| `is_need_approval` | `Boolean` — compute `_compute_need_approval` |
| `is_waiting_approval` | `Boolean` — compute `_compute_waiting_approval` |
| `is_request_approval` | `Boolean` — compute `_compute_request_approval` |
| `access_request_approval_action` | `Boolean` — compute `compute_access_request_approval_action` |
| `access_approve_action` | `Boolean` — compute `_compute_access_approval` |
| `access_reject_action` | `Boolean` — compute `_compute_access_approval` |
| `access_cancel_action` | `Boolean` — compute `_compute_access_requester` |
| `access_reset_to_draft_action` | `Boolean` — compute `_compute_access_requester` |
| `access_sign_all_pdf_action` | `Boolean` |
| `access_show_sign_pdf_action` | `Boolean` — compute `compute_access_request_approval_action` |
| `flag_reject` | `Boolean` — related `approval_instance_id.flag_reject` |
| `user_reject` | `Many2one` — related `approval_instance_id.user_reject` |
| `note_reject` | `Text` — related `approval_instance_id.note_reject` |
| `banner_reject` | `Text` — related `approval_instance_id.banner_reject` |
| `banner_waiting_approval` | `Text` — related `approval_instance_id.banner_waiting_approval` |
| `flag_reset_to_draft` | `Boolean` — related `approval_instance_id.flag_reset_to_draft` |
| `note_reset_to_draft` | `Text` — related `approval_instance_id.note_reset_to_draft` |
| `approval_line_for_document` | `Many2many` — relation `approval.audit.log`, compute `_compute_approval_line_for_document` |
| `notification_to_user_id` | `Many2one` — relation `res.users`, compute `_compute_notification_to_user_id` |
| `notification_to_partner_id` | `Many2one` — relation `res.partner`, compute `_compute_notification_to_user_id` |
| `approval_task_id` | `Many2many` — relation `approval.task`, compute `_compute_approval_task` |
| `alert_waiting_approval` | `Char` — compute `_compute_alert_waiting_approval` |

### Method

- `_compute_alert_waiting_approval(self)`
- `_compute_notification_to_user_id(self)`
- `_compute_approval_line_for_document(self)`
- `unregister_approval_task(self, skip_create_approval_log=True, **kwargs)`
- `register_approval_task(self, **kwargs)`
- `get_internal_number(self)`
- `get_internal_document(self)`
- `get_internal_description(self)`
- `get_internal_requestor(self)`
- `get_internal_approver(self)`
- `get_internal_reject_reason(self)`
- `get_internal_reset_to_draft_reason(self)`
- `_find_action_id(self, action_xmlid=None)`
- `_find_menu_id(self, menu_xmlid=None, action_id=None)`
- `get_internal_url(self, menu_xmlid=None, cids=None, skip_if_no_company=True, action_xmlid=None)`
- `get_requester_id(self, **kwargs)`
- `unregister_from_approval_task(self, skip_create_approval_log=True, **kwargs)`
- `register_to_approval_task(self, **kwargs)`
- `get_approval_transaction_task(self)`
- `send_notification_approval(self, **kwargs)`
- `create_approval_log(self, **kwargs)`
- `unlink(self)`
- `get_approval_template(self)`
- `write(self, vals)`
- `get_approval_users_signature(self)`
- `get_all_to_approve_ids(self)`
- `_compute_need_approval(self)`
- `_compute_waiting_approval(self)`
- `_compute_request_approval(self)`
- `compute_access_request_approval_action(self)`
- `_compute_access_approval(self)`
- `_compute_access_requester(self)`
- `search_filter_access_approval(self, operator, value)`
- `action_ensure_approval_instance(self)`
- `approval_action(self)`
- `ensure_approval_instance(self)`
- `action_request_approval(self)`
- `action_approve(self)`
- `action_reject(self)`
- `reject_from_popup_reject(self, **kwargs)`
- `action_clear_approval(self)`
- `_compute_approval_document_id(self)`
- `_compute_approval_template_id(self)`
- `_compute_approval_instance_id(self)`
- `get_next_approval_task_line(self)`
- `get_last_approval_task_line(self)`
- `get_users_approval_notification(self, **kwargs)`
- `send_approval_notification(self, **kwargs)`
- `is_model_need_approval(self)`
- `is_status_waiting_approval(self)`
- `get_all_approval_task_line(self)`
- `get_notification_approval(self)`
- `_compute_approval_task(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
