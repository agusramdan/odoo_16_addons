# Developer Guide: `amr_approval`

## 1. Purpose and scope

`amr_approval` is an approval and notification framework for Odoo 16. The addon provides approval configuration, approval instances and tasks, approver evaluation, audit logging, delegation, reminders, and hooks that let business models use the workflow.

This guide is for developers who need to read, integrate, or extend the framework. The user guide and menu descriptions are available in [`user-guides/README.md`](user-guides/README.md).

Detailed field and method references for each model are in the [`developer-guid`](developer-guid/README.md) directory.

The manifest depends on `base`, `base_setup`, and `mail`. Integrations with HR, Accounting, Purchase, mobile, WhatsApp, signing, and other business addons live in separate addons. The `module_*` fields in configuration only offer optional addon installation; they are not direct dependency declarations.

## 2. Architecture map

The main configuration and runtime-record flow is:

```text
approval.document (document type mapping, when used)
        │
        └── approval.template (workflow and transaction states)
                ├── approval.template.line (task-line model and field mapping)
                ├── approval.matrix.rule / approval.matrix.rule.line
                │        or approval.responsible
                └── notification.template

business model + approval.instance.able.mixin
        │ request / register
        ▼
approval.instance ── approval.task.line ── approval.task
        │                    │                    └── approval.task.user
        │                    │                         (recipient / delegate)
        └──────────── approval.audit.log       reminder.log
```

A flow does not always use `approval.document`: a template can be found by model, and a legacy integration can provide its own task-line model through `approval.template.line` configuration.

## 3. Important models

| Model | Role |
|---|---|
| `approval.document` | Maps document types/conditions to a template and stores document-model, action, menu, and view metadata. |
| `approval.template` | Configures the transaction model, status field and values, task creation, requester/approver actions, events, and notifications. |
| `approval.template.line` | Configures the approval-line model, parent relation, field mapping, status methods, and approver source. |
| `approval.matrix.rule`, `approval.matrix.rule.line` | Selects approvers in sequence based on users, groups, responsibles, and conditions. |
| `approval.responsible` | Resolves users/groups from field, function, hierarchy, representative, or member configuration. |
| `approval.instance` | Stores runtime context for one transaction: transaction model and ID, requester, company, template, related status, and task lines. |
| `approval.task.line` | Stores one approval stage, approver, stage status, execution time, delegation, and rejection reason. This model uses `approval.task.line.reject.mixin` for reject-target information and the matrix-line reference. |
| `approval.task` | Provides a workflow task/queue addressed to a user or group for action. |
| `approval.task.user` | Stores each user's task assignment, including recipient type (primary/delegate), delegator, notification configuration, and reminder data. Records are created from task users and relevant delegations, and archived when an old task is replaced. |
| `approval.audit.log` | Stores traces of requests, approvals, rejections, cancellation, resets, and related changes. |
| `notification.template`, `notification.log`, `chatter.template` | Render and send messages, and store delivery results/payloads and errors. Specific channels may require another addon. |
| `user.delegation`, `approval.task.assignment.history` | Handle delegation and assignment-change history. |
| `reminder.log` | Stores reminder processing records. Reminders run through the cron declared in `data/ir_cron.xml`. |

Core model definitions and integration methods are in [`models`](../models). Approval wizards are in [`wizard`](../wizard), and ACLs are in [`security/ir.model.access.csv`](../security/ir.model.access.csv).

## 4. Approval lifecycle

1. The caller obtains the transaction model and searches for a matching template. If an approval document exists, its configuration can determine the template and condition to use.
2. The framework creates or retrieves an `approval.instance` for the `transaction_model_name` and `transaction_id` pair.
3. The template and matrix/responsible configuration build approver lines. Active lines are exposed as `approval.task` records for authorized users/groups.
4. The requester submits the approval. The template runs configured validation and hooks, maps the transaction status to the waiting value, and starts the first task.
5. The approver calls `action_approve` or `action_reject`. Access is checked before the line status changes; approval/rejection updates the transaction according to configuration and records an audit log.
6. Rejection follows `reject_to_method` (for example, return to the requester, previous stage, or a specific stage). After the final stage, the template runs the completion hook and sets the transaction's final status.
7. Notifications and reminders are sent according to template configuration. Integration addons can extend event details.

`approval.task` represents a workflow task for a transaction, while `approval.task.user` represents its assignment to each user. When a task is created, the framework copies document and reminder data from the task, then creates recipient records for the primary user and relevant delegates. For a delegation, the record stores `delegator_id`, `delegation_id`, and `user_type`; delegation options determine whether the delegator receives a notification, while the delegatee receives one. Use this model for recipient-specific needs such as reminders and aggregation; do not treat one `approval.task` record as equivalent to one recipient.

Transaction state names are not global constants. Each template defines `state_field` and the waiting, approved, rejected, canceled, and reset states for its business model. `approval.task.line` status is a stage status, not a replacement for the transaction document status.

### Router and generic approval buttons

For transaction models using `approval.instance.able.mixin`, generic approve and reject actions follow this path:

```text
Transaction form: approval_action(context={'approval_action': 'approve' or 'reject'})
    → approval.instance.able.mixin.approval_action()
    → approval.instance.approval_action()
    → approval.template.do_approve() / do_reject()
    → approval.template.line.do_approve() / do_reject()
    → approval-stage changes and approval.audit.log
```

`approval.instance` prepares transaction and task context, the actor, and action rights. `approval.template` forwards the decision to `approval.template.line`, which processes the stage using model configuration, field mappings, and methods. Configured hooks, validations, and custom actions can affect this path.

To generate buttons on a form, register the model and form in `approval.document`, enable `available_action_approve` and `available_action_reject` as needed, and run **Generate View**. The generator creates an inherited view with an `approval_action` button and action context; the base form does not need to define its own approve or reject buttons. Enable request or reset actions in the document configuration as needed. Do not generate the same button from both `approval.template` and `approval.document` for the same form, because both generators add buttons.

New approve and reject audits store `approval_task_user_id` for the acting user's assignment when it can be determined unambiguously from the task, user, and delegation information. If the assignment is unavailable or ambiguous, the action still proceeds and the field is left empty. Other assignments that end at the same time do not mean those recipients made the decision; assignment and audit records remain traceable after the source task is deleted.

## 5. Integrating business models

### Separate integration in a glue addon

Keep the main business addon installable and usable without a direct dependency on an approval addon such as `amr_approval` whenever possible. Put approval integration in a glue addon that depends on both connected addons. This lets the business feature and approval workflow be developed, tested, and installed independently as needed.

For example, Purchase integration can be provided by a `purchase_approval` addon:

```text
purchase                 amr_approval
     \                     /
      \                   /
       purchase_approval
```

Example section of `purchase_approval/__manifest__.py`:

```python
{
    'name': 'Purchase Approval Integration',
    'version': '16.0.1.0.0',
    'depends': ['purchase', 'amr_approval'],
    'data': [
        # Purchase views and approval configuration.
    ],
    'installable': True,
}
```

Keep model and Purchase view inheritance that uses approval mixins or fields, template configuration, extra access rights, and integration hooks in the glue addon. Use addon names and approval dependencies that match the project implementation; if the integration uses an API from another approval addon, include that addon in `depends` too. For example, [`amr_approval_payment_request_approval`](../../amr_approval_payment_request_approval/__manifest__.py) depends on `amr_approval_payment_request` and `metalindo_approval`.

Install the glue addon only in databases that need the integration. Test the business addon independently, then test it again with the glue addon installed, including request, approve, and reject flows. If approval is a required part of the main business addon's contract, an explicit direct dependency may be appropriate.

### Model implementation

The main integration pattern used in this repository is to add `approval.instance.able.mixin` to a transaction model. See [`amr_approval_payment_request_approval/models/payment_request_approval.py`](../../amr_approval_payment_request_approval/models/payment_request_approval.py) for an example.

Example project pattern:

```python
from odoo import api, models


class MyDocument(models.Model):
    _name = "my.document"
    _inherit = [_name, "approval.instance.able.mixin"]

    @api.model
    def get_internal_document(self):
        return "My Document"

    @api.model
    def get_internal_description(self):
        return "Approval for My Document"

    def get_internal_requester_id(self):
        self.ensure_one()
        return self.create_uid.id
```

Adjust hooks to the document's needs. Hooks used by repository integrations include:

- `get_internal_document()` and `get_internal_description()` for internal labels.
- `get_internal_requester_id()` for the requester.
- `get_transaction_value()` when a matrix/condition uses the transaction value.
- `get_internal_menu_id()` and `get_internal_action_id()` when notification links must open a specific menu/action.
- `is_status_waiting_approval()` when the business model needs a custom status check.

Method names, record counts, and return types must match the callers in [`approval_instance_able.py`](../models/approval_instance_able.py), [`approval_transaction_task.py`](../models/approval_transaction_task.py), and [`approval_template.py`](../models/approval_template.py). Do not copy unused hooks without checking their default behavior and implementations in other modules.

For custom/legacy task lines, `approval.template.line` can configure the line model, parent, status field name, approver field name, and transition method names. Empty configuration fields can trigger defaults/fallbacks; ensure the selected fields and methods exist on the target model. Auto-registration behavior also depends on the auto-registration mixin and the business model's status field.

## 6. Template and matrix configuration

### Template

The template connects a business model to a workflow. Configuration guidance and the model reference are in [`approval.template`](developer-guid/0001_approval_template/README.md).

### Matrix

`approval.matrix.rule.line` is evaluated to build staged approvers. A line can resolve users/groups directly or through a responsible, and can have a condition and a reject target. Changes to ordering or conditions can change the entire approval path, so test documents with no approvers, one approver, multiple stages, and rejection scenarios.

Python conditions and configured code run through `safe_eval`. Configured code executes on the server: restrict who can change it, review changes, and never use untrusted input as code.

## 7. Security and access rights

- Each model's ACLs are declared in [`security/ir.model.access.csv`](../security/ir.model.access.csv). ACL grants can combine across groups; hiding a button/view is not RPC protection.
- Runtime approval records also use
  [`security/approval_record_rules.xml`](../security/approval_record_rules.xml).
  Global company rules cover approval instances, task lines, tasks, task
  assignments, and audit logs; `company_id = False` is allowed. For a task line
  without `approval_instance_id`, company scope follows
  `approval_task_id.company_id` when a task exists. A line with neither parent
  is treated as companyless.
- Audit-log creation takes the company from the transaction, then falls back to
  its approval instance or task line when that company is empty. This keeps a
  known company boundary on audit records while preserving companyless
  approvals.
- Internal-user read rules limit instances, lines, tasks, and audit logs to
  requesters and workflow participants. Participants include configured
  users/groups, assigned users and delegates, and users who executed an
  approval. System administrators can read all these records in their allowed
  companies. Companyless records still need to pass the requester/participant
  rule for regular users.
- `action_approve`/`action_reject` and related helpers must check approver/delegation access before a transition.
- `approval.task.line.write()` rejects direct changes to `status_approval` from a non-sudo environment. Validated workflow transitions use an internal helper; do not add a `sudo().write()` path for status without authorization checks.
- Some notification, configuration, and task-creation paths use `sudo()`. Extend elevated access only when required, for the smallest possible record/field scope, and after validating input.
- Model methods without a `_` prefix can be called through RPC. Public methods must validate records, parameters, access, and company; new internal methods should use a `_` prefix.
- Python configuration fields, server actions, email templates, URLs, domains, and model names are sensitive integration points. Do not trust their values solely because they come from database configuration.

ACLs are not the entire security policy: other addons can add ACLs, record rules, groups, model overrides, or menus. Test with a regular user, approver, requester, delegate, and administrator in the target database.

### Super User Approval (partially implemented)

Super User Approval applies to all approval types. `approval.template.line.check_action_right` reads a JSON list of user IDs from the `amr_approval.super_user_approval` parameter; it does not search for a task or restrict the document model or task status. Invalid parameter values do not grant the special privilege. User selection through Settings remains to be implemented.

This privilege does not grant general document read or edit access, and Manager Approval menu rights remain separately configured. Document access rules, business validation, and workflow status and transition rules remain in force. Decisions follow the normal workflow; users may process documents they submitted themselves. Do not add document-model or active-task checks back to `check_action_right`.

Standard approver and delegation checks take precedence. If neither grants access and the super-user privilege is used, the check result carries `is_super_user_approval`; the audit provides a field with the same name to mark the decision and stores the actual acting account. Designation does not create assignments or send automatic notifications. Removing an ID from the parameter revokes the privilege at the next check without changing history.

The end-to-end approve and reject paths have been tested on `approval.demo` after `amr_approval_demo` adds `approval.instance.able.mixin` to that model. Both paths use document and task-line actions; a task line requiring a special decision forwards it to the document's `approval_action` so status tokens and workflow validation remain in force. Tests confirm the final status and that the audit stores the super-user actor and marker. User selection through Settings and verification on other business models are not yet available. Before using the feature on another model, test that model's workflow, business validation, document access rights, and audit identity.

## 8. Notifications and cron

`notification.template` renders a payload for the selected recipients and channels, then records delivery in `notification.log`. Delivery is split into per-channel methods (email, chat, mobile, and extension channels). Do not resend a log before checking the recipient, payload, and error, to avoid duplicate sends or incorrect data delivery.

The reminder cron is defined in `data/ir_cron.xml`; reminder calculation and dispatch logic is in the reminder/task/template models. When changing intervals, batching, or retry status, check retry behavior so the same record is not repeatedly sent or skipped.

## 9. Code and data layout

- `models/`: ORM, workflow, configuration, standard integrations, audit, and notifications.
- `wizard/`: approve/reject/reset/sign dialogs, assignment, and condition editor.
- `views/`: forms, lists, actions, menus, and settings configuration.
- `data/`: cron jobs, server actions, and default templates.
- `security/`: model ACLs.
- `tools/`: internal helpers and REST utilities.
- `docs/user-guides/`: user documentation; `docs/developer-guide.md`: developer documentation.

`__manifest__.py` determines load order. Load ACLs and data before views/actions that reference their models or external IDs. Declare a parent menu before child menus that reference it. When adding XML/Python files, register data files in the manifest and import models/wizards through the relevant `__init__.py`.

## 10. Installation and local checks

On Odoo 16, a generic CLI command for a fresh database is:

```sh
odoo -d <database> -i amr_approval --stop-after-init
```

To upgrade:

```sh
odoo -d <database> -u amr_approval --stop-after-init
```

This project worktree provides `./.agents/skills/odoo-devenv/odoo-ctl.sh install amr_approval` and `./.agents/skills/odoo-devenv/odoo-ctl.sh upgrade amr_approval`. Use an isolated development database; do not run installation or upgrades on a production database as a check.

After a change, check at least the following:

1. The addon can be installed and upgraded on Odoo 16.
2. All files in `data` and `views` load without missing external IDs or fields.
3. Configured request, register, approve, reject, cancel/reset flows, audit logging, and notifications behave as expected.
4. A non-approver cannot run an approval transition or directly change status.
5. Integrations using this addon remain compatible; search callers and overrides across all addon paths before changing a signature or hook.

## 11. Troubleshooting notes

- **`Field ... does not exist in model ...` while loading a view:** ensure the model inherits the mixin/field that defines it, the view field name matches, and Python changes have been reloaded into the registry.
- **`External ID not found` for a menu/action:** ensure the XML ID is created earlier in manifest order; define parent menus before child menus.
- **No approver/task:** trace the selected template, document/matrix condition, responsible return value, company, transaction status, and `approval.template.line` mapping.
- **Transaction status differs from task status:** verify `state_field` and template state values against the business model's selection. Line and document statuses are controlled by different configuration.
- **Notification failure:** inspect `notification.log`, channel, payload, template, recipient data, and the channel addon's dependency.
