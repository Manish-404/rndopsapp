import frappe

PI_STATE = "Pending PI Approval"
STAFF_STATE = "Pending Staff Approval"
PI_ROLE = "Permanent Employee"

IS_COPI = 'doc.applied_as == "Co-PI"'
NOT_COPI = 'doc.applied_as != "Co-PI"'
# For Frappe's own workflow endpoint; perform_loan_request_action checks it as well.
IS_PROJECT_PI = "doc.project_pi == frappe.session.user"


def execute():
	"""
	Route a Co-PI's Loan Request through the project's PI:

	Draft --Submit--> Pending PI Approval --Forward--> Pending Staff Approval
	                                      --Put Back--> Draft
	                                      --Reject---> Rejected

	Edits the active workflow in place, so stages changed on a server are kept. The PI's
	own loans still go from Draft straight to staff.
	"""
	name = frappe.db.get_value("Workflow", {"document_type": "Loan Request", "is_active": 1}, "name")
	if not name:
		return

	workflow = frappe.get_doc("Workflow", name)
	# The state may already be listed without any transition leading to it, so it is the
	# transitions that tell whether this has been done.
	existing = {(t.state, t.action, t.next_state) for t in workflow.transitions}
	if ("Draft", "Submit", PI_STATE) in existing:
		return

	if not frappe.db.exists("Workflow State", PI_STATE):
		frappe.get_doc({"doctype": "Workflow State", "workflow_state_name": PI_STATE}).insert(
			ignore_permissions=True
		)
	for action in ("Submit", "Forward", "Put Back", "Reject"):
		if not frappe.db.exists("Workflow Action Master", action):
			frappe.get_doc({"doctype": "Workflow Action Master", "workflow_action_name": action}).insert(
				ignore_permissions=True
			)

	for t in workflow.transitions:
		if t.state == "Draft" and t.action == "Submit":
			t.condition = f"({t.condition}) and {NOT_COPI}" if t.condition else NOT_COPI

	pi_state = next((s for s in workflow.states if s.state == PI_STATE), None)
	if not pi_state:
		pi_state = workflow.append("states", {"state": PI_STATE, "allow_edit": PI_ROLE})
	# Not submitted yet: Frappe refuses a transition back to Draft from a submitted state.
	pi_state.doc_status = "0"
	for state, action, next_state, condition in (
		("Draft", "Submit", PI_STATE, IS_COPI),
		(PI_STATE, "Forward", STAFF_STATE, IS_PROJECT_PI),
		(PI_STATE, "Put Back", "Draft", IS_PROJECT_PI),
		(PI_STATE, "Reject", "Rejected", IS_PROJECT_PI),
	):
		if (state, action, next_state) in existing:
			continue
		workflow.append("transitions", {
			"state": state,
			"action": action,
			"next_state": next_state,
			"allowed": PI_ROLE,
			"allow_self_approval": 1,
			"condition": condition,
		})
	workflow.save(ignore_permissions=True)
