# Developer Guide: `amr_approval` Models

This directory is the model index for the `amr_approval` addon. Each page summarizes declarations, fields, methods, inheritance, and links to source files. For system flows, security, integration, installation, and troubleshooting, see the [general developer guide](../developer-guide.md).

## Main relationship map

```text
approval.document → approval.template → approval.template.line
                           ├→ approval.matrix.rule / approval.responsible
                           └→ approval.template.notification
business model + mixin → approval.instance → approval.task.line → approval.task → approval.task.user
                                                             └→ approval.audit.log / notification.log / reminder.log
```

This directory covers persistent, transient, abstract/mixin, and Odoo model-extension classes defined in `models/`. Extension pages use the target model's name.

## Model catalog

### Approval configuration

- [`approval.document`](approval-document.md)
- [`approval.template`](0001_approval_template/README.md)
- [`approval.template.mixin`](approval-template-mixin.md)
- [`approval.template.line`](approval-template-line.md)
- [`approval.template.line.mixin`](approval-template-line-mixin.md)
- [`approval.template.notification`](approval-template-notification.md)
- [`approval.matrix.rule`](approval-matrix-rule.md)
- [`approval.matrix.rule.line`](approval-matrix-rule-line.md)
- [`approval.responsible`](approval-responsible.md)
- [`approval.responsible.line.mixin`](approval-responsible-line-mixin.md)
- [`rule.condition.mixin`](rule-condition-mixin.md)

### Workflow and tasks

- [`approval.instance`](approval-instance.md)
- [`approval.instance.mixin`](approval-instance-mixin.md)
- [`approval.instance.able.mixin`](approval-instance-able-mixin.md)
- [`approval.task`](approval-task.md)
- [`approval.task.user`](approval-task-user.md)
- [`approval.task.line`](approval-task-line.md)
- [`approval.task.line.mixin`](approval-task-line-mixin.md)
- [`approval.task.line.reject.mixin`](approval-task-line-reject-mixin.md)
- [`approval.transaction.able.mixin`](approval-transaction-able-mixin.md)
- [`approval.transaction.task.able.mixin`](approval-transaction-task-able-mixin.md)
- [`approval.task.line.builder.mixin`](approval-task-line-builder-mixin.md)
- [`approval.task.line.assignment.mixin`](approval-task-line-assignment-mixin.md)
- [`approval.task.line.access.mixin`](approval-task-line-access-mixin.md)
- [`approval.auto.register.mixin`](approval-auto-register-mixin.md)
- [`approval.line.auto.register.mixin`](approval-line-auto-register-mixin.md)
- [`approval.access.mixin`](approval-access-mixin.md)
- [`approval.status.mixin`](approval-status-mixin.md)
- [`approval.type.mixin`](approval-type-mixin.md)
- [`approval.matrix.rule.mixin`](approval-matrix-rule-mixin.md)
- [`ensure.create.mixin`](ensure-create-mixin.md)

### Audit, assignments, and reminders

- [`approval.audit.log`](approval-audit-log.md)
- [`approval.task.assignment.history`](approval-task-assignment-history.md)
- [`approval.mass.assignment.command`](approval-mass-assignment-command.md)
- [`user.delegation`](user-delegation.md)
- [`reminder.log`](reminder-log.md)
- [`reminder.task`](reminder-task.md)

### Notifications

- [`notification.template`](notification-template.md)
- [`notification.log`](notification-log.md)
- [`chatter.template`](chatter-template.md)

### Odoo integration and configuration

- [`ir.config_parameter.able.mixin`](ir-config-parameter-able-mixin.md)
- [`application.server`](application-server.md)
- [`res.company`](res-company.md)
- [`res.partner`](res-partner.md)
- [`res.users`](res-users.md)
- [`res.groups`](res-groups.md)
- [`res.config.settings`](res-config-settings.md)
- [`ir.actions.server`](ir-actions-server.md)

## Using this documentation

- Computed fields are listed with their compute method when it can be identified from the declaration; read the source method for dependencies and side effects.
- Method signatures describe the code API but do not guarantee that a method is safe to call through RPC.
- Fields and methods inherited from parent mixins also form the final model, even when they are not repeated on a child page.
- Database configuration and integration addons can change runtime behavior.
