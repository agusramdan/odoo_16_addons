# Model `approval.responsible.line.mixin`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_responsible.py`](../../models/approval_responsible.py#L21).

## Class `ApprovalResponsibleLineMixin`

- **Type:** `_name` declaration

### Field

| Name | Type and primary relation |
|---|---|
| `assign_responsible_rule` | `Selection` |
| `responsible_rule_id` | `Many2one` — relation `approval.responsible` |
| `responsible_model` | `Char` — related `responsible_rule_id.model` |
| `responsible_id` | `Many2oneReference` |
| `responsible_ref` | `Reference` — compute `_compute_responsible_ref` |
| `responsible_user_id` | `Many2one` — relation `res.users` |

### Method

- `_compute_responsible_ref(self)`
- `_selection_models_responsible(self)`
- `_inverse_responsible_ref(self)`
- `get_responsible_object(self)`
- `get_responsible_members_user(self)`
- `do_assignment(self, new_user_id, reason=None)`
- `action_assignment(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
