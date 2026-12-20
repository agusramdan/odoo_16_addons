# Design: Approval Template Line for CNI

## Purpose

Provide `approval.template.line` configuration for `cni.approval.transaction` so document templates that select this model can use the approval framework while preserving existing CNI behavior.

## Agreed decisions

- Place shared, model-agnostic configuration in the `metalindo_approval` addon, which owns the CNI model and uses `amr_approval`.
- Preserve existing CNI behavior. The `sts` statuses are `1` not approved, `2` approved, `3` rejected, `4` cancelled, and `5` created. CNI's current next-step lookup considers statuses `1` and `3`.
- Use the existing CNI transition methods as long as testing confirms that the acting user, date, and rejection reason remain correct. The framework does not automatically call all of these methods: the current waiting and rejection paths use field mappings, while the CNI approval method is named `set_approve_state`.
- Do not set status `5` as the reset target without evidence. Leave the reset mapping empty until its behavior is verified.
- If the database already has manually created CNI configuration, preserve it and flag the duplicate for review; do not silently overwrite it.
- If the `account_budget` dependency remains unavailable, perform isolated testing and any possible configuration validation, and document the limitations. Full-install testing is still required.

## Design questions to resolve

- CNI selects the next step by `seq`, then `id`. The generic template-line lookup does not define that order; determine an adjustment that preserves the legacy ordering.
- `approval.template` searches for configuration by model with `limit=1`. Determine how to avoid ambiguity when new configuration is added to a database that already has CNI configuration.
- Test the available waiting, approve, reject, and cancel integrations, including acting user, timestamp, rejection reason, step order, access rights/cost center, and no changes to other document workflows. Verify field and method mappings against the installed CNI model.

## Follow-up decisions

- Add a CNI-specific code adjustment if needed to preserve step ordering by `seq`, then `id`; do not change ordering for other approval models.
- If the database already has configuration for the CNI model, reuse it, do not create another record automatically, and report the conflict for review. Avoid overwriting manual configuration.

### Full-install test waiver

On 15 December 2026, full-install testing of `metalindo_approval` was suspended at the Owner's direction because the Odoo 16 `account_budget` and `account_asset` addons were unavailable in the development environment. The test installation stopped at the `account_budget` dependency before module tests ran. This waiver does not mean that full-install testing passed; rerun it when both addons are available.

Update on 15 December 2026: Enterprise addons were found at `/home/paseo/projects/odoo16-ee/odoo/addons`. Testing with temporary copies of the Enterprise addons and PyJWT passed the dependency checks, but a fresh installation stopped while initializing `metalindo_vendor` because the `res_partner.nib` column was missing. `metalindo_approval` tests had not yet run.

### Vendor installation investigation notes

- `nib` is defined as a `res.partner` field in `metalindo_vendor/models/res_partner.py` and is used in the vendor view and the shipment wizard in `metalindo_metal_accounting`.
- The error occurs when Odoo initializes the `vendor_code` column on a partner table that already contains data; the log shows a read of `res_partner.nib` before that column is created. The `vendor_code` default calls `_('New')`; translation during schema initialization should be investigated as a possible trigger for reading partner records too early, but this has not been verified by a test.
- There is no evidence that the `nib` field needs to move to another addon. One candidate fix is to avoid reading partner records while evaluating the `vendor_code` default, then test fresh installation and upgrade before deciding on a change; check value compatibility and other uses of `_('New')`.

Update: `metalindo_vendor` pre-init now prepares vendor columns that are read before the ORM finishes creating the schema; the manifest also declares the `purchase` dependency used by access rights and menus. A standalone fresh installation of `metalindo_vendor` succeeded. The next full-install attempt stopped at XML ID `cmp_internal_layout.paper_format_internal_layout` while loading `cmp_account`; `metalindo_approval` tests had still not run.

Verification update: `cmp_account` now declares the `cmp_internal_layout` dependency; creation of `maintenance.reason` also preserves legacy data codes when `category_id` is not provided. Installation passed that data, then stopped in `maintenance_work_order.xml`: the `metalindo_maintenance_order_action` action record was updated before it was defined in the subsequently loaded `maintenance_order.xml`. The action ordering and override must be fixed together so fresh installation can continue without changing behavior.

Update: the initial work-order action now includes the required fields and installation passed that error. The next issue was a reference to the legacy menu `metalindo_maintenance.menu_metalindo_inventory` in `maintenance_menu.xml`: there is no definition for that XML ID in the current repository, so fresh installation attempted to create a menu without a name. The menu may still exist in older databases; removing or replacing the reference must account for upgrades.

Final update: the legacy menu is now disabled only if its XML ID exists; a fresh installation of `metalindo_approval` succeeded using temporary Enterprise addons and PyJWT. All five `TestCniApprovalTemplateLine` tests passed after the duplicate test simulated a legacy database without a unique constraint inside the test transaction. Both menu-present and menu-absent paths were also verified. The test waiver is no longer required.
