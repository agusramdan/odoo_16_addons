# User Delegation

Use User Delegation to define a date-limited approval delegation from one user to another.

## Create a delegation

1. Open **Approval → DoA → User Delegation**.
2. Create a record and select the **Delegator**, **Delegatee**, **Start Date**, and **End Date**.
3. Choose whether notifications go to the delegatee only or to both users.
4. Choose **All Documents** or **Selected Documents**. If you choose Selected Documents, select the applicable approval documents.
5. Set the company when the multi-company field is available, add Notes if needed, and choose **Submit**.

The source requires the delegatee and both dates. The company field is shown to multi-company users. After submission, the addon calculates **Prepared** when the start date is in the future, **Active** when today falls within the date range, or **Expired** when the end date has passed. A scheduled update advances prepared and active records as their dates change.

## Manage a delegation

- **Cancel** is available for a prepared delegation to its delegator or an ERP manager.
- **Revoke** is available for an active delegation to its delegator or an ERP manager; the action sets its state to expired.
- Non-manager users see delegations where they are the delegator or delegatee. ERP managers can search across users.

The addon rejects a delegation where the delegator and delegatee are the same user. It also rejects overlapping active delegations for the same pair of users. Delegation effects depend on the approval integration and effective access rules; these were not verified in a live ERP session.
