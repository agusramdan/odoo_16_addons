# Model `approval.transaction.able.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L166), [`approval_transaction.py`](../../models/approval_transaction.py#L7).

## Class `ApprovalTransactionAbleMixin`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `transaction_id` | `Integer` |
| `transaction_model_name` | `Char` |
| `transaction_ref` | `Reference` — compute `_compute_transaction_ref` |
| `transaction_view_id` | `Many2one` — relation `ir.ui.view` |

### Method

- `get_transaction_object(self)`
- `_selection_transaction_models(self)`
- `_compute_transaction_ref(self)`
- `_inverse_transaction_ref(self)`
- `action_approval_transaction(self)`

## Class `ApprovalTransactionAbleMixin`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `transaction_id` | `Integer` |
| `transaction_model_name` | `Char` |
| `transaction_ref` | `Reference` — compute `_compute_transaction_ref` |

### Method

- `get_transaction_object(self)`
- `_selection_transaction_models(self)`
- `_compute_transaction_ref(self)`
- `_inverse_transaction_ref(self)`
- `action_approval_transaction(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
