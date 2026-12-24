# Model `approval.task`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_task.py`](../../models/approval_task.py#L15).

## Class `ApprovalTask`

Odoo description: **Approval Task**.

- **Type:** `_name` declaration
- **Inheritance:** `approval.transaction.able.mixin, approval.responsible.line.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `active` | `Boolean` |
| `name` | `Char` |
| `document` | `Char` |
| `description` | `Char` |
| `url` | `Char` |
| `date` | `Datetime` |
| `request_approval_task_date` | `Datetime` |
| `request_task_date` | `Datetime` — related `request_approval_task_date` |
| `aging` | `Integer` — compute `_compute_aging_display` |
| `aging_display` | `Char` — compute `_compute_aging_display` |
| `transaction_id` | `Integer` |
| `transaction_model_name` | `Char` |
| `company_id` | `Many2one` — relation `res.company` |
| `user_ids` | `Many2many` — relation `res.users` |
| `group_ids` | `Many2many` — relation `res.groups` |
| `requester_id` | `Many2one` — relation `res.users` |
| `user_have_access_to_approval` | `Boolean` — compute `_compute_user_have_access_to_approval` |
| `transaction_display_name` | `Char` — compute `_compute_transaction_display_name` |
| `approval_res_id` | `Integer` |
| `approval_model` | `Char` |
| `approval_instance_id` | `Many2one` — relation `approval.instance` |
| `approval_document_id` | `Many2one` — relation `approval.document` |
| `approval_user_ids` | `Many2many` — relation `res.users`, compute `_compute_approval_user_ids` |
| `approval_access_user_ids` | `Many2many` — relation `res.users` |
| `delegate_approval_user_ids` | `Many2many` — relation `res.users` |
| `source_application` | `Char` |
| `source_remote` | `Boolean` |
| `assignment_able` | `Boolean` — compute `_compute_assignment_able` |
| `approval_task_line_available` | `Boolean` — compute `_compute_approval_task_line_available` |
| `notification_approval_id` | `Many2one` — relation `notification.template` |
| `notification_reminder_id` | `Many2one` — relation `notification.template` |
| `reminder_last_datetime` | `Datetime` |
| `reminder_next_datetime` | `Datetime` |
| `reminder_count` | `Integer` |
| `user_delegation_ids` | `Many2many` — relation `user.delegation`, compute `_compute_user_delegation_ids` |
| `user_delegator_ids` | `Many2many` — relation `res.users`, compute `_compute_user_delegation_ids` |
| `user_delegatee_ids` | `Many2many` — relation `res.users`, compute `_compute_user_delegation_ids` |
| `user_delegation_id` | `Many2one` — relation `user.delegation`, compute `_compute_user_delegation` |
| `notification_to_user_id` | `Many2one` — relation `res.users`, compute `_compute_notification_to_user_id` |
| `notification_to_partner_id` | `Many2one` — relation `res.partner`, compute `_compute_notification_to_user_id` |

### Method

- `_compute_notification_to_user_id(self)`
- `get_internal_number(self)`
- `get_internal_document(self)`
- `get_internal_description(self)`
- `get_internal_requestor(self)`
- `action_archive(self)`
- `get_internal_url(self)`
- `_compute_aging_display(self)`
- `send_reminder(self, **kwargs)`
- `search_filter_approval_user_ids(self, operator, value)`
- `_compute_approval_user_ids(self)`
- `check_access_rights_and_rule(self, user_and_delegator)`
- `_compute_user_have_access_to_approval(self)`
- `check_current_task_access(self, raise_exception=True)`
- `search_filter_user_have_access_to_approval(self, operator, value)`
- `get_users(self)`
- `get_transaction_object(self)`
- `approval_done(self, **kwargs)`
- `get_field_prepare(self)`
- `prepare_data(self, **kwargs)`
- `prepare_create(self, **kwargs)`
- `prepare_write(self, **kwargs)`
- `get_approval_task(self, transaction_id, transaction_model_name)`
- `approval_setup(self, transaction_id, transaction_model_name, reset_request_approval_task_date=True,)`
- `action_approval_aggregator(self)`
- `get_source_url(self)`
- `action_approval_transaction(self)`
- `_compute_transaction_display_name(self)`
- `get_users_for_notification(self, **kwargs)`
- `get_users_for_approval(self, **kwargs)`
- `update_approval_access_user(self, user_ids=None)`
- `update_approval_access_groups(self, group_ids)`
- `get_users_for_mobile_approval(self, **kwargs)`
- `send_to_mobile_approval(self, **kwargs)`
- `send_to_approval_aggregator(self, **kwargs)`
- `done_to_approval_aggregator(self, **kwargs)`
- `send_notification(self, **kwargs)`
- `send_bus_notification(self, **kwargs)`
- `check_approval_task_status(self)`
- `_compute_user_delegation(self)`
- `_compute_user_delegation_ids(self)`
- `get_user_delegation(self)`
- `_compute_assignment_able(self)`
- `_compute_approval_task_line_available(self)`
- `action_assign(self)`
- `action_reassign(self)`
- `action_show_approval_task_line(self)`
- `action_assignment(self)`
- `get_approval_task_line(self)`
- `get_approval_template_line(self, **kwargs)`
- `get_map_group_users(self)`
- `get_approval_names_group_users(self)`
- `get_banner_waiting_approval(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
