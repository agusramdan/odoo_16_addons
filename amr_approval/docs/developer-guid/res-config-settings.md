# Model `res.config.settings`

This document summarizes the model declarations and API defined by the addon. Source: [`res_config_settings.py`](../../models/res_config_settings.py#L6).

## Class `ResConfigSettings`

- **Type:** `_inherit` extension
- **Inheritance:** `res.config.settings`

### Field

| Name | Type and primary relation |
|---|---|
| `module_auth_admin_sso_notification` | `Boolean` |
| `module_auth_admin_sso_approval` | `Boolean` |
| `module_amr_approval_mobile_client` | `Boolean` |

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
