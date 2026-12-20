# Model `approval.task.user`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_task_user.py`](../../models/approval_task_user.py#L14).

## Class `ApprovalTaskUser`

Odoo description: **Approval Task Assign to User**.

- **Type:** `_name` declaration
- **Inheritance:** `approval.transaction.able.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `active` | `Boolean` |
| `name` | `Char` |
| `document` | `Char` |
| `description` | `Char` |
| `url` | `Char` |
| `date` | `Datetime` |
| `aging` | `Integer` — compute `_compute_aging_display` |
| `aging_display` | `Char` — compute `_compute_aging_display` |
| `transaction_id` | `Integer` |
| `transaction_model_name` | `Char` |
| `company_id` | `Many2one` — relation `res.company` |
| `user_id` | `Many2one` — relation `res.users` |
| `user_type` | `Selection` |
| `delegator_id` | `Many2one` — relation `res.users` |
| `delegation_id` | `Many2one` — relation `user.delegation` |
| `requester_id` | `Many2one` — relation `res.users` |
| `transaction_display_name` | `Char` — compute `_compute_transaction_display_name` |
| `approval_res_id` | `Integer` |
| `approval_model` | `Char` |
| `approval_task_id` | `Integer` |
| `task_id` | `Many2one` — relation `approval.task` |
| `source_application` | `Char` |
| `source_remote` | `Boolean` |
| `reminder_last_datetime` | `Datetime` |
| `reminder_next_datetime` | `Datetime` |
| `reminder_count` | `Integer` |
| `notification_to_user_id` | `Many2one` — relation `res.users`, related `user_id` |
| `notification_to_partner_id` | `Many2one` — relation `res.partner`, related `user_id.partner_id` |
| `notification` | `Boolean` |

### Method

- `get_internal_number(self)`
- `get_internal_document(self)`
- `get_internal_description(self)`
- `get_internal_requestor(self)`
- `get_internal_url(self)`
- `cron_reminder(self)`
- `send_reminder(self, **kwargs)`
- `get_transaction_object(self)`
- `get_field_prepare(self)`
- `prepare_data(self, **kwargs)`
- `create_approval_task_user(self, task, users=None, user_delegations=None)`
- `get_approval_task(self, transaction_id, transaction_model_name)`
- `action_approval_aggregator(self)`
- `get_source_url(self)`
- `_compute_transaction_display_name(self)`
- `send_notification(self, **kwargs)`
- `send_bus_notification(self, **kwargs)`
- `get_approval_task_line(self)`
- `get_approval_template_line(self, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
