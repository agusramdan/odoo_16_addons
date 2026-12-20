# Model `approval.line.auto.register.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L65).

## Class `ApprovalLineAutoRegisterMixin`

- **Type:** `_name` declaration

### Method

- `get_approval_template_line(self)`
- `get_approval_template(self)`
- `state_leave_waiting_approvals(self, approval_template_line, state_approval, create_date=None)`
- `write(self, vals)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
