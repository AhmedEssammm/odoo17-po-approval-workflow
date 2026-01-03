from odoo import models, fields, _
from odoo.exceptions import UserError


class PoRejectionWizard(models.TransientModel):
    _name = 'po.rejection.wizard'
    _description = 'Purchase Order Rejection Wizard'

    purchase_order_id = fields.Many2one(
        'purchase.order',
        string='Purchase Order',
        required=True,
        readonly=True
    )

    old_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_manager', 'Pending Manager Approval'),
        ('pending_senior_manager', 'Pending Senior Manager Approval'),
        ('pending_director', 'Pending Director Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Current State', required=True, readonly=True)

    rejection_reason = fields.Selection([
        ('over_budget', 'Over Budget'),
        ('unauthorized_vendor', 'Unauthorized Vendor'),
        ('incomplete_info', 'Incomplete Information'),
        ('duplicate_order', 'Duplicate Order'),
        ('policy_violation', 'Policy Violation'),
        ('pricing_issue', 'Pricing Issue'),
        ('other', 'Other'),
    ], string='Rejection Reason')

    rejection_notes = fields.Html(
        string='Rejection Details',
        help='Please provide a detailed explanation of why this purchase order is being rejected'
    )

    def action_confirm_rejection(self):
        """Confirm rejection and create rejection record"""
        self.ensure_one()

        if not self.purchase_order_id:
            raise UserError(_('Purchase order not found.'))

        # Required fields validation
        if not self.rejection_reason:
            raise UserError(_('Rejection reason is required.'))

        if not self.rejection_notes:
            raise UserError(_('Rejection notes are required.'))

        # Create rejection record
        rejection = self.env['po.rejection'].create({
            'purchase_order_id': self.purchase_order_id.id,
            'user_id': self.env.user.id,
            'rejection_reason': self.rejection_reason,
            'rejection_notes': self.rejection_notes,
            'old_state': self.old_state,
        })

        # Update purchase order state
        old_state = self.purchase_order_id.approval_state
        self.purchase_order_id.approval_state = 'rejected'

        # Create approval history
        self.purchase_order_id._create_approval_history(
            old_state,
            'rejected',
            f'Rejected - {dict(self._fields["rejection_reason"].selection)[self.rejection_reason]}'
        )

        return {'type': 'ir.actions.act_window_close'}

    def action_cancel(self):
        """Cancel the wizard"""
        return {'type': 'ir.actions.act_window_close'}