# Model `approval.audit.log`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_audit_log.py`](../../models/approval_audit_log.py#L10).

## Class `ApprovalAuditLog`

Odoo description: **Approval Audit Log**.

- **Type:** `_name` declaration
- **Inheritance:** `approval.transaction.able.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `name` | `Char` |
| `document` | `Char` |
| `description` | `Char` |
| `company_id` | `Many2one` — relation `res.company` |
| `user_id` | `Many2one` — relation `res.users` |
| `group_name` | `Char` |
| `job_position` | `Char` |
| `user_delegation_id` | `Many2one` — relation `user.delegation` |
| `delegator_user_id` | `Many2one` — relation `res.users` |
| `delegatee_user_id` | `Many2one` — relation `res.users` |
| `delegatee_job_position` | `Char` |
| `delegator_id` | `Many2one` — relation `res.users` |
| `delegator_job_position` | `Char` |
| `action_type` | `Selection` |
| `requestor_id` | `Many2one` — relation `res.users` |
| `notes` | `Text` |
| `create_date` | `Datetime` |
| `request_task_date` | `Datetime` |
| `transaction_display_name` | `Char` — compute `_compute_transaction_display_name` |
| `notification_template_id` | `Many2one` — relation `notification.template` |
| `notification_res_id` | `Integer` |
| `notification_to_user_id` | `Many2one` — relation `res.users`, compute `_compute_notification_to_user_id` |
| `notification_to_partner_id` | `Many2one` — relation `res.partner`, compute `_compute_notification_to_user_id` |
| `approval_task_line_id` | `Integer` |
| `approval_task_line_model` | `Char` |

### Method

- `_compute_notification_to_user_id(self)`
- `get_internal_number(self)`
- `get_internal_document(self)`
- `get_internal_description(self)`
- `get_internal_requestor(self)`
- `get_internal_url(self)`
- `_compute_transaction_display_name(self)`
- `get_transaction_object(self)`
- `create(self, vals_list)`
- `create_audit_log(self, **kwargs)`
- `get_approval_line_for_document(self, transaction_model_name, transaction_id, limit=100)`
- `get_approval_audit_log_for_document(self, transaction_model_name, transaction_id, limit=100)`
- `notification_requestor(self, **kwargs)`
- `create_approval_audit_log(self, **kwargs)`
- `create_approval_audit_log_approved(self, **kwargs)`
- `create_approval_audit_log_rejected(self, **kwargs)`
- `create_approval_audit_log_canceled(self, **kwargs)`
- `create_approval_audit_log_reset(self, **kwargs)`
- `get_res_id_for_notification(self, notification_approval, **kwargs)`
- `send_notification(self, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
