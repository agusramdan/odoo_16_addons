# Model `approval.template.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_template.py`](../../models/approval_template.py#L108).

## Class `ApprovalTemplateMixin`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `document` | `Char` |
| `description` | `Char` |
| `model_id` | `Many2one` — relation `ir.model` |
| `model` | `Char` — related `model_id.model` |
| `generate_field_approval_task_line` | `Boolean` |
| `generate_field_approval_task_line_id` | `Many2one` — relation `ir.model.fields` |
| `generate_view_id` | `Many2one` — relation `ir.ui.view` |
| `view_id` | `Many2one` — relation `ir.ui.view` |
| `action_id` | `Many2one` — relation `ir.actions.act_window` |
| `menu_id` | `Many2one` — relation `ir.ui.menu` |
| `approval_document_ids` | `One2many` — relation `approval.document` |
| `approval_task_line_editable` | `Boolean` |
| `approval_mode` | `Selection` |
| `approval_matrix_id` | `Many2one` — relation `approval.matrix.rule.mixin` |
| `approval_matrix_model` | `Char` |
| `approval_matrix_model_id` | `Many2one` — relation `ir.model` |
| `approval_responsible_id` | `Many2one` — relation `approval.responsible` |
| `approval_task_line_model_id` | `Many2one` — relation `ir.model` |
| `approval_task_line_model` | `Char` — related `approval_task_line_model_id.model` |
| `approval_banner_show` | `Boolean` |
| `approval_task_line_page` | `Boolean` |
| `approval_task_line_field` | `Char` |
| `approval_template_line_id` | `Many2one` — relation `approval.template.line`, compute `compute_approval_template_line_id` |
| `available_approval_template_line_models_ids` | `Many2many` — relation `ir.model`, compute `_compute_available_approval_template_line_models_ids` |
| `auto_register_approval_task` | `Boolean` |
| `need_approval_mode` | `Selection` |
| `need_approval_field` | `Char` |
| `need_approval_function` | `Char` |
| `need_approval_code` | `Text` |
| `custom_approvar_mode` | `Selection` |
| `custom_approvar_field` | `Char` |
| `custom_approvar_function` | `Char` |
| `custom_approvar_code` | `Text` |
| `requestor_field` | `Char` |
| `state_field` | `Char` |
| `state_request_approvals` | `Char` |
| `state_rejected` | `Char` |
| `state_approved` | `Char` |
| `state_canceled` | `Char` |
| `state_reset_to_draft` | `Char` |
| `state_waiting_approvals` | `Char` |
| `available_action_request_approval` | `Boolean` |
| `invoke_validate_request_approval` | `Char` |
| `invoke_approval_start` | `Char` |
| `invoke_approval_done` | `Char` |
| `available_action_approve` | `Boolean` |
| `invoke_validate_approve` | `Char` |
| `approve_action_type` | `Selection` |
| `approve_window_action_id` | `Many2one` — relation `ir.actions.act_window` |
| `approve_server_action_id` | `Many2one` — relation `ir.actions.server` |
| `invoke_method_approve` | `Char` |
| `invoke_before_approve` | `Char` |
| `invoke_after_approve` | `Char` |
| `notes_chatter_approved` | `Boolean` |
| `notes_chatter_approved_action_id` | `Many2one` — relation `ir.actions.server` |
| `available_action_reject` | `Boolean` |
| `invoke_validate_reject` | `Char` |
| `reject_action_type` | `Selection` |
| `reject_window_action_id` | `Many2one` — relation `ir.actions.act_window` |
| `reject_server_action_id` | `Many2one` — relation `ir.actions.server` |
| `invoke_method_reject` | `Char` |
| `invoke_before_reject` | `Char` |
| `invoke_after_reject` | `Char` |
| `notes_chatter_rejected` | `Boolean` |
| `notes_chatter_rejected_action_id` | `Many2one` — relation `ir.actions.server` |
| `available_action_cancel` | `Boolean` |
| `invoke_validate_cancel` | `Char` |
| `cancel_action_type` | `Selection` |
| `cancel_window_action_id` | `Many2one` — relation `ir.actions.act_window` |
| `cancel_server_action_id` | `Many2one` — relation `ir.actions.server` |
| `invoke_method_cancel` | `Char` |
| `invoke_before_cancel` | `Char` |
| `invoke_after_cancel` | `Char` |
| `notes_chatter_cancel` | `Boolean` |
| `notes_chatter_cancel_action_id` | `Many2one` — relation `ir.actions.server` |
| `available_action_reset_to_draft` | `Boolean` |
| `invoke_validate_reset_to_draft` | `Char` |
| `reset_to_draft_action_type` | `Selection` |
| `reset_to_draft_window_action_id` | `Many2one` — relation `ir.actions.act_window` |
| `reset_to_draft_server_action_id` | `Many2one` — relation `ir.actions.server` |
| `invoke_method_reset_to_draft` | `Char` |
| `invoke_before_reset_to_draft` | `Char` |
| `invoke_after_reset_to_draft` | `Char` |
| `notes_chatter_reset_to_draft` | `Boolean` |
| `notes_chatter_reset_to_draft_action_id` | `Many2one` — relation `ir.actions.server` |
| `reminder_interval_number` | `Integer` |
| `reminder_interval_type` | `Selection` |
| `notification_ids` | `One2many` — relation `approval.template.notification` |
| `notification_reminder_id` | `Many2one` — relation `notification.template` |
| `notification_approval_id` | `Many2one` — relation `notification.template` |
| `notification_cancel_approver_id` | `Many2one` — relation `notification.template` |
| `notification_reset_to_draft_target` | `Selection` |
| `notification_reset_to_draft_approver_id` | `Many2one` — relation `notification.template` |
| `notification_approved_id` | `Many2one` — relation `notification.template` |
| `notification_rejection_id` | `Many2one` — relation `notification.template` |
| `notification_rejection_to_approver_id` | `Many2one` — relation `notification.template` |
| `notification_final_approved_id` | `Many2one` — relation `notification.template` |
| `code` | `Text` |
| `type_approval_default` | `Selection` |
| `users_approval_default_ids` | `Many2many` — relation `res.users` |
| `groups_approval_default_ids` | `Many2many` — relation `res.groups` |
| `pdf_sign` | `Selection` |
| `invoke_get_pdf_document` | `Char` |

### Method

- `_compute_available_approval_template_line_models_ids(self)`
- `compute_approval_template_line_id(self)`
- `action_generate_view(self)`
- `remove_generated_view(self)`
- `_create_or_update_view(self)`
- `_generate_arch(self)`
- `_generate_approval_page(self, parent)`
- `_generate_buttons(self, parent)`
- `_generate_field_compute(self)`
- `create(self, vals_list)`
- `write(self, vals)`
- `unlink(self)`
- `check_requester_action_right(self, **kw)`
- `invoke_method(self, transaction_object, method_name, kwargs=None, raise_exceptions=False)`
- `get_context_action(self, transaction_object, approval_task_line=None)`
- `redirect_window_action(self, window_action, context)`
- `approval_action_custom(self, approval_action, **kwargs)`
- `get_state_request_approvals(self)`
- `get_state_waiting_approvals(self)`
- `get_state_field(self)`
- `get_state_rejected(self)`
- `get_state_approved(self)`
- `prepare_dict(self)`
- `get_transaction_status(self, transaction)`
- `get_user_requestor(self, transaction)`
- `is_model_need_approval(self, transaction)`
- `get_custom_approvar_data(self, **kwargs)`
- `is_status_request_approval(self, transaction)`
- `is_status_waiting_approval(self, transaction)`
- `_get_eval_context(self, approval_instance)`
- `_check_python_code(self)`
- `_run_action_code_multi(self, eval_context)`
- `get_config_instance(self, approval_instance)`
- `search_template(self, transaction=None, transaction_model_name=None)`
- `get_approval_matrix_model(self, default='approval.matrix.rule')`
- `get_approval_matrix(self, **kwargs)`
- `get_approval_line_from_matrix(self, **kwargs)`
- `get_notification_approval(self)`
- `get_notification_rejection(self)`
- `get_notification_approved(self)`
- `get_next_reminder_datetime(self, from_date_time=None)`
- `get_approval_instance(self, **kwargs)`
- `get_approval_template_line(self, **kwargs)`
- `get_transaction_object(self, **kwargs)`
- `get_company(self, **kwargs)`
- `get_domain_waiting_status(self, **kwargs)`
- `get_next_approval_task_line(self, approval_task_line=None, **kwargs)`
- `get_last_approval_task_line(self, **kwargs)`
- `search_template_by_model(self, transaction_model_name)`
- `search_template_by_approval_task_line_model(self, model_name)`
- `get_approver_data(self, **kwargs)`
- `get_approval_groups_or_users(self, **kwargs)`
- `get_users(self, **kwargs)`
- `get_access_approval(self, **kwargs)`
- `set_waiting_approval_status(self, transaction_object)`
- `set_approved_status(self, transaction_object, **kwargs)`
- `set_rejected_status(self, transaction_object, **kwargs)`
- `set_reset_to_draft(self, transaction_object, **kwargs)`
- `set_cancel(self, transaction_object, **kwargs)`
- `do_approve(self, approval_task_line=None, **kw)`
- `before_approve(self, **kw)`
- `after_approve(self, **kwargs)`
- `get_approved_message(self, **kwargs)`
- `do_reject(self, approval_task_line=None, **kw)`
- `before_reject(self, **kw)`
- `after_reject(self, **kwargs)`
- `get_rejected_message(self, **kwargs)`
- `do_cancel(self, **kw)`
- `before_cancel(self, **kw)`
- `after_cancel(self, **kw)`
- `get_canceled_message(self, **kwargs)`
- `do_reset_to_draft(self, **kw)`
- `before_reset_to_draft(self, **kw)`
- `after_reset_to_draft(self, **kw)`
- `get_reset_to_draft_message(self, **kwargs)`
- `done_approval(self, **kwargs)`
- `clear_approval(self, **kwargs)`
- `get_all_approval_task_line(self, **kwargs)`
- `get_field_mapping(self)`
- `safe_data_transaction_object(self, vals_list)`
- `send_notification_reminder(self, notification_to_users, **kwargs)`
- `send_notification_approval(self, notification_to_users, **kwargs)`
- `send_notification_cancel_approval(self, notification_to_users, **kwargs)`
- `send_notification_reset_to_draft_approver(self, notification_to_users, **kwargs)`
- `send_notification_approved(self, notification_to_users, **kwargs)`
- `send_notification_rejection(self, notification_to_users, **kwargs)`
- `send_notification_rejection_to_approver(self, notification_to_users, **kwargs)`
- `send_notification_final_approved(self, notification_to_users, **kwargs)`
- `note_chatter_action(self, note_chatter_action, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
