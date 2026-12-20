# Approval Demo

The base addon declares an `approval.demo` model, a menu, and a basic form with Name, Requester, Company in multi-company databases, Description, and a status field.

The form in this checkout does not define Request Approval, Approve, or Reject buttons. Those workflow controls are expected from the optional `amr_approval_demo` integration addon, which is not present in this repository. Treat the complete demo workflow as unavailable until that addon is installed and verified in the target ERP.

The declared menu requires the **Approval Demo** feature group. System administrators also have model access. The availability and runtime visibility of the optional addon have not been verified.
