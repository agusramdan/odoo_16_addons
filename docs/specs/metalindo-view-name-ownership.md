# Specification: Metalindo Transaction View Selection

## Purpose

Configuration of the Metalindo-specific transaction view name belongs in the `metalindo_approval` addon. `amr_approval` must remain installable without that configuration and must open transactions using Odoo's default form.

## Agreed behavior

1. `metalindo_approval` owns the Char field `view_name` on `approval.template.mixin` and `approval.transaction.view.able.mixin`.
2. The runtime field applies to models that inherit the transaction mixin, including approval instances, approval tasks, and approval task lines.
3. Resolve the view name against `ir.ui.view.name` and the transaction model. If no matching view is found, preserve the base view selection, which is the default form unless a base runtime view has been configured.
4. An explicit transaction view name takes precedence over the template value. The template value is the default when creating an approval line.
5. Keep the `view_name` field visible in the Approval Template list in its existing position.
6. Do not change the behavior of `approval_document_id.view_id`. The existing CNI `view_name` field is out of scope.
7. Upgrades with `metalindo_approval` installed preserve stored values on the same model and field name. No special value preservation is required when the addon is uninstalled.

## Addon boundary

`amr_approval` does not declare or read `view_name`; it provides `approval.transaction.able.mixin` as a generic action and remains installable without Metalindo. Without `metalindo_approval`, transaction actions use the generic title "Transaction" and the base view selection, which opens the default form unless a base runtime view has been configured. `metalindo_approval` declares `approval.transaction.view.able.mixin`, adds it to approval instances, tasks, and task lines, and provides the `view_name` field, view selection, template default, and template-list column.

## Out of scope

- Replacing `view_name` with a view relation or XML ID.
- Changing the legacy CNI field or document view selection.
- Preserving the column when `metalindo_approval` is intentionally uninstalled.
