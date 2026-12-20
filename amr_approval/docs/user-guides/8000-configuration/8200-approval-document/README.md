# Approval Document

Use Approval Document to configure document-specific approval behavior, including the business model, template, condition, and related form view.

## Configure a document type

1. Open **Approval → Configuration → Approval Document**.
2. Set **Code**, **Name**, **Template**, **Model**, **Priority**, **Need Approval**, and **Requestor Group** as required by the workflow.
3. Configure **Condition** to determine when the record applies. Python mode accepts a condition expression.
4. Configure **Approval Task Mapping** for the document number, description, requester, and document details.
5. Set the available **Action Button** values and configure **Pages** for the banner, attachments, and task-line page.
6. Select the target form/view before choosing **Generate View**.

The record can also expose **PDF Digital Sign** settings when the signing integration is available. Use **Remove View** only when a generated view exists. Confirm the target model, referenced fields or methods, and action before generating or removing a view.

If view generation fails, check that the model and form/view are selected and that every referenced field exists. Runtime behavior depends on the target model and installed integrations.
