(() => {
	const DOCTYPES_TO_HIDE_ID = [
		"PA Approval History",
		"PA Approval Instance",
		"PA Approval Workflow",
		"PA Gmail Approval Token",
		"PA Notification Outbox",
		"PA Outlook Approval Token",
		"PA Purchase Request",
		"PA Supplier",
		"PA Translation",
		"PA Unit",
	];

	frappe.listview_settings = frappe.listview_settings || {};
	for (const doctype of DOCTYPES_TO_HIDE_ID) {
		const current = frappe.listview_settings[doctype] || {};
		if (current.hide_name_column === undefined) {
			frappe.listview_settings[doctype] = { ...current, hide_name_column: true };
		}
	}
})();
