# Model `user.delegation`

This document summarizes the model declarations and API defined by the addon. Source: [`user_delegation.py`](../../models/user_delegation.py#L12).

## Class `UserDelegation`

Odoo description: **User Delegation**.

- **Type:** `_name` declaration
- **Inheritance:** `mail.thread`

### Field

| Name | Type and primary relation |
|---|---|
| `active` | `Boolean` |
| `name` | `Char` |
| `company_id` | `Many2one` — relation `res.company` |
| `state` | `Selection` |
| `notification_option` | `Selection` |
| `document_option` | `Selection` |
| `document_ids` | `Many2many` — relation `approval.document` |
| `delegator_id` | `Many2one` — relation `res.users` |
| `delegator_group_ids` | `Many2many` — relation `res.groups`, compute `_compute_delegator_group_ids` |
| `delegatee_id` | `Many2one` — relation `res.users` |
| `start_date` | `Date` |
| `end_date` | `Date` |
| `note` | `Text` |
| `is_prepared_condition` | `Boolean` — compute `compute_is_condition` |
| `is_edit_able_delegator_id` | `Boolean` — compute `compute_is_condition` |
| `is_able_button_revoke` | `Boolean` — compute `compute_is_condition` |
| `filter_user_delegation` | `Boolean` |

### Method

- `get_execution_method(self)`
- `_compute_delegator_group_ids(self)`
- `name_get(self)`
- `ensure_set_number(self)`
- `_set_prepared_state(self)`
- `ensure_state(self)`
- `action_button_submit(self)`
- `action_button_cancel(self)`
- `action_button_revoke(self)`
- `get_prepared_state(self)`
- `compute_is_condition(self)`
- `search_filter_user_delegation(self, operator, operand)`
- `cron_update_delegation_state(self)`
- `_check_different_users(self)`
- `setup_number(self, vals)`
- `create(self, vals_list)`
- `_check_duplicate_active_delegation(self)`
- `has_delegate_group(self, delegatee_id, group_id)`
- `get_all_delegations(self, delegatee_id=None, delegator_id=None, group_id=None, company_id=None, limit=None, document_id=None)`
- `get_notification_user_ids(self, delegator_ids, company_id=None)`
- `get_all_delegatee(self, delegator_ids, company_id=None)`
- `get_all_delegator(self, delegatee_ids, company_id=None)`
- `read_user(self, user)`
- `read(self, fields=None, load='_classic_read')`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
