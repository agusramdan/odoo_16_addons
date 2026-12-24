# Model `approval.status.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L668).

## Class `ApprovalStatusMixin`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `status_approval` | `Selection` |

### Method

- `domain_waiting_status(self)`
- `set_waiting_state(self)`
- `set_waiting_approval_state(self)`
- `set_approve_state(self)`
- `set_reject_state(self)`
- `set_canceled_state(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
