# Model `approval.instance.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_instance.py`](../../models/approval_instance.py#L14).

## Class `ApprovalInstanceMixin`

- **Type:** `_name` declaration
- **Inheritance:** `approval.transaction.able.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `name` | `Char` |
| `document` | `Char` |
| `description` | `Char` |
| `pdf_sign_server` | `Selection` |
| `pdf_sign` | `Selection` |
| `pdf_deep_link` | `Char` |
| `pdf_file` | `Binary` |
| `pdf_filename` | `Char` |
| `pdf_hash` | `Char` |
| `pdf_lock_file` | `Binary` |
| `pdf_lock_filename` | `Char` |
| `pdf_lock_hash` | `Char` |
| `pre_signed_pdf` | `Binary` |
| `pre_signed_qr` | `Char` |
| `signed_pdf` | `Binary` |
| `signed_pdf_filename` | `Char` |
| `approval_document_id` | `Many2one` — relation `approval.document` |
| `approval_template_id` | `Many2one` — relation `approval.template` |
| `approval_template_line_id` | `Many2one` — relation `approval.template.line` |
| `approval_task_id` | `Many2one` — relation `approval.task` |
| `flag_reject` | `Boolean` |
| `user_reject` | `Many2one` — relation `res.users` |
| `note_reject` | `Text` |
| `banner_reject` | `Text` — compute `_compute_banner_reject` |
| `banner_waiting_approval` | `Text` — compute `_compute_banner_waiting_approval` |
| `flag_reset_to_draft` | `Boolean` |
| `note_reset_to_draft` | `Text` |
| `model_id` | `Many2one` — relation `ir.model` |
| `model` | `Char` — related `model_id.model` |
| `requester_id` | `Many2one` — relation `res.users` |
| `company_id` | `Many2one` — relation `res.company` |
| `url` | `Char` |
| `transaction_model_name` | `Char` — related `model_id.model` |
| `transaction_status` | `Char` |
| `access_approval` | `Boolean` — related `approval_task_id.user_have_access_to_approval`, compute `_compute_access_approval` |
| `access_requester` | `Boolean` — compute `_compute_access_requester` |
| `notification_to_user_id` | `Many2one` — relation `res.users`, compute `_compute_notification_to_user_id` |
| `notification_to_partner_id` | `Many2one` — relation `res.partner`, compute `_compute_notification_to_user_id` |

### Method

- `_compute_banner_reject(self)`
- `get_banner_reject(self)`
- `_compute_banner_waiting_approval(self)`
- `get_banner_waiting_approval(self)`
- `get_internal_number(self)`
- `get_internal_document(self)`
- `get_internal_description(self)`
- `get_internal_requestor(self)`
- `get_internal_reject_reason(self)`
- `get_internal_reset_to_draft_reason(self)`
- `get_internal_approver(self)`
- `get_internal_url(self)`
- `_compute_notification_to_user_id(self)`
- `ensure_disable_auto_register(self, transaction_object)`
- `_compute_access_approval(self)`
- `check_current_task_access(self, raise_exception=True)`
- `_compute_access_requester(self)`
- `name_get(self)`
- `get_state_waiting_approvals(self)`
- `get_state_field(self)`
- `get_state_rejected(self)`
- `get_state_approved(self)`
- `get_transaction_status(self, transaction=None)`
- `get_user_requestor(self, transaction=None)`
- `is_model_need_approval(self, transaction=None)`
- `is_status_request_approval(self, transaction=None)`
- `is_status_waiting_approval(self, transaction=None)`
- `ensure_approval_template(self)`
- `create_or_get()`
- `get_instance_for_transaction(self, transaction_model_name, transaction_id)`
- `create(self, vals_list)`
- `get_all_approval_task_line(self)`
- `get_next_approval_task_line(self)`
- `get_last_approval_task_line(self)`
- `check_approval_task_status(self)`
- `register_approval_task_line(self, **kwargs)`
- `unregister_approval_task_line(self, **kwargs)`
- `get_notification_approval(self)`
- `get_users_approval_notification(self, **kwargs)`
- `approval_action(self)`
- `request_approval(self)`
- `do_approval_start(self, **kwargs)`
- `configure_approval_task_line(self, **kwargs)`
- `get_transaction_currency(self, transaction_object)`
- `get_transaction_requester(self, transaction_object, transaction_requester_id)`
- `_prepare_approval_task_line(self, **config)`
- `action_request_approval(self)`
- `action_register_approval_task_line(self)`
- `redirect_window_action(self, window_action, context)`
- `get_context_action(self, check_approval)`
- `_prepare_action(self, approval_action=None, **kw)`
- `action_approve(self)`
- `action_reject(self)`
- `action_cancel(self)`
- `action_reset_to_draft(self)`
- `do_reset_to_draft(self, **kw)`
- `action_clear_approval(self)`
- `approve(self, **kwargs)`
- `do_approve(self, **kw)`
- `before_approve(self, **kwargs)`
- `after_approve(self, **kwargs)`
- `after_auto_approved(self, **kwargs)`
- `get_approved_message(self, **kwargs)`
- `reject(self, reason=None, **kwargs)`
- `do_reject(self, **kw)`
- `cancel(self, **kw)`
- `do_cancel(self, **kw)`
- `reject_from_popup_reject(self, **kwargs)`
- `before_reject(self, **kwargs)`
- `after_reject(self, **kwargs)`
- `get_rejected_message(self, **kwargs)`
- `done_approval(self, **kwargs)`
- `clear_approval(self)`
- `_mail_message_approve(self, message)`
- `action_show_sign_pdf(self)`
- `submit_pdf_document(self, **kwargs)`
- `sign_pdf_document(self, **kwargs)`
- `cancel_pdf_document(self, **kwargs)`
- `set_approval_attachment(self, attachments=None)`
- `report_pdf_with_attachment(self, xml_id, attachments=None)`
- `send_notification_approval(self, **kwargs)`
- `send_notification_reminder(self, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
