# -*- coding: utf-8 -*-

from odoo import models, fields, api
from ..tools.utils import have_method
import logging

_logger = logging.getLogger(__name__)


class ApprovalAuditLog(models.Model):
    _name = 'approval.audit.log'
    _inherit = 'approval.transaction.able.mixin'
    _description = 'Approval Audit Log'
    _order = 'create_date desc'

    name = fields.Char()
    document = fields.Char('Document')
    description = fields.Char('Description')
    company_id = fields.Many2one(
        'res.company'
    )
    user_id = fields.Many2one(
        'res.users',
        "User",
        default=lambda self: self.env.user,
    )
    requester_id = fields.Many2one(
        'res.users',
        "Requester",
    )
    # Apply the approval when the transaction matches the configured group.
    group_name = fields.Char()
    job_position = fields.Char()
    user_delegation_id = fields.Many2one('user.delegation', string="Delegate Rule")
    delegator_user_id = fields.Many2one('res.users', string="On Behalf Of")
    delegatee_user_id = fields.Many2one('res.users', string="Acting User")
    delegatee_job_position = fields.Char()

    delegator_id = fields.Many2one(
        'res.users',
        "Delegator",
        default=lambda self: self.env.user,
        ondelete='set null',
        help="User who delegated the approval action",
    )
    delegator_job_position = fields.Char()
    action_type = fields.Selection([
        ('approve', 'Approve'),
        ('reject', 'Reject'),
        ('reset', 'Reset'),
        ('cancel', 'Cancel'),
        ('behalf_approve', 'Behalf Approve'),
        ('behalf_reject', 'Behalf Reject'),
        ('proxy_approve', 'Proxy Approve'),
        ('proxy_reject', 'Proxy Reject'),
        ('none', 'None'),
    ], required=True, default='none')
    requestor_id = fields.Many2one(
        'res.users',
        "Requestor Approval",
    )
    notes = fields.Text(
        'Notes',
        help="Additional notes or comments regarding the action reject"
    )
    create_date = fields.Datetime(
        string='Execution Time', readonly=True, default=fields.Datetime.now
    )
    request_task_date = fields.Datetime(
        string="Request Task Date",
        readonly=True,
        help="Waktu yang dicatat ketika Approval Task diberikan pada user atau group tertentu.",
    )
    transaction_display_name = fields.Char(
        'Name',
        compute='_compute_transaction_display_name',
        compute_sudo=True,
    )
    notification_template_id = fields.Many2one(
        "notification.template",
        string='Notification',
        ondelete='set null',
    )
    notification_res_id = fields.Integer()

    # Compatible with generic notification requirements.

    notification_to_user_id = fields.Many2one(
        'res.users', string='Notification to User',
        compute="_compute_notification_to_user_id", compute_sudo=True,
        help="User who will receive the notification.",
    )
    notification_to_partner_id = fields.Many2one(
        'res.partner', string='Notification to User/Partner',
        compute="_compute_notification_to_user_id", compute_sudo=True,
        help="User who will receive the notification.",
    )

    is_super_user_approval = fields.Boolean(string='Super User Approval', readonly=True)
    approval_task_line_id = fields.Integer()
    approval_task_line_model = fields.Char()
    approval_task_user_id = fields.Many2one(
        'approval.task.user', string='Approval Assignment', readonly=True, ondelete='restrict',
    )

    @api.depends_context('notification_to_user')
    def _compute_notification_to_user_id(self):
        for rec in self:
            notification_to_user = self.env.context.get('notification_to_user', False)
            if notification_to_user:
                rec.notification_to_user_id = notification_to_user.id
                rec.notification_to_partner_id = notification_to_user.partner_id.id
            else:
                rec.notification_to_user_id = False
                rec.notification_to_partner_id = False

    def get_internal_number(self):
        return self.name

    def get_internal_document(self):
        return self.document

    def get_internal_description(self):
        return self.description

    def get_internal_requestor(self):
        return self.requester_id

    def get_internal_url(self):
        return self.url

    def _compute_transaction_display_name(self):
        for rec in self:
            obj = rec.get_transaction_object()
            rec.transaction_display_name = obj and obj.display_name or rec.name or rec.display_name

    def get_transaction_object(self):
        if not self.transaction_id or not self.transaction_model_name:
            return False
        """Get the parent document ID if available."""
        # This method should be overridden in child classes if needed
        return self.env[self.transaction_model_name].browse(self.transaction_id)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if 'user_delegate_id' in vals:
                user_delegate = self.user_delegate_id.browse(vals['user_delegate_id'])
                if not vals.get('delegatee_user_id'):
                    vals['delegatee_user_id'] = user_delegate.delegatee_id.id
                if not vals.get('delegator_user_id'):
                    vals['delegator_user_id'] = user_delegate.delegator_id.id

        return super(ApprovalAuditLog, self).create(vals_list)

    def create_audit_log(self, **kwargs):
        _field = self._fields
        transaction_model_name = kwargs.get('transaction_model_name')
        transaction_id = kwargs.get('transaction_id')
        transaction_object = kwargs.get('transaction_object')
        approval_instance = kwargs.get('approval_instance')
        approval_document = kwargs.get('approval_document')
        approval_template = kwargs.get('approval_template')
        approval_task_line = kwargs.get('approval_task_line')
        approval_template_line = kwargs.get('approval_template_line')
        if not approval_template_line and approval_task_line:
            approval_template_line = self.env['approval.template.line'].get_approval_template_line(**kwargs)

        if transaction_object and (not transaction_model_name or not transaction_id):
            transaction_id = transaction_object.id
            transaction_model_name = transaction_object._name
        # Ensure an approval document exists for this transaction.
        if not approval_document and transaction_model_name and transaction_id:
            approval_document = self.env['approval.document'].get_document_for_transaction(
                transaction_model_name, transaction_id
            )
        if not approval_instance and transaction_model_name and transaction_id:
            approval_instance = self.env['approval.instance'].get_instance_for_transaction(
                transaction_model_name, transaction_id
            )
        if not approval_template and approval_instance:
            approval_template = approval_instance.approval_template_id
        if not approval_template_line and approval_template:
            approval_template_line = approval_template.approval_template_line_id
        if not transaction_object and approval_template_line and (not transaction_model_name or not transaction_id):
            transaction_object = approval_template_line.get_transaction_object(**kwargs)
            if transaction_object:
                transaction_id = transaction_object.id
                transaction_model_name = transaction_object._name

        if not transaction_object and transaction_model_name and transaction_id:
            transaction_object = self.env[transaction_model_name].sudo().browse(transaction_id)

        kw = dict(kwargs)
        user_delegate = kwargs.get('user_delegate')
        if user_delegate:
            kw['user_delegate_id'] = int(user_delegate)
            kw['delegatee_user_id'] = user_delegate.delegatee_id.id
            kw['delegator_user_id'] = user_delegate.delegator_id.id
        approval_task = kwargs.get('approval_task')
        if approval_task and approval_task.exists():
            kw['request_task_date'] = approval_task.request_approval_task_date

        if kw.get('action_type') in ('approve', 'reject', 'behalf_approve', 'behalf_reject',
                                      'proxy_approve', 'proxy_reject'):
            kw.pop('approval_task_user_id', None)
            actor = kwargs.get('user_execution') or self.env.context.get('user_execution')
            actor_id = ((actor.id if isinstance(actor, models.BaseModel) else actor)
                        or kwargs.get('user_execution_id') or kwargs.get('user_id') or self.env.uid)
            kw['user_id'] = actor_id
            delegation = (kwargs.get('user_delegation') or kwargs.get('user_delegation_id')
                          or kwargs.get('user_delegate') or kwargs.get('user_delegate_id')
                          or self.env.context.get('user_delegation')
                          or self.env.context.get('user_delegation_id'))
            delegation_id = delegation.id if isinstance(delegation, models.BaseModel) else delegation
            if delegation_id:
                delegation = self.env['user.delegation'].sudo().browse(delegation_id).exists()
                if delegation:
                    kw.setdefault('user_delegation_id', delegation.id)
                    kw.setdefault('delegator_user_id', delegation.delegator_id.id)
                    kw.setdefault('delegatee_user_id', delegation.delegatee_id.id)
            task = approval_task or (approval_task_line and getattr(approval_task_line, 'approval_task_id', False))
            if isinstance(task, models.BaseModel) and len(task) == 1 and task.exists():
                domain = [('task_id', '=', task.id), ('user_id', '=', actor_id)]
                if delegation_id:
                    domain.append(('delegation_id', '=', delegation_id))
                assignments = self.env['approval.task.user'].sudo().search(domain, limit=2)
                if len(assignments) == 1:
                    kw['approval_task_user_id'] = assignments.id

        if approval_instance:
            if not kw.get('name'):
                kw['name'] = approval_instance.get_internal_number()
            if not kw.get('document'):
                kw['document'] = approval_instance.get_internal_document()
            if not kw.get('description'):
                kw['description'] = approval_instance.get_internal_description()
            if not kw.get('requestor_id'):
                requestor = approval_instance.get_internal_requestor()
                if requestor:
                    kw['requestor_id'] = requestor.id

        if transaction_object:
            if approval_document:
                if not kw.get('name'):
                    kw['name'] = approval_document.get_internal_number(transaction_object)
                if not kw.get('document'):
                    kw['document'] = approval_document.get_internal_document(transaction_object)
                if not kw.get('description'):
                    kw['description'] = approval_document.get_internal_description(transaction_object)
                if not kw.get('requestor_id'):
                    requestor = approval_document.get_internal_requestor(transaction_object)
                    if requestor:
                        kw['requestor_id'] = requestor.id

            if not kw.get('name') and have_method(transaction_object, 'get_internal_number'):
                kw['name'] = transaction_object.get_internal_number()

            if not kw.get('document') and have_method(transaction_object, 'get_internal_document'):
                kw['document'] = transaction_object.get_internal_document()

            if not kw.get('description') and have_method(transaction_object, 'get_internal_description'):
                kw['description'] = transaction_object.get_internal_description()

            if not kw.get('requester_id') and have_method(transaction_object, 'get_internal_requester_id'):
                kw['requester_id'] = transaction_object.get_internal_requester_id()

            if not kw.get('company_id') and hasattr(transaction_object, 'company_id'):
                kw['company_id'] = transaction_object.company_id.id

            if not kw.get('transaction_id'):
                kw['transaction_id'] = transaction_id

            if not kw.get('transaction_model_name'):
                kw['transaction_model_name'] = transaction_model_name

        if not kw.get('company_id'):
            company = approval_instance.company_id if approval_instance else False
            if not company and approval_task_line:
                if 'company_id' in approval_task_line._fields:
                    company = approval_task_line.company_id
                if not company and 'approval_instance_id' in approval_task_line._fields:
                    company = approval_task_line.approval_instance_id.company_id
                if not company and 'approval_task_id' in approval_task_line._fields:
                    company = approval_task_line.approval_task_id.company_id
            if company:
                kw['company_id'] = company.id

        if approval_task_line:
            if approval_template_line:
                kw.update(approval_template_line.prepare_approval_audit_log(**kw))
            # Map request_task_date to field_started_task_time.
            if not kw.get('request_task_date'):
                _logger.info('request_task_date not set')
            if not kw.get('approval_task_line_id') or not kw.get('approval_task_line_model'):
                kw['approval_task_line_id'] = approval_task_line.id
                kw['approval_task_line_model'] = approval_task_line._name

        if not kw.get('user_id'):
            kw['user_id'] = self.env.user.id

        create_dict = {key: value for key, value in kw.items() if key in _field}
        ignored_keys = [key for key in kw if key not in _field]
        if ignored_keys:
            _logger.warning("Ignored unknown fields in audit log: %s", ignored_keys)
        audit_log = self.sudo().create([create_dict])[0]
        if approval_template_line:
            kwargs['approval_task_line']=approval_task_line
            kwargs['approval_audit_log'] = audit_log
            approval_template_line.update_approval_audit_log(**kwargs)
        return audit_log

    def get_approval_line_for_document(self, transaction_model_name, transaction_id, limit=100):
        self.get_approval_audit_log_for_document(transaction_model_name, transaction_id, limit=limit)

    def get_approval_audit_log_for_document(self, transaction_model_name, transaction_id, limit=100):
        approval_line = self.browse()
        candidate = self.search(
            [('transaction_model_name', '=', transaction_model_name), ('transaction_id', '=', transaction_id)],
            limit=limit,
            order='create_date desc'
        )
        for rec in candidate:
            if rec.action_type in ['reject', 'behalf_reject']:
                # stop on first reject
                # Reset the approval state after a rejection.
                break
            approval_line += rec

        if approval_line:
            # reverse
            approval_line = approval_line[::-1]
        return approval_line

    def notification_requestor(self, **kwargs):
        rec = self.ensure_one()
        notification_res_id = rec.notification_res_id or kwargs.get('notification_res_id')
        if rec.notification_template_id and notification_res_id and rec.requestor_id:
            rec.notification_template_id.send_notification_to_users(rec.requestor_id, notification_res_id)

    def create_approval_audit_log(self, **kwargs):
        transaction_object = kwargs.get('transaction_object')
        kw = dict(kwargs)
        if transaction_object and isinstance(transaction_object, models.BaseModel):
            if have_method(transaction_object, "create_approval_log"):
                if self.env.su:
                    transaction_object = transaction_object.sudo()
                return transaction_object.create_approval_log(**kw)
            kw.update(
                transaction_id=transaction_object.id,
                transaction_model_name=transaction_object._name,
            )
        return self.create_audit_log(**kw)

    def create_approval_audit_log_approved(self, **kwargs):
        kw = dict(kwargs)
        kw['action_type'] = 'approve'
        kw.setdefault('name', 'Approve')
        return self.create_approval_audit_log(**kw)

    def create_approval_audit_log_rejected(self, **kwargs):
        kw = dict(kwargs)
        kw['action_type'] = 'reject'
        kw.setdefault('name', 'Reject')
        return self.create_approval_audit_log(**kw)

    def create_approval_audit_log_canceled(self, **kwargs):
        kw = dict(kwargs)
        kw['action_type'] = 'cancel'
        kw.setdefault('name', 'Cancel')
        return self.create_approval_audit_log(**kw)

    def create_approval_audit_log_reset(self, **kwargs):
        kw = dict(kwargs)
        kw['action_type'] = 'reset'
        kw.setdefault('name', 'Reset')
        return self.create_approval_audit_log(**kw)

    def get_res_id_for_notification(self, notification_approval, **kwargs):
        self.ensure_one()
        res_id = None
        model_name = None
        if notification_approval:
            model_name = notification_approval.model
            if model_name:
                if self.transaction_model_name == model_name:
                    res_id = self.transaction_id
                elif self._name == model_name:
                    res_id = self.id

        return res_id, model_name

    def send_notification(self, **kwargs):
        self.ensure_one()
        notification_log = None
        try:
            notification_approval = kwargs.get("notification_approval")
            if not notification_approval:
                return notification_log

            kwargs['approval_audit_log_id'] = self.id
            if notification_approval:
                res_id, model_name = self.get_res_id_for_notification(notification_approval, **kwargs)
                if res_id:
                    users = self.get_users_for_notification(**kwargs)
                    if self.user_id:
                        notification_approval = notification_approval.with_user(self.user_id)
                    kwargs.pop('users', None)
                    kwargs.pop('res_id', None)
                    notification_log = notification_approval.send_notification_to_users(
                        users, res_id, **kwargs
                    )
        except Exception:
            _logger.exception("skip error")
        finally:
            _logger.info("Send Notification done")
        return notification_log
