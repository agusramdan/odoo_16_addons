# Approval Matrix

Use Approval Matrix to define ordered approver stages and their conditions.

## Configure the matrix

1. Open **Approval → Configuration → Approval Matrix**.
2. On **List Config**, add the required approval stages in order.
3. For each line, choose a user, group, or responsible model and configure its condition.
4. Add a rejection target where the workflow requires one.
5. Use the **Condition** tab to constrain the whole matrix and **Description** for notes.

The **Python Code** fields execute on the Odoo server. Restrict who can edit them and review their contents. Changes to stage order or conditions can change the approval route; verify all configured paths, including the case where no approver matches.
