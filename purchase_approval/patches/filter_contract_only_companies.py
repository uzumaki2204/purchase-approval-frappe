"""Apply Company picker filters to already installed Purchase Approval metadata."""

import frappe

from purchase_approval.install import COMPANY_LINK_FILTERS, COMPANY_OPTIONS_FILTERED, COMPANY_OPTIONS_SOURCE, metadata


def execute():
    payload = metadata()
    for values in payload["doctypes"]:
        name = values["name"]
        for field in values.get("fields", []):
            if field.get("fieldtype") != "Link" or field.get("options") != "Company":
                continue
            field_name = frappe.db.get_value("DocField", {"parent": name, "fieldname": field["fieldname"]}, "name")
            if field_name:
                frappe.db.set_value("DocField", field_name, "link_filters", COMPANY_LINK_FILTERS, update_modified=False)
        frappe.clear_cache(doctype=name)

    for values in payload["server_scripts"]:
        name = values["name"]
        if not frappe.db.exists("Server Script", name):
            continue
        current = frappe.db.get_value("Server Script", name, "script")
        updated = current.replace(COMPANY_OPTIONS_SOURCE, COMPANY_OPTIONS_FILTERED)
        if updated != current:
            frappe.db.set_value("Server Script", name, "script", updated, update_modified=False)
    frappe.clear_cache()
