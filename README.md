# PO Approval Workflow | Odoo 17

## 📌 Overview
The **PO Approval Workflow** module extends Odoo 17’s **Purchase Order** process by introducing a structured, role-based approval flow.  
It ensures that purchase orders follow a controlled lifecycle with **approval permissions**, **rejection reasons**, and a **complete approval history** for auditing purposes.

This module demonstrates advanced Odoo development concepts such as workflow customization, access rights, record rules, wizards, and model inheritance.

---

## 🚀 Key Features

### ✅ Purchase Order Approval Flow
- Adds custom approval states to the **Purchase Order** model
- Approval actions are triggered via **action buttons**
- State transitions are fully controlled and validated

### 🔐 Role-Based Access Control
- Only authorized user groups can:
  - Approve Purchase Orders
  - Reject Purchase Orders
- Implemented using:
  - `ir.model.access.csv`
  - XML security rules

### ❌ Rejection Workflow (Wizard-Based)
- Dedicated **rejection wizard** to:
  - Capture rejection reason
  - Prevent rejection without justification
- Improves data integrity and business accountability

### 🕓 Approval History Tracking
- Every approval or rejection action is logged
- Stores:
  - Action type (Approved / Rejected)
  - User who performed the action
  - Date & time
- Enables full **audit trail** for Purchase Orders

### 🧩 Clean Modular Design
- Extends Odoo’s native `purchase.order` model
- Keeps logic separated into:
  - Business logic (models)
  - UI logic (views)
  - Transient logic (wizards)

---

## 🗂️ Module Structure

po_approval_workflow/

├── models/

│ ├── purchase_order.py

│ ├── po_approval_history.py

│ └── po_rejection.py

├── wizard/

│ └── po_rejection_wizard.py

├── views/

│ ├── purchase_order_views.xml

│ ├── po_approval_history_views.xml

│ ├── po_rejection_views.xml

│ └── po_rejection_wizard_views.xml

├── security/

│ ├── ir.model.access.csv

│ └── po_approval_security.xml

├── manifest.py

└── init.py

---

## 🧠 Technical Highlights
- Odoo 17 compatible
- Python ORM model inheritance
- State machine implementation
- Wizard (`TransientModel`) usage
- XML-based UI customization
- Secure approval logic using access rights & groups
- Audit-ready design

---

## 🎯 Use Cases
- Companies requiring approval control over purchase spending
- Demonstration project for:
  - Odoo backend development
  - Workflow & security design
  - Enterprise business logic implementation

---

## ⚙️ Installation
1. Copy the module into your `custom_addons` directory  
2. Restart Odoo server  
3. Activate **Developer Mode**  
4. Update Apps List  
5. Install **Purchase Order Approval Workflow**

---

## 👨‍💻 Author
**Ahmed Essam Khalifa**  
Faculty of Computers and Artificial Intelligence – Cairo University

🔗 GitHub: https://github.com/AhmedEssammm  
🔗 LinkedIn: https://www.linkedin.com/in/ahmed-essam-khalifa
