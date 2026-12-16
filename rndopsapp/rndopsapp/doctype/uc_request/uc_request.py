# Copyright (c) 2025, rndops and contributors
# For license information, please see license.txt

import base64
import json

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt, getdate, now_datetime
from rndopsapp.rndopsapp.role_delegation.context import guarded_action

DOCTYPE = "UC Request"
STAFF_ROLE = "staff, RnD"

STATE_PI_VERIFICATION = "Pending PI Verification"
# With the Registrar / Dean (or the CA and signatories, for an Audited UC)
# offline; Staff uploads the signed copy when it comes back.
OFFLINE_STATES = (
	"Pending Registrar & Dean Signature (Offline)",
	"Pending CA Audit & Signatures (Offline)",
)

ACTION_VERIFY_PRINT = "Verify & Print"
# Staff review -> PI: blocked until every chosen document is verified (M3)
ACTION_FORWARD_TO_PI = "Forward to PI for Verification"
# Printing the UC and sending it out for offline signatures
DISPATCH_ACTIONS = ("Print & Send to Registrar", "Print & Send for CA Audit")
ACTION_NOTIFY_COMPLETE = "Send Notification & Complete"
# Signed copy is back (uploaded); Staff still has to notify the applicant
STATE_SEND_NOTIFICATION = "Pending Send Notification"
# Offline -> Pending Send Notification. Applied by attach_registrar_signed_uc
# when the signed copy is uploaded, so it is never offered as a button.
ACTION_SIGNED_COPY_RECEIVED = "Signed Copy Received"

# Project Registration field -> UC Request field. Filled server-side on every
# save so the project block can never be edited from the form.
PROJECT_FIELD_MAP = {
	"project_no": "project_no",
	"project_title": "project_title",
	"principal_investigator_name": "principal_investigator_name",
	"pi_webmail": "pi_webmail",
	"implementation_department": "implementation_department",
	"funding_agen": "funding_agency",
	"funding_agency_schemes": "funding_agency_scheme",
	"prj_start_date": "prj_start_date",
	"prj_end_date": "prj_end_date",
}

# Prefilled from the project's Fund Sanction (see get_project_sanctions) but
# editable by the applicant.
SANCTION_FIELDS = ("fund_sanction", "sanctioned_letter_no", "sanctioned_letter_date", "total_sanction_amount")

# The period the UC covers (see UCRequest._validate_period)
PERIOD_FIELDS = ("uc_period_kind", "uc_period_from", "uc_period_to")


class UCRequest(Document):
	def validate(self):
		self.fill_project_details()
		self._validate_period()

	def _validate_period(self):
		"""The period the UC covers (uc_period_kind / _from / _to). Same rules as the form."""
		kind = self.uc_period_kind
		if kind == "Since inception" and self.prj_start_date:
			self.uc_period_from = self.prj_start_date
		if kind == "Financial year" and self.uc_period_from:
			start = getdate(self.uc_period_from)
			if (start.month, start.day) != (4, 1) or getdate(self.uc_period_to or start) != getdate(f"{start.year + 1}-03-31"):
				frappe.throw(_("A financial year period must run from 1 April to 31 March."))
		if self.uc_period_from and self.uc_period_to and getdate(self.uc_period_from) > getdate(self.uc_period_to):
			frappe.throw(_("The UC period cannot end before it starts."))
		if self.prj_start_date and self.uc_period_to and getdate(self.uc_period_to) < getdate(self.prj_start_date):
			frappe.throw(_("The UC period ends before the project started."))

	def fill_project_details(self):
		if not self.project_id:
			return
		project = frappe.db.get_value(
			"Project Registration", self.project_id, [*PROJECT_FIELD_MAP, "pi_userid"], as_dict=True
		)
		if not project:
			frappe.throw(_("Project {0} not found.").format(self.project_id))

		for src, dst in PROJECT_FIELD_MAP.items():
			self.set(dst, project.get(src))
		# Some projects carry only pi_userid
		self.pi_webmail = self.pi_webmail or project.pi_userid
		self.funding_agency_name = (
			frappe.db.get_value("fundingagency_", self.funding_agency, "funding_agency_name")
			if self.funding_agency
			else None
		)


def _is_system_manager():
	return "System Manager" in frappe.get_roles(frappe.session.user)


def _is_pi(doc):
	user = (frappe.session.user or "").lower()
	return user in {(doc.get("pi_webmail") or "").lower(), (doc.get("owner") or "").lower()}


def _upload_attachment(doc, file_dict):
	"""Upload a base64 file dict from the frontend to
	Project_Registration/{project_no}/UC/{docname}/{filename}; returns the URL.
	Before the first save there is no docname yet, so a random folder is used."""
	from rndopsapp.minio import get_rnd_file_service

	file_name = file_dict.get("file_name") or "attachment"
	file_data = file_dict.get("file_data") or ""
	if "," in file_data:
		file_data = file_data.split(",", 1)[1]
	content = base64.b64decode(file_data)

	file_service = get_rnd_file_service()
	folder = doc.name if doc.get("name") and not doc.is_new() else frappe.generate_hash(length=10)
	path = f"Project_Registration/{doc.get('project_no') or 'unknown'}/UC/{folder}/{file_name}"
	file_service.storage.upload(path, content, file_service._mime(file_name))
	return f"/prod-rnd-files/{path}"


def get_project_sanctions(project_id):
	"""Submitted Fund Sanctions of a project, newest first. Falls back to the
	sanction fields on the Project Registration itself when it has none."""
	sanctions = frappe.get_all(
		"Fund Sanction",
		filters={"project_proposal": project_id, "docstatus": 1},
		fields=[
			"name",
			"sanctioned_letter_no",
			"sanctioned_letter_date",
			"total_sanctioned_amount",
			"sanction_workflow_status",
		],
		order_by="creation desc",
	)
	if sanctions:
		return sanctions
	project = frappe.db.get_value(
		"Project Registration",
		project_id,
		["sanctioned_letter_no", "sanctioned_letter_date", "total_sanctioned_amount"],
		as_dict=True,
	)
	if project and (project.sanctioned_letter_no or flt(project.total_sanctioned_amount)):
		return [{"name": None, **project}]
	return []


def _set_attachment_rows(doc, rows):
	"""Replace the uc_attachments table. A row's attachment may be an existing
	URL or a base64 file dict; rows without a file are dropped."""
	doc.set("uc_attachments", [])
	for row in rows or []:
		value = row.get("attachment")
		if isinstance(value, dict) and value.get("file_data"):
			value = _upload_attachment(doc, value)
		if not isinstance(value, str) or not value.strip():
			continue
		doc.append(
			"uc_attachments",
			{
				"document_type": row.get("document_type") or "Other",
				"description": row.get("description"),
				"attachment": value,
			},
		)


def _apply_attachments(doc, data, fieldnames):
	"""Set URL values as-is; upload base64 file dicts (doc must already have a name)."""
	for field in fieldnames:
		if field not in data:
			continue
		value = data.get(field)
		if isinstance(value, dict) and value.get("file_data"):
			frappe.db.set_value(DOCTYPE, doc.name, field, _upload_attachment(doc, value))
		elif isinstance(value, str) or value is None:
			frappe.db.set_value(DOCTYPE, doc.name, field, value or None)


def _get_workflow():
	name = frappe.db.get_value("Workflow", {"document_type": DOCTYPE, "is_active": 1}, "name")
	return frappe.get_doc("Workflow", name) if name else None


def _transition_applies(transition, doc):
	if not transition.condition:
		return True
	from frappe.model.workflow import get_workflow_safe_globals

	return bool(frappe.safe_eval(transition.condition, get_workflow_safe_globals(), {"doc": doc.as_dict()}))


def _allowed_transitions(doc):
	"""Transitions the current user may take from the document's current state,
	with conditions (Audited UC branch) evaluated."""
	workflow = _get_workflow()
	if not workflow:
		return []
	current_state = doc.get("workflow_state") or "Draft"
	user_roles = frappe.get_roles(frappe.session.user)
	is_sm = "System Manager" in user_roles

	# PI stages belong to this project's PI, not to every Permanent Employee
	if current_state in ("Draft", STATE_PI_VERIFICATION) and not is_sm and not _is_pi(doc):
		return []

	return [
		t
		for t in workflow.transitions
		if t.state == current_state and (is_sm or t.allowed in user_roles) and _transition_applies(t, doc)
	]


@frappe.whitelist()
def get_uc_request_fields(doc_name=None):
	meta = frappe.get_meta(DOCTYPE)
	fields = [
		{
			"fieldname": f.fieldname,
			"label": f.label,
			"fieldtype": f.fieldtype,
			"options": f.options,
			"mandatory": f.reqd,
			"hidden": f.hidden,
			"read_only": f.read_only,
			"description": f.description,
			"default": f.default,
			"fetch_from": f.fetch_from,
			"depends_on": f.depends_on,
		}
		for f in meta.get("fields")
	]

	prefill_data = {}
	if doc_name:
		doc_name = str(doc_name).strip('"').strip("'")
		if frappe.db.exists(DOCTYPE, doc_name):
			prefill_data = frappe.get_doc(DOCTYPE, doc_name).as_dict()

	return {"fields": fields, "prefill_data": prefill_data, "link_options": {}, "child_table_fields": {}}


@frappe.whitelist()
def get_project_details_for_uc(project):
	"""Project block for a new UC Request. Accepts the Project Registration
	name or its project_no."""
	name = (
		project
		if frappe.db.exists("Project Registration", project)
		else frappe.db.get_value("Project Registration", {"project_no": project}, "name")
	)
	if not name:
		return {"status": "error", "message": f"Project '{project}' not found."}
	doc = frappe.new_doc(DOCTYPE)
	doc.project_id = name
	doc.fill_project_details()
	fields = ["project_id", *PROJECT_FIELD_MAP.values(), "funding_agency_name"]
	data = {f: doc.get(f) for f in fields}

	sanctions = get_project_sanctions(name)
	if sanctions:
		latest = sanctions[0]
		data.update(
			fund_sanction=latest["name"],
			sanctioned_letter_no=latest.get("sanctioned_letter_no"),
			sanctioned_letter_date=latest.get("sanctioned_letter_date"),
			total_sanction_amount=flt(latest.get("total_sanctioned_amount")),
		)
	return {"status": "success", "data": data, "sanctions": sanctions}


@frappe.whitelist()
def save_uc_request(doc_data):
	try:
		data = json.loads(doc_data) if isinstance(doc_data, str) else doc_data

		doc_name = data.get("name")
		if doc_name:
			doc = frappe.get_doc(DOCTYPE, doc_name)
			if (doc.workflow_state or "Draft") != "Draft" or doc.docstatus != 0:
				return {"status": "info", "message": "Only a Draft UC Request can be edited."}
			if not _is_pi(doc) and not _is_system_manager():
				frappe.throw(_("Only the applicant can edit this UC Request."), frappe.PermissionError)
		else:
			doc = frappe.new_doc(DOCTYPE)
			doc.workflow_state = "Draft"

		for field in ("project_id", "pi_name", "uc_type", "uc_comment_if_any", *PERIOD_FIELDS, *SANCTION_FIELDS):
			if field in data and data[field] is not None:
				doc.set(field, data[field])
		doc.total_sanction_amount = flt(doc.total_sanction_amount)

		if "uc_attachments" in data:
			# project_no is needed for the upload path before the first save
			doc.fill_project_details()
			_set_attachment_rows(doc, data.get("uc_attachments"))

		if doc_name:
			doc.save(ignore_permissions=True)
		else:
			doc.insert(ignore_permissions=True)

		frappe.db.commit()
		return {"status": "success", "docname": doc.name}

	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "UC Request Save Error")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def submit_uc_request(docname):
	doc = frappe.get_doc(DOCTYPE, docname)
	current_state = doc.get("workflow_state") or "Draft"
	if current_state != "Draft":
		return {
			"status": "info",
			"message": f"UC Request '{docname}' is already in state '{current_state}'.",
			"docname": docname,
			"workflow_state": current_state,
		}
	if not doc.uc_type:
		return {"status": "error", "message": "Please select the UC Type before submitting."}
	if not (doc.uc_period_kind and doc.uc_period_from and doc.uc_period_to):
		return {"status": "error", "message": "Please select the UC period (from and to dates) before submitting."}
	return perform_uc_request_action(docname, "Submit")


@frappe.whitelist()
def get_uc_request_workflow_actions(docname):
	doc = frappe.get_doc(DOCTYPE, docname)
	return list(
		dict.fromkeys(t.action for t in _allowed_transitions(doc) if t.action != ACTION_SIGNED_COPY_RECEIVED)
	)


@frappe.whitelist()
@guarded_action("UC Request")
def perform_uc_request_action(docname, action):
	try:
		doc = frappe.get_doc(DOCTYPE, docname)
		current_state = doc.get("workflow_state") or "Draft"

		if action == ACTION_SIGNED_COPY_RECEIVED:
			frappe.throw(_("Upload the signed UC to move the request on."))
		transition = next((t for t in _allowed_transitions(doc) if t.action == action), None)
		if not transition:
			frappe.throw(
				_("No valid transition found for action '{0}' from state '{1}'.").format(action, current_state)
			)

		if action == ACTION_FORWARD_TO_PI:
			from rndopsapp.rndopsapp.uc_format_library import documents_block_forward

			reason = documents_block_forward(doc)
			if reason:
				frappe.throw(reason)

		next_state = transition.next_state
		updates = {"workflow_state": next_state}
		if action == ACTION_VERIFY_PRINT:
			updates.update(pi_verified_by=frappe.session.user, pi_verified_on=now_datetime())
		elif action in DISPATCH_ACTIONS:
			updates["hos_printed_on"] = now_datetime()
		elif action == ACTION_NOTIFY_COMPLETE:
			if not (doc.get("registrar_signed_uc") or "").strip():
				frappe.throw(_("Upload the signed UC that came back offline before notifying the applicant."))
			# Sent before the state change is committed, so a failed email
			# leaves the request where it is and Staff can try again
			updates.update(notification_sent_to=_notify_applicant(doc), notification_sent_on=now_datetime())

		state_doc = next((s for s in _get_workflow().states if s.state == next_state), None)
		if state_doc and int(state_doc.doc_status or 0) == 1 and doc.docstatus == 0:
			doc.update(updates)
			doc.flags.ignore_permissions = True
			doc.flags.ignore_workflow = True
			doc.submit()
		else:
			doc.db_set(updates, update_modified=True)

		frappe.db.commit()
		return {
			"status": "success",
			"message": f"Action '{action}' completed. New State: {next_state}",
			"docname": docname,
			"workflow_state": next_state,
			"next_actions": get_uc_request_workflow_actions(docname),
		}

	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "UC Request Action Error")
		return {"status": "error", "message": str(e)}


def _notify_applicant(doc):
	"""Email the applicant that the signed UC is back. One recipient only —
	the document owner — as with the Email Manager (email/workflow_monitor.py).
	Returns the address it was sent to."""
	from rndopsapp.rndopsapp.email.send_email import send_email_with_password

	owner = doc.owner
	if not owner or owner in ("Administrator", "Guest") or not frappe.db.get_value("User", owner, "enabled"):
		frappe.throw(_("The applicant ({0}) has no active user account to notify.").format(owner))

	applicant = frappe.db.get_value("User", owner, "full_name") or owner
	esc = frappe.utils.escape_html
	body = f"""
	<p>Dear {esc(applicant)},</p>
	<p>Your Utilization Certificate request <b>{esc(doc.name)}</b> has been signed and is complete.
	The signed copy is available on the UC Request in Pragati (ProRnD).</p>
	<table cellpadding="4" style="border-collapse:collapse;">
		<tr><td><b>Project No.</b></td><td>{esc(doc.project_no or "-")}</td></tr>
		<tr><td><b>Project Title</b></td><td>{esc(doc.project_title or "-")}</td></tr>
		<tr><td><b>UC Type</b></td><td>{esc(doc.uc_type or "-")}</td></tr>
	</table>
	<p>Regards,<br>R&amp;D Section, IIT Guwahati</p>
	"""
	result = send_email_with_password(
		owner, f"[Pragati] UC Request {doc.name} — signed UC available", body, html=True
	)
	if result == "failed":
		frappe.throw(_("The notification email could not be sent. Please try again."))
	return owner


@frappe.whitelist()
def update_uc_request_staff_section(doc_data):
	"""R&D Staff attaches the prepared UC / remarks while the request is with them."""
	try:
		if STAFF_ROLE not in frappe.get_roles(frappe.session.user) and not _is_system_manager():
			frappe.throw(_("Not permitted"), frappe.PermissionError)
		data = json.loads(doc_data) if isinstance(doc_data, str) else doc_data
		doc = frappe.get_doc(DOCTYPE, data.get("name"))
		if not (doc.workflow_state or "").startswith("Pending Staff"):
			frappe.throw(_("R&D Office details can only be updated while the request is pending with Staff."))

		if "staff_remarks" in data:
			frappe.db.set_value(DOCTYPE, doc.name, "staff_remarks", data.get("staff_remarks") or None)
		_apply_attachments(doc, data, ("staff_prepared_uc",))
		frappe.db.commit()
		return {"status": "success", "docname": doc.name}
	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "UC Request Staff Update Error")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def attach_registrar_signed_uc(docname, file_url):
	"""Staff binds the signed UC that came back offline (an already-uploaded
	file URL) to registrar_signed_uc. The first upload moves the request from
	the offline state to Pending Send Notification; replacing the copy there
	is allowed."""
	if STAFF_ROLE not in frappe.get_roles(frappe.session.user) and not _is_system_manager():
		frappe.throw(_("Not permitted"), frappe.PermissionError)
	if not file_url:
		frappe.throw(_("file_url is required"))
	if not frappe.db.exists(DOCTYPE, docname):
		frappe.throw(_("Document not found"))
	doc = frappe.get_doc(DOCTYPE, docname)
	state = doc.get("workflow_state") or ""
	if state not in (*OFFLINE_STATES, STATE_SEND_NOTIFICATION):
		frappe.throw(_("The signed UC can only be attached while the request is out for offline signatures."))

	updates = {"registrar_signed_uc": file_url}
	if state in OFFLINE_STATES:
		transition = next(
			(t for t in _allowed_transitions(doc) if t.action == ACTION_SIGNED_COPY_RECEIVED), None
		)
		if not transition:
			frappe.throw(_("No valid transition found for action '{0}' from state '{1}'.").format(
				ACTION_SIGNED_COPY_RECEIVED, state
			))
		updates["workflow_state"] = transition.next_state

	doc.db_set(updates, update_modified=True)
	if "workflow_state" in updates:
		doc.add_comment(
			"Comment",
			f"[{ACTION_SIGNED_COPY_RECEIVED}] Signed UC uploaded. Pending notification to the applicant.",
		)
	frappe.db.commit()
	return {
		"status": "success",
		"docname": docname,
		"registrar_signed_uc": file_url,
		"workflow_state": updates.get("workflow_state", state),
	}


@frappe.whitelist()
def get_pending_registrar_uploads():
	"""UC Requests out for offline signatures, shaped for the Director-Signed
	PDF Upload page (registrar_signed_uc -> director_signed_pdf)."""
	docs = frappe.get_all(
		DOCTYPE,
		filters={"workflow_state": ["in", OFFLINE_STATES], "docstatus": 0},
		fields=[
			"name",
			"project_no",
			"project_title",
			"principal_investigator_name",
			"implementation_department",
			"uc_type",
			"registrar_signed_uc",
			"modified",
			"workflow_state",
		],
		order_by="modified desc",
	)
	for d in docs:
		d["director_signed_pdf"] = d.pop("registrar_signed_uc")
	return {"status": "success", "data": docs}
