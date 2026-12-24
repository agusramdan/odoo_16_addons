# Model `approval.template`

This document summarizes the model declarations and API defined by the addon. Source: [`approval_template.py`](../../../models/approval_template.py#L1711). See also [`approval.template.mixin`](../approval-template-mixin.md) for inherited fields and methods.

## Purpose

`approval.template` is the configuration that connects a transaction model to the approval mechanism. A template describes which documents use approval, when approval is required, how to determine approvers, how transaction statuses are mapped, which actions are available, and which notifications are sent. The framework uses this configuration to create or retrieve an `approval.instance` and build tasks for a transaction; the template itself is not an approval instance for a specific transaction.

The concrete model inherits most of its fields and behavior from `approval.template.mixin`. The `unique(model_id)` constraint limits each model to one template. `search_template()` searches for a template by transaction model and returns at most one record. `approval.document` can add document mappings or conditions, but model-based lookup does not always require it.

## Configuration areas and usage

| Requirement | Configuration and behavior |
|---|---|
| Select the transaction | `model_id` selects the model; `model` follows its technical name. `document` and `description` provide document details. `view_id`, `action_id`, and `menu_id` reference the transaction interface. |
| Determine whether approval is required | `need_approval_mode` provides Document, Field, Function, and Code modes. Document checks `approval.document`; Field reads a transaction field; Code evaluates code with `transaction_object` and `result`. See the Function mode note below. |
| Determine approvers | `approval_mode` provides Matrix and Responsible. The selected matrix can provide task lines; the matrix model can also be searched through a fallback method. `approval.template.line` or custom-approver configuration also determines approver data according to the integration path. |
| Map statuses | `state_field` identifies the transaction status field; `state_*` fields store values for the relevant stages. Approval-task status is separate from transaction status. |
| Connect actions | `available_action_*`, `invoke_*`, and window/server action configuration control availability and behavior of request, approve, reject, cancel, and reset actions according to the invoked path. Hooks must match the caller's signature. |
| Display approval | Banner, page, and task-line field options, along with view-generation methods, can add approval elements to the transaction form. Inspect the generated view and user access rights. |
| Send notifications | Notification fields link message templates to approval, rejection, cancellation, reset, and reminder events. Reminder intervals use `reminder_interval_number` and `reminder_interval_type`; delivery also depends on channel and cron configuration. |

`requestor_field` determines the requester source; when empty, `get_user_requestor()` uses `create_uid`. The method also handles source types such as employee and department. For reading status, `get_state_field()` defaults to `state`; request and waiting status lists default to `waiting_approval` when their configuration fields are empty. However, `set_waiting_approval_status()` still requires `state_field` and `state_waiting_approvals` to be set, and uses the first value in the comma-separated waiting list. Therefore, configure these values explicitly and ensure they match the transaction fields.

### Function mode note

In the current implementation, `is_model_need_approval()` checks `need_approval_function == 'field'` for its function-call branch, not `need_approval_mode == 'function'`. `get_custom_approvar_data()` has a similar pattern for `custom_approvar_function`. Consequently, selecting Function mode alone does not guarantee that the configured method is called. Verify the behavior with tests and inspect the source before relying on this mode; this documentation does not change the implementation.

## Purchase example

For a purchase request that requires approval, a `purchase_approval` glue addon can extend `purchase.order` and provide a template for that model. Specify a status field and values that actually exist on the installed model, the requester source, matrix or responsible rules, and the required task-line and notification configuration. The integration submits the transaction to the workflow; the framework then manages the instance and tasks, while the template provides the rules and mappings used.

Test at least a transaction that does not require approval, one that does, every configured approval stage, the reject, cancel, and reset paths in use, and the no-approver case. Verify that status changes and notifications match the configuration. Do not assume example status names exist on `purchase.order` without checking the installed modules.

## Template configuration

A template connects a business model to a workflow. Validate at least the following when creating configuration:

- The model and status field match the transaction model.
- Request, waiting, approved, rejected, cancel, and reset values are valid for the target selection/field.
- `approval.template.line` references the correct task-line model and parent.
- Requester/approver fields and responsible functions return the expected recordset/model.
- Validation hooks, events, and actions have signatures that match how the framework calls them.
- Notifications use models, channels, and templates available in the database.

## Class `ApprovalTemplate`

- **Type:** `_name` declaration
- **Inheritance:** `approval.template.mixin`

### Fields

| Name | Type and primary relation |
|---|---|
| `approval_matrix_id` | `Many2one` — relation `approval.matrix.rule` |

### Methods

- `migrate_approval_task(self, raise_exception=True, skip_send_notification=True, reset_reminder=False,)`
- `unlink(self)`

## Behavior notes

The fields and methods above are defined directly in the source class. The final model behavior may also be inherited from mixins or Odoo and extended by other addons. Before calling a public method through RPC, review record validation, access rights, company context, and parameters. See the source link for compute dependencies, status transitions, side effects, and return contracts.

`migrate_approval_task()` is not a read-only operation: it can delete tasks that are no longer relevant, create or update instances and tasks, and change reminder or notification data. Understand its parameters and data impact before running it. Configured code and server actions also run on the server; restrict configuration-editing rights and review that code.
