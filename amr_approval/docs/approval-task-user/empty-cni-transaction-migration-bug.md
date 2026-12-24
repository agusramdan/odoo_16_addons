# Bug: Migration approval task fails on empty amr_approval approval transaction

## Error

Running `records.migrate_approval_task()` raises:

```text
ValueError: Expected singleton: amr_approval.approval.transaction()
```

The traceback reaches `amr_approval.approval.transaction.prepare_approval_task_dict()`, where the superclass calls `ensure_one()` on an empty recordset.

## Cause

During migration, `approval.instance.register_approval_task_line()` can receive no active amr_approval approval transaction from `get_next_approval_task_line()`. The method-existence check still succeeds for the empty recordset, so `prepare_approval_task_dict()` is called and fails at `ensure_one()`.

## Expected behavior / proposed fix

Call an approval line's `prepare_approval_task_dict()` only when the recordset is nonempty. When no amr_approval line exists, continue through the existing approval template/template-line fallback in `approval_setup()`.

## Verification scenarios

- Migration with no active amr_approval approval transaction completes without an `Expected singleton` error and uses the configured template fallback.
- Registration with a populated amr_approval approval transaction still uses its preparation method and approver data.
