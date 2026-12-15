"""
Patch: Add a 'Completed' step after 'Approved' in the Project Staff Extension workflow.

    Approved --[Print Ext.Order, staff, RnD]--> Completed

Both are submitted states (doc_status 1). The transition is applied by
save_extension_order on the first print of the extension order, which looks it up
by state/next_state (see _order_print_action). Only the workflow document changes.

Run via:
    bench --site <site> execute rndopsapp.patchs.add_staff_extension_completed_state.execute
"""

import frappe

DOCTYPE = "Project Staff Extension"
FROM_STATE = "Approved"
STATE_NAME = "Completed"
ACTION = "Print Ext.Order"
ROLE = "staff, RnD"


def execute():
	wf_name = frappe.db.get_value("Workflow", {"document_type": DOCTYPE, "is_active": 1}, "name")
	if not wf_name:
		print(f"No active workflow found for '{DOCTYPE}'. Skipping patch.")
		return

	wf = frappe.get_doc("Workflow", wf_name)
	if FROM_STATE not in [s.state for s in wf.states]:
		print(f"State '{FROM_STATE}' not found in workflow '{wf_name}'. Skipping patch.")
		return

	if not frappe.db.exists("Workflow State", STATE_NAME):
		frappe.get_doc({"doctype": "Workflow State", "workflow_state_name": STATE_NAME}).insert(
			ignore_permissions=True
		)
	if not frappe.db.exists("Workflow Action Master", ACTION):
		frappe.get_doc({"doctype": "Workflow Action Master", "workflow_action_name": ACTION}).insert(
			ignore_permissions=True
		)

	changed = False
	if STATE_NAME not in [s.state for s in wf.states]:
		wf.append("states", {"state": STATE_NAME, "doc_status": "1", "allow_edit": ROLE})
		changed = True

	if not any(t.state == FROM_STATE and t.next_state == STATE_NAME for t in wf.transitions):
		wf.append("transitions", {
			"state": FROM_STATE,
			"action": ACTION,
			"next_state": STATE_NAME,
			"allowed": ROLE,
			"allow_self_approval": 1,
		})
		changed = True

	if not changed:
		print(f"'{STATE_NAME}' already configured in workflow '{wf_name}'. Skipping.")
		return

	wf.save(ignore_permissions=True)
	frappe.db.commit()
	print(f"Added '{STATE_NAME}' after '{FROM_STATE}' in workflow '{wf_name}'.")
