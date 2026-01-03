from odoo import models, fields, api, _
from odoo.exceptions import UserError


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    approval_state = fields.Selection([
        ('draft', 'Draft'),
        ('pending_manager', 'Pending Manager Approval'),
        ('pending_senior_manager', 'Pending Senior Manager Approval'),
        ('pending_director', 'Pending Director Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ], string='Approval State', default='draft', tracking=True, copy=False)

    approval_history_ids = fields.One2many(
        'po.approval.history',
        'purchase_order_id',
        string='Approval History'
    )

    rejection_ids = fields.One2many(
        'po.rejection',
        'purchase_order_id',
        string='Rejections'
    )

    approval_history_count = fields.Integer(
        compute='_compute_approval_counts',
        string='History Count'
    )

    rejection_count = fields.Integer(
        compute='_compute_approval_counts',
        string='Rejection Count'
    )

    @api.depends('approval_history_ids', 'rejection_ids')
    def _compute_approval_counts(self):
        for record in self:
            record.approval_history_count = len(record.approval_history_ids)
            record.rejection_count = len(record.rejection_ids)

    def _create_approval_history(self, old_state, new_state, notes=''):
        """Create approval history record"""
        self.ensure_one()
        self.env['po.approval.history'].sudo().create({
            'purchase_order_id': self.id,
            'user_id': self.env.user.id,
            'old_state': old_state,
            'new_state': new_state,
            'notes': notes,
        })

    def action_submit_for_approval(self):
        """Submit purchase order for manager approval"""
        for order in self:
            if order.approval_state != 'draft':
                raise UserError(_('Only draft orders can be submitted for approval.'))

            old_state = order.approval_state
            order.approval_state = 'pending_manager'
            order._create_approval_history(old_state, 'pending_manager',
                                           'Purchase order submitted for manager approval')

        return True

    def action_manager_approve(self):
        """Manager approves the purchase order"""
        self._check_approval_access('group_po_approval_manager')

        for order in self:
            if order.approval_state != 'pending_manager':
                raise UserError(_('This order is not pending manager approval.'))

            old_state = order.approval_state

            # All orders go to senior manager after manager approval
            order.approval_state = 'pending_senior_manager'
            notes = 'Approved by manager, forwarded to senior manager'

            order._create_approval_history(old_state, order.approval_state, notes)

        return True

    def action_senior_manager_approve(self):
        """Senior Manager approves the purchase order"""
        self._check_approval_access('group_po_approval_senior_manager')

        for order in self:
            if order.approval_state != 'pending_senior_manager':
                raise UserError(_('This order is not pending senior manager approval.'))

            old_state = order.approval_state

            # Check if amount requires director approval
            if order.amount_total > 50000:  # Configure threshold as needed
                order.approval_state = 'pending_director'
                notes = 'Approved by senior manager, forwarded to director (amount > $50,000)'
            else:
                order.approval_state = 'approved'
                notes = 'Approved by senior manager - order complete'

            order._create_approval_history(old_state, order.approval_state, notes)

        return True

    def action_director_approve(self):
        """Director approves the purchase order"""
        self._check_approval_access('group_po_approval_director')

        for order in self:
            if order.approval_state != 'pending_director':
                raise UserError(_('This order is not pending director approval.'))

            old_state = order.approval_state
            order.approval_state = 'approved'
            order._create_approval_history(old_state, 'approved',
                                           'Approved by director')

        return True

    def action_reject(self):
        """Open wizard to reject purchase order with reason"""
        self.ensure_one()
        self._check_approval_access('group_po_approval_manager')

        return {
            'name': _('Reject Purchase Order'),
            'type': 'ir.actions.act_window',
            'res_model': 'po.rejection.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context': {
                'default_purchase_order_id': self.id,
                'default_old_state': self.approval_state,
            }
        }

    def action_reset_to_draft(self):
        """Reset to draft state"""
        self._check_approval_access('group_po_approval_manager')

        for order in self:
            old_state = order.approval_state
            order.approval_state = 'draft'
            order._create_approval_history(old_state, 'draft',
                                           'Reset to draft')

        return True

    def _check_approval_access(self, group_xml_id):
        """Check if user has required group access"""
        if not self.env.user.has_group(f'po_approval_workflow.{group_xml_id}'):
            raise UserError(_('You do not have permission to perform this action.'))

    def action_view_approval_history(self):
        """Open approval history view"""
        self.ensure_one()
        return {
            'name': _('Approval History'),
            'type': 'ir.actions.act_window',
            'res_model': 'po.approval.history',
            'view_mode': 'tree,form',
            'domain': [('purchase_order_id', '=', self.id)],
            'context': {'default_purchase_order_id': self.id}
        }

    def action_view_rejections(self):
        """Open rejections view"""
        self.ensure_one()
        return {
            'name': _('Rejections'),
            'type': 'ir.actions.act_window',
            'res_model': 'po.rejection',
            'view_mode': 'tree,form',
            'domain': [('purchase_order_id', '=', self.id)],
            'context': {'default_purchase_order_id': self.id}
        }