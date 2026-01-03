from odoo import models, fields, api


class PoApprovalHistory(models.Model):
    _name = 'po.approval.history'
    _description = 'Purchase Order Approval History'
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
        string='User',
        required=True,
        default=lambda self: self.env.user,
        index=True
    )

    old_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_manager', 'Pending Manager Approval'),
        ('pending_senior_manager', 'Pending Senior Manager Approval'),
        ('pending_director', 'Pending Director Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Old State', required=True)

    new_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_manager', 'Pending Manager Approval'),
        ('pending_senior_manager', 'Pending Senior Manager Approval'),
        ('pending_director', 'Pending Director Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='New State', required=True)

    notes = fields.Text(string='Notes')

    change_date = fields.Datetime(
        string='Change Date',
        default=fields.Datetime.now,
        required=True
    )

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