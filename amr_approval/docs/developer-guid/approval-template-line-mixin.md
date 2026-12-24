# Model `approval.template.line.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_template_line.py`](../../models/approval_template_line.py#L13).

## Class `ApprovalTemplateLineMixin`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `model_id` | `Many2one` — relation `ir.model` |
| `model` | `Char` — related `model_id.model` |
| `auto_register_approval_task` | `Boolean` |
| `parent_mode` | `Selection` |
| `approval_template_id` | `Many2one` — relation `approval.template` |
| `parent_model_id` | `Many2one` — relation `ir.model`, related `approval_template_id.model_id` |
| `parent_model` | `Char` — related `parent_model_id.model` |
| `parent_filed` | `Char` |
| `state_field` | `Char` |
| `state_canceled` | `Char` |
| `state_rejected` | `Char` |
| `state_approved` | `Char` |
| `state_waiting_approvals` | `Char` |
| `state_reset` | `Char` |
| `approval_mode` | `Selection` |
| `approval_mode_function` | `Char` |
| `approval_mode_fields` | `Char` |
| `responsible_change` | `Selection` |
| `field_sign_title` | `Char` |
| `field_user_execution_id` | `Char` |
| `field_date_execution` | `Char` |
| `field_user_delegation_id` | `Char` |
| `field_started_task_time` | `Char` |
| `field_reason` | `Char` |
| `field_approval_audit_log_id` | `Char` |
| `field_responsible_rule_id` | `Char` |
| `field_responsible_id` | `Char` |
| `field_responsible_user_id` | `Char` |
| `field_reject_to_method` | `Char` |
| `field_matrix_rule_line_model` | `Char` |
| `field_matrix_rule_line_id` | `Char` |
| `field_reject_to_matrix_rule_line_id` | `Char` |
| `field_reject_to_task_id` | `Char` |
| `field_type_approval` | `Char` |
| `field_user_id` | `Char` |
| `field_group_id` | `Char` |
| `field_user_ids` | `Char` |
| `field_group_ids` | `Char` |
| `method_get_user_approval` | `Char` |
| `method_start_task` | `Char` |
| `method_set_waiting_approval_state` | `Char` |
| `method_set_approved_state` | `Char` |
| `method_set_rejected_state` | `Char` |
| `method_set_canceled_state` | `Char` |
| `method_set_to_draft_state` | `Char` |
| `reject_to_method_default` | `Selection` |

### Method

- `create(self, vals_list)`
- `write(self, vals)`
- `get_field_mapping(self)`
- `safe_data_approval_task_line(self, approval_task_line)`
- `invoke_method(self, approval_task_line, method_name, kwargs=None, raise_exceptions=False)`
- `domain_status(self, transaction_id, status, transaction_model_name=None)`
- `domain_waiting_status(self, transaction_id, transaction_model_name=None)`
- `get_state_waiting_approvals(self, **kwargs)`
- `get_state_field(self)`
- `get_state_rejected(self)`
- `get_state_approved(self)`
- `get_state_canceled(self)`
- `get_state_reset(self)`
- `is_status_waiting_approval(self, transaction)`
- `get_approval_instance(self, **kwargs)`
- `get_transaction_object(self, **kwargs)`
- `get_domain_waiting_status(self, approval_task_line, **kwargs)`
- `get_approval_template_line(self, **kwargs)`
- `get_approval_template(self, approval_task_line=None, **kwargs)`
- `get_all_approved_task_line(self, **kwargs)`
- `get_all_approval_task_line(self, status=None, **kwargs)`
- `get_one_approval_task_line(self, status=None, **kwargs)`
- `get_next_approval_task_line(self, **kwargs)`
- `get_last_approval_task_line(self, **kwargs)`
- `search_template_line_by_model(self, model_name)`
- `get_approver_data(self, **kwargs)`
- `get_user_execution(self, approval_task_line=None, **kwargs)`
- `get_users(self, **kwargs)`
- `get_access_approval(self, **kwargs)`
- `_write_approval_task_line(self, approval_task_line, values)`
- `_set_waiting_approval_status(self, approval_task_line=None, **kwargs)`
- `set_approved_state(self, approval_task_line=None, **kwargs)`
- `set_approved_status(self, approval_task_line=None, **kwargs)`
- `set_rejected_state(self, approval_task_line=None, **kwargs)`
- `set_rejected_status(self, approval_task_line=None, **kwargs)`
- `_set_canceled_status(self, approval_task_line=None, **kwargs)`
- `check_action_right(self, approval_task_line, kw)`
- `start_waiting_approval(self, approval_task_line=None, **kwargs)`
- `do_approve(self, approval_task_line_approve, kw)`
- `do_reject(self, approval_task_line_reject, kw)`
- `get_approval_task_line_between(self, start_task, end_task, approve_task_lines)`
- `get_previous_approval_task_line(self, approval_task_line_reject, **kwargs)`
- `plan_to_reject(self, approval_task_line_reject=None, **kwargs)`
- `is_matrix_rule_line_to_requestor(self, matrix_rule_line)`
- `setup_reject_to_rule_line(self, approval_task_lines=None, **kwargs)`
- `clear_approval(self, **kwargs)`
- `create_approval_task_line(self, approval_task_line, **kwargs)`
- `update_approval_audit_log(self, approval_audit_log=None, approval_task_line=None, **kwargs)`
- `domain_rejected_or_approved(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
