# Chatter Template

Use Chatter Template to configure message body content for a model and chatter event.

## Configure a template

1. Open **Approval → Configuration → Chatter Template**.
2. Enter a **Name**, select the target **Model**, and choose a **Chatter Type**.
3. Configure the **Body** content and, when required, the **Python Code**.
4. Keep the record active when it should be available; archived records can be filtered from the list.

The declared chatter types are Request Approval, Cancel, Reset To Draft, Rejection, and Approve. The view's Python help includes an unresolved `transaction_object` placeholder, so this guide does not assume that variable is available. Python code executes on the Odoo server and should be reviewed before use.
