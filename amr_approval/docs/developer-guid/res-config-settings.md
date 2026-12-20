# Model `res.config.settings`

This document summarizes the model declarations and API defined by the addon. Source: [`res_config_settings.py`](../../models/res_config_settings.py#L6).

## Class `ResConfigSettings`

- **Type:** `_inherit` extension
- **Inheritance:** `res.config.settings`

### Field

| Name | Type and primary relation |
|---|---|
| `antareja_application_name` | `Char` |
| `module_antareja_sync_api` | `Boolean` |
| `module_antareja_notification` | `Boolean` |
| `module_antareja_notification_whatsapp` | `Boolean` |
| `module_antareja_whatsapp_migration` | `Boolean` |
| `module_auth_admin_sso_notification` | `Boolean` |
| `module_antareja_approval_admin_user` | `Boolean` |
| `module_antareja_approval_hr_employee_hierarchy` | `Boolean` |
| `module_auth_admin_sso_approval` | `Boolean` |
| `module_amr_approval_mobile_client` | `Boolean` |
| `module_antareja_doa` | `Boolean` |
| `module_antareja_approval_ceria_mobile_intra` | `Boolean` |

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
