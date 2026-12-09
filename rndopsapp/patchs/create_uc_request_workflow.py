import frappe

WORKFLOW_NAME = "uc_request_workflow"

PI = "Permanent Employee"
STAFF = "staff, RnD"
HOS = "Hos, RnD (Head of Section, RnD)"
DEAN = "Dean, RnD"

AUDITED = 'doc.uc_type == "Audited UC"'
NOT_AUDITED = 'doc.uc_type != "Audited UC"'

STATE_REGISTRAR_DEAN_OFFLINE = "Pending Registrar & Dean Signature (Offline)"
STATE_CA_DISPATCH = "Pending CA Audit Dispatch"
STATE_CA_OFFLINE = "Pending CA Audit & Signatures (Offline)"
STATE_SEND_NOTIFICATION = "Pending Send Notification"

# Applied by uploading the signed copy (attach_registrar_signed_uc), never
# offered as a button.
ACTION_SIGNED_COPY_RECEIVED = "Signed Copy Received"

# (state, doc_status, allow_edit)
STATES = [
	("Draft", "0", PI),
	("Pending Staff Review", "0", STAFF),
	("Pending PI Verification", "0", PI),
	("Pending Staff Approval", "0", STAFF),
	("Pending HoS Approval", "0", HOS),
	# Audited UC only
	("Pending Dean Approval", "0", DEAN),
	("Pending CA Audit Dispatch", "0", STAFF),
	# Offline: the printed UC is with the CA / Registrar / HoS / Dean. Staff
	# uploads the signed copy when it comes back and notifies the applicant.
	(STATE_CA_OFFLINE, "0", STAFF),
	# Revised / Intermediate / Final UC: HoS sends it to the Registrar, then
	# it goes to the Dean — both offline.
	(STATE_REGISTRAR_DEAN_OFFLINE, "0", STAFF),
	# Signed copy uploaded: Staff notifies the applicant to complete
	(STATE_SEND_NOTIFICATION, "0", STAFF),
	("Completed", "1", STAFF),
	("Rejected", "0", STAFF),
]

# (state, action, next_state, allowed, condition)
TRANSITIONS = [
	("Draft", "Submit", "Pending Staff Review", PI, None),
	("Pending Staff Review", "Forward to PI for Verification", "Pending PI Verification", STAFF, None),
	("Pending Staff Review", "Reject", "Rejected", STAFF, None),
	("Pending PI Verification", "Verify & Print", "Pending Staff Approval", PI, None),
	("Pending Staff Approval", "Forward", "Pending HoS Approval", STAFF, None),
	("Pending Staff Approval", "Reject", "Rejected", STAFF, None),
	("Pending HoS Approval", "Print & Send to Registrar", STATE_REGISTRAR_DEAN_OFFLINE, HOS, NOT_AUDITED),
	("Pending HoS Approval", "Forward", "Pending Dean Approval", HOS, AUDITED),
	("Pending HoS Approval", "Reject", "Rejected", HOS, None),
	("Pending Dean Approval", "Approve", STATE_CA_DISPATCH, DEAN, None),
	("Pending Dean Approval", "Reject", "Rejected", DEAN, None),
	("Pending CA Audit Dispatch", "Print & Send for CA Audit", STATE_CA_OFFLINE, STAFF, None),
	(STATE_CA_OFFLINE, ACTION_SIGNED_COPY_RECEIVED, STATE_SEND_NOTIFICATION, STAFF, None),
	(STATE_CA_OFFLINE, "Reject", "Rejected", STAFF, None),
	(STATE_REGISTRAR_DEAN_OFFLINE, ACTION_SIGNED_COPY_RECEIVED, STATE_SEND_NOTIFICATION, STAFF, None),
	(STATE_REGISTRAR_DEAN_OFFLINE, "Reject", "Rejected", STAFF, None),
	# Gated in perform_uc_request_action on the signed copy being uploaded
	(STATE_SEND_NOTIFICATION, "Send Notification & Complete", "Completed", STAFF, None),
	(STATE_SEND_NOTIFICATION, "Reject", "Rejected", STAFF, None),
]


def execute():
	"""Create the UC Request workflow. Common start:
	PI -> Staff -> PI (Verify & Print) -> Staff -> HoS, then

	Audited UC:  HoS -> Dean -> Staff sends it for CA audit and the
	             Registrar / HoS / Dean signatures (offline)
	Other UCs:   HoS sends it to the Registrar, then the Dean (offline)

	When the signed copy comes back Staff uploads it, which moves the request
	to Pending Send Notification; Staff then notifies the applicant (Send
	Notification & Complete). Put Back is handled by the
	generic put_back_action module.
	"""
	if not frappe.db.exists("DocType", "UC Request"):
		return

	for action in {t[1] for t in TRANSITIONS}:
		if not frappe.db.exists("Workflow Action Master", action):
			frappe.get_doc({"doctype": "Workflow Action Master", "workflow_action_name": action}).insert(
				ignore_permissions=True
			)

	for state, _doc_status, _role in STATES:
		if not frappe.db.exists("Workflow State", state):
			frappe.get_doc({"doctype": "Workflow State", "workflow_state_name": state}).insert(
				ignore_permissions=True
			)

	if frappe.db.exists("Workflow", WORKFLOW_NAME):
		frappe.delete_doc("Workflow", WORKFLOW_NAME, ignore_permissions=True)

	frappe.get_doc(
		{
			"doctype": "Workflow",
			"workflow_name": WORKFLOW_NAME,
			"document_type": "UC Request",
			"workflow_state_field": "workflow_state",
			"is_active": 1,
			"send_email_alert": 0,
			"override_status": 1,
			"states": [{"state": s, "doc_status": ds, "allow_edit": r} for s, ds, r in STATES],
			"transitions": [
				{
					"state": s,
					"action": a,
					"next_state": n,
					"allowed": r,
					"allow_self_approval": 1,
					"condition": c,
				}
				for s, a, n, r, c in TRANSITIONS
			],
		}
	).insert(ignore_permissions=True)

	_add_to_pending_task_registry()
	frappe.db.commit()


def _add_to_pending_task_registry():
	for page in ("pending-task",):
		if not frappe.db.exists("Module Registry", page):
			continue
		registry = frappe.get_doc("Module Registry", page)
		if any(row.doctype_name == "UC Request" for row in registry.doctype_name):
			continue
		registry.append("doctype_name", {"doctype_name": "UC Request", "mod_vis": 1})
		registry.save(ignore_permissions=True)
