# Use a Group-Based, Per-Recipient Approval List

The counterpart pending-approval menu in `amr_approval` uses `approval.task.user` for members of the feature group, while the existing menu continues to use `approval.task` for other users. This lets the list follow applicable recipients and delegations without changing the experience for users who do not use the feature. As a consequence, per-recipient data for both existing and new tasks must be synchronized idempotently and protected by record-level access rules.
