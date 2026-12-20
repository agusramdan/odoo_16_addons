# Bug: Migration approval task fails on empty CNI approval transaction

## Error

Running `records.migrate_approval_task()` raises:

```text
ValueError: Expected singleton: cni.approval.transaction()
```

The traceback reaches `cni.approval.transaction.prepare_approval_task_dict()`, where the superclass calls `ensure_one()` on an empty recordset.

## Cause

During migration, `approval.instance.register_approval_task_line()` can receive no active CNI approval transaction from `get_next_approval_task_line()`. The method-existence check still succeeds for the empty recordset, so `prepare_approval_task_dict()` is called and fails at `ensure_one()`.

## Expected behavior / proposed fix

Call an approval line's `prepare_approval_task_dict()` only when the recordset is nonempty. When no CNI line exists, continue through the existing approval template/template-line fallback in `approval_setup()`.

## Verification scenarios

- Migration with no active CNI approval transaction completes without an `Expected singleton` error and uses the configured template fallback.
- Registration with a populated CNI approval transaction still uses its preparation method and approver data.
