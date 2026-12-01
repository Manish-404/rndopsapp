"""
Indexes used by rndopsapp.rndopsapp.work_intelligence.

Safe to run again, for example after a new workflow is added:
	bench --site <site> execute rndopsapp.patchs.add_work_intelligence_indexes.execute
"""

import frappe

HISTORY_INDEXES = (
	("Workflow Action", ["completed_by", "status", "modified"], "work_intel_completed_by"),
	("Version", ["owner", "ref_doctype", "creation"], "work_intel_owner"),
	("Comment", ["comment_email", "comment_type", "creation"], "work_intel_comment_email"),
	("Staff Activity Log", ["user", "doctype_name", "timestamp"], "work_intel_user"),
)


def execute():
	for doctype, fields, index_name in HISTORY_INDEXES:
		frappe.db.add_index(doctype, fields, index_name)

	# Each form with an active workflow is counted and paged by its state field.
	for row in frappe.get_all(
		"Workflow", filters={"is_active": 1}, fields=["document_type", "workflow_state_field"]
	):
		doctype, field = row.document_type, row.workflow_state_field or "workflow_state"
		if frappe.db.table_exists(doctype) and frappe.db.has_column(doctype, field):
			frappe.db.add_index(doctype, [field, "modified", "docstatus"], "work_intel_state")
