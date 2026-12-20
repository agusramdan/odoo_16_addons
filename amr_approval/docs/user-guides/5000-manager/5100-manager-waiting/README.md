# Manager Waiting

Use Manager Waiting to inspect approval tasks in the manager queue.

## Review a task

1. Open **Approval → Manager → Manager Waiting**.
2. Choose **Show Detail** to open the related transaction.
3. Choose **Show Line** when the task has an available approval line.
4. Use **Assignment User** when an authorized administrator needs to change the responsible user.

The declared action uses `approval.task` and disables record creation, editing, and deletion in this list. The assignment action is restricted to system administrators in the view. Opening the transaction or approval line still follows the target model's access rules.

This menu is declared for the administrator user group. Its effective visibility and the records available to a specific user depend on the database's access configuration.
