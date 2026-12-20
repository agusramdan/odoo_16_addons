# Model `ensure.create.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L712).

## Class `EnsureCreateMixin`

Odoo description: **Ensure Create Helper**.

- **Type:** `_name` declaration

### Method

- `ensure_create_dict(self, model_name, vals)`
- `_prepare_create_vals(self, model, vals)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
