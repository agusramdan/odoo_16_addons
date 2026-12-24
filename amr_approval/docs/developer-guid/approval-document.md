# Model `approval.document`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_document.py`](../../models/approval_document.py#L146).

## Class `ApprovalDocument`

Odoo description: **Document Model Register**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `code` | `Char` |
| `name` | `Char` |
| `priority` | `Integer` |
| `model_id` | `Many2one` — relation `ir.model` |
| `model` | `Char` — related `model_id.model` |
| `generate_field_approval_task_line` | `Boolean` |
| `generate_field_approval_task_line_id` | `Many2one` — relation `ir.model.fields` |
| `generate_view_id` | `Many2one` — relation `ir.ui.view` |
| `view_id` | `Many2one` — relation `ir.ui.view` |
| `action_id` | `Many2one` — relation `ir.actions.act_window` |
| `menu_id` | `Many2one` — relation `ir.ui.menu` |
| `approval_task_line_editable` | `Boolean` |
| `approval_matrix_id` | `Many2one` — relation `approval.matrix.rule` |
| `approval_template_id` | `Many2one` — relation `approval.template`, compute `_compute_approval_template_id` |
| `approval_template_line_id` | `Many2one` — relation `approval.template.line`, related `approval_task_line_model_id.model`, compute `_compute_approval_template_id` |
| `approval_banner_show` | `Boolean` |
| `approval_task_line_page` | `Boolean` |
| `approval_attachment_page` | `Boolean` |
| `approval_task_line_field` | `Char` — compute `compute_approval_template_line_id` |
| `need_approval` | `Boolean` |
| `condition_select` | `Selection` |
| `condition_python` | `Text` |
| `pdf_code` | `Text` |
| `pdf_sign_code` | `Text` |
| `pdf_sign_server` | `Selection` |
| `pdf_sign` | `Selection` |
| `document_select` | `Selection` |
| `document_const` | `Char` |
| `document_field` | `Char` |
| `document_function` | `Char` |
| `number_select` | `Selection` |
| `number_field` | `Char` |
| `number_function` | `Char` |
| `description_select` | `Selection` |
| `description_const` | `Char` |
| `description_field` | `Char` |
| `description_function` | `Char` |
| `requestor_select` | `Selection` |
| `requestor_const` | `Char` |
| `requestor_field` | `Char` |
| `requestor_function` | `Char` |
| `available_action_request_approval` | `Boolean` |
| `available_action_approve` | `Boolean` |
| `available_action_reject` | `Boolean` |
| `available_action_cancel` | `Boolean` |
| `available_action_reset_to_draft` | `Boolean` |
| `available_action_show_sign_pdf` | `Boolean` |
| `requestor_group_ids` | `Many2many` — relation `res.groups` |

### Method

- `name_get(self)`
- `_compute_approval_template_id(self)`
- `get_data_object(self, data_type, transaction_object, params=None, raise_exception=True)`
- `get_internal_number(self, transaction_object)`
- `get_internal_document(self, transaction_object)`
- `get_internal_description(self, transaction_object)`
- `get_internal_requestor(self, transaction_object)`
- `write(self, vals)`
- `action_generate_view(self)`
- `remove_generated_view(self)`
- `_create_or_update_view(self)`
- `_generate_arch(self)`
- `_generate_approval_banner_show(self, parent)`
- `_generate_approval_page(self, parent)`
- `_generate_attachment_page(self, parent)`
- `_generate_field_compute(self)`
- `_generate_buttons(self, parent)`
- `get_approval_document(self, transaction_object)`
- `is_satisfy_condition(self, localdict)`
- `_check_python_code(self)`
- `get_document_for_transaction(self, transaction_model_name, transaction_id)`
- `_get_pdf_eval_context(self, approval_instance)`
- `_check_python_pdf_code(self)`
- `_run_action_pdf_code_multi(self, eval_context)`
- `get_config_pdf_document(self, approval_instance)`
- `_run_action_pdf_sign_code_multi(self, eval_context)`
- `get_config_pdf_sign_document(self, approval_instance, approval_task_line, user_execution, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
