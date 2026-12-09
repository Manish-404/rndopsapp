import frappe

OLD = "Personal Development Fund"
NEW = "Professional Development Fund"

TEXT_FIELDTYPES = ("Data", "Small Text", "Text", "Long Text", "Select")


def execute():
	"""Rename "Personal Development Fund" to "Professional Development Fund" in
	stored data: Loan Request's loan_account_type option, the titles of PDF
	projects (minted as "Personal Development Fund — <name>"), and every
	application field that caches a project title."""
	frappe.db.sql(
		"UPDATE `tabLoan Request` SET loan_account_type = %s WHERE loan_account_type = %s",
		(f"PDF ({NEW})", f"PDF ({OLD})"),
	)

	# Every title-like field on any DocType of this app: values only ever start
	# with the old name (that's how PDF project titles are built), so the match
	# is anchored to the start rather than replacing it anywhere in free text.
	fields = frappe.get_all(
		"DocField",
		filters={
			"fieldname": ["like", "%title%"],
			"fieldtype": ["in", TEXT_FIELDTYPES],
			"parenttype": "DocType",
		},
		fields=["parent", "fieldname"],
	)
	for f in fields:
		meta = frappe.get_meta(f.parent)
		if meta.issingle or getattr(meta, "is_virtual", 0) or meta.module != "Rndopsapp":
			continue
		if not frappe.db.table_exists(f.parent):
			continue
		frappe.db.sql(
			f"""UPDATE `tab{f.parent}`
			SET `{f.fieldname}` = CONCAT(%s, SUBSTRING(`{f.fieldname}`, %s))
			WHERE `{f.fieldname}` LIKE %s""",
			(NEW, len(OLD) + 1, f"{OLD}%"),
		)
	frappe.db.commit()
