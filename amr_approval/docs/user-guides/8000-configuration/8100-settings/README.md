# Settings

Use Settings to enable addon options and select the daily reminder action.

## Configure Approval Addons

1. Open **Approval → Configuration → Settings**.
2. Select **Approval Addons**.
3. Set the options required by the deployment, then save.

The source form declares these settings:

- **Daily Reminder Action** selects a server action for reminder processing. The action must target `reminder.task`.
- **Approval Task per User** enables a separate assignment record for each approver and changes the Waiting Approval menu action for members of its group.
- **Approval Task per User Backward** enables sequential processing for per-user assignments.
- **Delegation of Authority (DoA)** requests installation of the optional `amr_approval_doa` addon.
- **Approval Demo** requests installation of the optional `amr_approval_demo` addon.

The optional modules must be available in the deployed addon path. The demo integration is not present in this repository checkout. The effective Settings view and module availability have not been verified in a live ERP.
