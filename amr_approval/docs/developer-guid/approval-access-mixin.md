# Model `approval.access.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_mixin.py`](../../models/approval_mixin.py#L547).

## Class `ApprovalAccessMixin`

Odoo description: **Mixin : Approval Access Mixin**.

- **Type:** `_name` declaration
- **Inheritance:** `approval.type.mixin`

### Field

| Name | Type and primary relation |
|---|---|
| `access_approval` | `Boolean` — compute `_compute_access_rights` |

### Method

- `_compute_access_rights(self)`
- `get_company(self,**kwargs)`
- `get_approval_domain(self)`
- `search_filter_access_approval(self, operator, value)`
- `get_domain_for_current_user(self)`
- `search_for_current_user(self)`
- `search_read(self, domain=None, fields=None, offset=0, limit=None, order=None)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
