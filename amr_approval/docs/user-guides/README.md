# Approval User Guide

Use these guides to work with the `amr_approval` addon. Numbered directories group and sort the guides; each actionable menu has its own directory and `README.md`.

## Browse by menu

- [Approval](1000-approval/README.md) — waiting approvals, submitted requests, approval history, the demo entry, and delegation.
- [DoA](3000-doa/README.md) — user delegation.
- [Manager](5000-manager/README.md) — manager queues, assignments, notification logs, reminder batches, and assignment migration.
- [Configuration](8000-configuration/README.md) — settings and approval workflow configuration.

Notification templates are configured under Configuration. Notification logs and approval reminder batches are reviewed under Manager.

## Menu structure

The addon source declares the primary paths **Approval → Approval**, **Approval → Manager**, **Approval → DoA**, and **Approval → Configuration**. Some actions also appear in a legacy menu tree. Each action is documented once; the relevant guide notes any additional declared path.

## Availability and verification

- Access to business documents and approval actions depends on each document integration and its effective access rules.
- **Approval Task per User** enables per-recipient assignments and changes which Waiting Approval action is shown to members of its feature group.
- The base addon declares the Approval Demo model and menu. Its optional workflow integration addon, `amr_approval_demo`, is not present in this repository checkout, so the complete demo workflow is not verified here.
- Some notification channels and delegated-approval integrations depend on additional addons.
- Menu labels and visibility are based on addon source. Runtime visibility, translations, and live UI behavior have not been verified in an ERP session.
