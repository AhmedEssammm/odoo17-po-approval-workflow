{
    'name': 'Purchase Order Approval Workflow',
    'version': '17.0.1.0.0',
    'category': 'Purchases',
    'summary': 'Advanced approval workflow for purchase orders with history tracking',
    'description': """
        Purchase Order Approval Workflow
        =================================
        * Multi-level approval system for purchase orders
        * Comprehensive history tracking for all state changes
        * Rejection management with detailed reasons and classifications
        * Role-based access control using security groups
        * Wizard interface for rejection process
    """,
    'author': 'Ahmed Essam Khalifa',
    'website': 'https://github.com/AhmedEssammm',
    'depends': ['purchase', 'mail'],
    'data': [
        'security/po_approval_security.xml',
        'security/ir.model.access.csv',
        'views/purchase_order_views.xml',
        'views/po_approval_history_views.xml',
        'views/po_rejection_views.xml',
        'views/po_rejection_wizard_views.xml',
    ],
    'installable': True,
    'application': True,
}