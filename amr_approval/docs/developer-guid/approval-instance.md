# Model `approval.instance`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_instance.py`](../../models/approval_instance.py#L1150).

## Class `ApprovalInstance`

Odoo description: **Approval Instance**.

- **Type:** `_name` declaration
- **Inheritance:** `approval.instance.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `approval_document_id` | `Many2one` — relation `approval.document`, compute `_compute_approval_document_id` |
| `approval_template_id` | `Many2one` — relation `approval.template`, compute `_compute_approval_template_id` |
| `approval_task_line_model` | `Char` — related `approval_template_id.approval_task_line_model` |
| `approval_task_line` | `One2many` — relation `approval.task.line` |
| `approval_audit_log_ids` | `Many2many` — relation `approval.audit.log`, compute `_compute_approval_audit_log_ids` |
| `user_ids` | `Many2many` — relation `res.users`, compute `_compute_approval_users_groups` |
| `group_ids` | `Many2many` — relation `res.groups`, compute `_compute_approval_users_groups` |

### Method

- `_compute_approval_document_id(self)`
- `_compute_approval_template_id(self)`
- `_compute_approval_audit_log_ids(self)`
- `_compute_approval_users_groups(self)`
- `setup_reject_to_rule_line(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
