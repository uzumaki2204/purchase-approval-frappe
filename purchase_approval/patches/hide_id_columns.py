"""Apply title_field and list view defaults to existing Purchase Approval DocTypes."""

import frappe


TITLE_FIELDS = {
    "PA Purchase Request": "purpose",
    "PA Approval Instance": "request",
    "PA Approval History": "request",
    "PA Notification Outbox": "request",
    "PA Outlook Approval Token": "request",
    "PA Gmail Approval Token": "request",
    "PA Translation": "message_key",
}
SUPPLIER_LIST_FIELDS = {"supplier_code", "supplier_name", "is_active"}


def execute():
    changed_any = False
    for doctype, title_field in TITLE_FIELDS.items():
        if not frappe.db.exists("DocType", doctype):
            continue
        doc = frappe.get_doc("DocType", doctype)
        if not doc.title_field and any(row.fieldname == title_field for row in doc.fields):
            doc.title_field = title_field
            doc.save(ignore_permissions=True)
            changed_any = True

    if frappe.db.exists("DocType", "PA Supplier"):
        supplier = frappe.get_doc("DocType", "PA Supplier")
        changed = False
        for row in supplier.fields:
            if row.fieldname in SUPPLIER_LIST_FIELDS and not row.in_list_view:
                row.in_list_view = 1
                changed = True
        if changed:
            supplier.save(ignore_permissions=True)
            changed_any = True

    if changed_any:
        frappe.clear_cache()
