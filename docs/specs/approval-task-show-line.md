# Specification: Show Line on Approval Task

## Problem

Users need to open the runtime line currently being processed from the **Approval Task** list. A task stores a dynamic pointer through `approval_model` and `approval_res_id`, so the line model may be `approval.task.line` or a custom model.

## Agreed behavior

1. The **Approval Task** list provides a **Show Line** button next to **Show Detail**.
2. The button opens the record referenced by `approval_model` and `approval_res_id` in a popup using the target model's default form.
3. The popup is read-only in the UI. Odoo read ACLs and record rules for the target model still apply; the action does not use `sudo`.
4. Hide the button when the model or pointer ID is empty.
5. If the pointer references an unavailable model, show a message that the line is unavailable. If the record has been deleted, show a message that the line is no longer available. If ACLs or record rules prevent reading it, show a message that the line is unavailable or the user lacks read access.
6. The button does not open a business transaction and does not fall back to **Show Detail**.

## Implementation decisions

- Store pointer availability in a computed field used to control button visibility in the tree view.
- Implement the action on `approval.task` and check read access to the target model and record before returning the popup form action.
- Set the popup context to disable `create`, `edit`, and `delete`, and set `form_view_initial_mode` to `view`.
- Preserve Odoo access checks on the target model. Do not reveal through the message whether a record is unreadable or does not exist.

## Acceptance

- An empty pointer hides the button.
- A valid pointer opens the correct runtime record, including when the target model is a custom line model.
- The popup uses the target model's form in read-only mode and does not bypass ACLs or record rules.
- A stale pointer or insufficient read rights produces a clear message without opening a business transaction.

## Out of scope

- Changes to **Show Detail**, the approval workflow, or `approval.template.line` configuration.
- Granting new read access to the target model or changing its ACLs/record rules.
- Modifying line data from the popup.

## Status

This specification documents the behavior of the feature in the source implementation. The view has not been verified directly in the ERP UI.
