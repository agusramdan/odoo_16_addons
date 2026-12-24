# Approval Template Lines

Use Approval Template Lines to map approval behavior to a business model's approval-line model.

## Configure a line mapping

1. Open **Approval → Configuration → Approval Template Lines**.
2. Select the approval-line **Model** and choose a **Parent Mode**.
3. For **Specific** mode, set the parent template and parent field. For the other mode, verify the line is intended to apply without that specific parent mapping.
4. Choose the **Approval Mode** and configure its function or field source.
5. Set **Auto Register** when the integration requires automatic line registration.
6. Map approval states, approver fields, execution fields, responsible fields, rejection targets, and transition methods.

Every configured field and method must exist on the selected model. Verify the state transitions against that model before using the mapping in an active workflow.
