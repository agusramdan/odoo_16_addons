# Model `res.partner`

This document summarizes the model declarations and API defined by the addon. Source: [`res_partner.py`](../../models/res_partner.py#L10).

## Class `ResPartner`

- **Type:** `_inherit` extension
- **Inheritance:** `res.partner`

### Method

- `format_phone_number(self, phone)`
- `get_phone_number(self)`
- `send_odoobot_message(self, message)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.
