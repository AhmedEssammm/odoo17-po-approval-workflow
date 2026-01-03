from odoo import models, fields, api


class PoRejection(models.Model):
    _name = 'po.rejection'
    _description = 'Purchase Order Rejection'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'create_date desc'
    _rec_name = 'purchase_order_id'

    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Purchase Order',
        required=True,
        ondelete='cascade',
        index=True
    )

    user_id = fields.Many2one(
        'res.users',
        string='Rejected By',
        required=True,
        default=lambda self: self.env.user,
        index=True
    )

    rejection_reason = fields.Selection([
        ('over_budget', 'Over Budget'),
        ('unauthorized_vendor', 'Unauthorized Vendor'),
        ('incomplete_info', 'Incomplete Information'),
        ('duplicate_order', 'Duplicate Order'),
        ('policy_violation', 'Policy Violation'),
        ('pricing_issue', 'Pricing Issue'),
        ('other', 'Other'),
    ], string='Rejection Reason', required=True, index=True)

    rejection_notes = fields.Html(
        string='Rejection Details',
        required=True,
        help='Detailed explanation of why this purchase order was rejected'
    )

    rejection_date = fields.Datetime(
        string='Rejection Date',
        default=fields.Datetime.now,
        required=True
    )

    old_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_manager', 'Pending Manager Approval'),
        ('pending_senior_manager', 'Pending Senior Manager Approval'),
        ('pending_director', 'Pending Director Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Previous State', required=True)

    # Related fields for easy reporting
    po_partner_id = fields.Many2one(
        'res.partner',
        related='purchase_order_id.partner_id',
        string='Vendor',
        store=True
    )

    po_amount_total = fields.Monetary(
        related='purchase_order_id.amount_total',
        string='Total Amount',
        store=True
    )

    currency_id = fields.Many2one(
        related='purchase_order_id.currency_id',
        string='Currency'
    )