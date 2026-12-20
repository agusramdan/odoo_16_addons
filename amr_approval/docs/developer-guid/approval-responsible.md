# Model `approval.responsible`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_responsible.py`](../../models/approval_responsible.py#L130).

## Class `ApprovalResponsible`

Odoo description: **Responsible User for Approval**.

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `active` | `Boolean` |
| `name` | `Char` |
| `model_id` | `Many2one` — relation `ir.model` |
| `model` | `Char` — related `model_id.model` |
| `hierarchy` | `Boolean` |
| `hierarchy_select` | `Selection` |
| `hierarchy_field` | `Char` |
| `hierarchy_function` | `Char` |
| `hierarchy_code` | `Text` |
| `representative` | `Boolean` |
| `representative_select` | `Selection` |
| `representative_field` | `Char` |
| `representative_function` | `Char` |
| `representative_code` | `Text` |
| `members` | `Boolean` |
| `members_select` | `Selection` |
| `members_field` | `Char` |
| `members_function` | `Char` |
| `members_code` | `Text` |

### Method

- `get_data_responsible_object(self, data_type, responsible_object, params=None, raise_exception=True)`
- `get_hierarchy_next(self, responsible_object, params=None, raise_exception=True)`
- `get_hierarchy_list(self, responsible_object, params=None, raise_exception=True, include=False)`
- `get_representative(self, responsible_object, params=None, raise_exception=True)`
- `get_members(self, responsible_object, params=None, raise_exception=True)`
- `is_auto_representative(self)`
- `model_auto_representative(self, model)`
- `to_users(self, responsible_object)`
- `prepare_list_approval_task_line()`
- `prepare_dict_approval_task_line(self, responsible_object=None, members=None, **kwargs)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
