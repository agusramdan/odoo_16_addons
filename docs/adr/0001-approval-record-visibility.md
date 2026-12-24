# Approval record visibility follows company and workflow role

Approval runtime records are restricted by a global allowed-company rule and a requester or workflow-participant read rule. Records with no company remain valid and pass the company boundary; task lines without an approval instance use the linked task's company when available, and lines without either parent are treated as companyless. System administrators retain read access within their allowed companies.
