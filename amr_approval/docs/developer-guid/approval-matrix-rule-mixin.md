# Model `approval.matrix.rule.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L262).

## Class `ApprovalTieredMatrixRuleMixin`

- **Type:** `_name` declaration

### Method

- `get_approval_matrix_rule(self, **kwargs)`
- `get_approval_line(self, **kwargs)`
- `prepare_list_approval_task_line(self, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
