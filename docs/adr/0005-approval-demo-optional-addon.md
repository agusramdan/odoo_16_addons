# Move Approval Demo Configuration to an Optional Addon

`amr_approval` continues to own the base model, views, menu, access rights, and Approval Demo setting. The optional `amr_approval_demo` addon, which depends on `amr_approval`, adds `approval.instance.able.mixin` to `approval.demo` and owns the `approval.template` and `approval.document` configuration. This one-way boundary means the approval framework does not have to install the demo integration and configuration, while installing the demo addon still provides a ready-to-use workflow.

When the addon is installed on an older database, its installation hook moves the XML IDs `approval_demo_template` and `approval_demo_document` from the `amr_approval` namespace to `amr_approval_demo` before loading XML data. The new addon data then updates the existing records instead of creating duplicates. Repository references use the new namespace. External integrations that use the old XML IDs must update their references.

Uninstalling the demo addon removes the template and demo-document configuration, as well as generated form views. The base model and `approval.demo` records remain in `amr_approval`; approval history remains in the approval framework models.

Alternatives were to keep the demo integration and configuration in `amr_approval`, which would always install the test workflow with the framework, or to move the entire demo model and interface, which would expand the change beyond workflow ownership. This boundary separates the optional integration and configuration without moving the base model that remains part of the main addon.
