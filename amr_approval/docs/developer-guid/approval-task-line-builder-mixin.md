# Model `approval.task.line.builder.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L696).

## Class `ApprovalTaskLineBuilderMixin`

Odoo description: **Ensure Create Helper**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `approval_mode` | `Selection` |
| `approval_matrix_id` | `Many2one` — relation `approval.matrix.rule` |
| `approval_matrix_model` | `Char` |
| `approval_matrix_model_id` | `Many2one` — relation `ir.model` |

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
