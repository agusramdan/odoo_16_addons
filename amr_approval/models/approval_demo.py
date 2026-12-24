# -*- coding: utf-8 -*-

from odoo import fields, models


class ApprovalDemo(models.Model):
    _name = 'approval.demo'
    _inherit = ['mail.thread']
    _description = 'Approval Demo and Simulation'
    _order = 'name'

    name = fields.Char(required=True)
    company_id = fields.Many2one(
        'res.company', string='Company', default=lambda self: self.env.company
    )
    user_id = fields.Many2one(
        'res.users', string='Requester', default=lambda self: self.env.user
    )
    state = fields.Selection(
        [('draft', 'Draft'), ('waiting_approval', 'Waiting Approval'), ('approved', 'Approved'),
         ('rejected', 'Rejected'), ('cancel', 'Cancel'), ('error', 'Error'), ],
        default='draft',
        string='State',
    )
    description = fields.Text()
