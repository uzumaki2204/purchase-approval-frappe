"""Apply title_field, list view defaults, and sidebar page icons to Purchase Approval."""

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
PAGE_ICONS = {"purchase-approval": "shopping-bag"}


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

    for target_dt in ("Workspace Sidebar Item", "Sidebar Item"):
        if not frappe.db.exists("DocType", target_dt):
            continue
        for page_name, icon in PAGE_ICONS.items():
            for row in frappe.get_all(
                target_dt,
                filters={"link_type": "Page", "link_to": page_name},
                fields=["name", "icon"],
            ):
                if row.icon != icon:
                    frappe.db.set_value(target_dt, row.name, "icon", icon, update_modified=False)
                    changed_any = True

    if changed_any:
        frappe.clear_cache()
