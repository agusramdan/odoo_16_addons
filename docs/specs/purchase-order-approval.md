# Purchase Order Approval Integration

## Purpose

Register `purchase.order` as an `approval.document`, move the Purchase approval form to the Purchase integration addon, and migrate active Purchase tasks to per-recipient assignments without changing the existing business workflow.

## Acceptance criteria

- Initial configuration maps all `purchase.order` records to the approval document; administrator changes to the configuration are not overwritten during upgrades. Existing submit, confirm, revise, and exception behavior remains unchanged.
- `metalindo_purchase_approval` owns the Purchase approval form. Separate the revision-derived view so it does not introduce a circular dependency. Fresh installation and upgrades must preserve existing behavior and referenced view identities without creating duplicate views.
- During an upgrade, process only active `approval.task` records for `purchase.order`. Use recipients and delegations applicable at migration time, preserve assignment history, and avoid duplicates when the migration is rerun.
- The migration does not resend notifications. Tasks without recipients do not fail the upgrade; log their count and task IDs in the upgrade log.
- Test fresh installation and upgrade with Purchase Revision; verify inherited views and XML identities, administrator-modified configuration data, active and inactive tasks, delegations, repeated migration, and tasks without recipients.

## Migration constraints

The legacy migration from `cni.approval.transaction` to `approval.task` and the backfill from `approval.task` to `approval.task.user` are two separate stages. The backfill does not recreate older tasks or change PO status. View migration must account for module upgrade order and records already present in the database.
