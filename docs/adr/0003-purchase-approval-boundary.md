# Purchase Approval Integration Boundary

The Purchase integration addon owns the `purchase.order` approval configuration and form, while the form extension that combines revision and approval is separated from the revision addon. This boundary avoids a circular dependency and keeps revision usable as a standalone addon; existing installations require a view-identity migration to preserve current references and behavior.

During upgrade, active Purchase tasks are backfilled into per-recipient assignments without resending notifications. Recipients and delegations are determined from their state at migration time because task data does not guarantee that historical assignments can be reconstructed. Tasks without recipients are logged and do not stop the upgrade.
