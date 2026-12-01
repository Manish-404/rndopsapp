# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

import json
import re

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.model.workflow import apply_workflow, get_transitions, get_workflow
from frappe.utils import cstr, flt
from frappe.utils.file_manager import save_file

DOCTYPE = "Vendor Payment"
ITEMS_TABLE = "table_icoa"            # Particulars of Items VP
COMMITTEE_TABLE = "committee_members"  # committee_members_VP
APPROVAL_ATTACH = "upload_approval_for_the_procurement_upload_pdf"
MIN_COMMITTEE_MEMBERS = 3
# A purchase committee is needed only when the total is above this amount (₹2 lakh).
COMMITTEE_THRESHOLD = 200000
# Committee members are picked from the users of this employee class.
PERMANENT_EMPLOYEE_CLASS = "P - Permanent Employee"

IFSC_RE = re.compile(r"^[A-Z]{4}0[A-Z0-9]{6}$")
GST_RE = re.compile(r"^[0-9]{2}[A-Z0-9]{10}[0-9A-Z]Z[0-9A-Z]$")

# Parent fields the frontend may write. Tables and attachments are handled separately.
SIMPLE_FIELDS = [
	"webmail_id",
	"department",
	"designation",
	"acc_holder_name",
	"bank_name",
	"bank_acc_number",
	"ifsc_code",
	"project_number",
	"project_name",
	"account_head",
	"date",
	"invoice_bill_no",
	"name_of_vendor",
	"gst_no",
	"dec1",
	"dec2",
	"dec3",
	"dec4",
]
CHECK_FIELDS = {"dec1", "dec2", "dec3", "dec4"}
LIST_FIELDS = [
	"name",
	"project_number",
	"project_name",
	"account_head",
	"name_of_vendor",
	"invoice_bill_no",
	"date",
	"total_amt",
	"workflow_state",
	"docstatus",
	"creation",
	"modified",
]
ITEM_FIELDS = ["date", "vendor_name", "particulars", "amount", "attach"]
COMMITTEE_FIELDS = ["webmail_id", "name1", "designation"]


class VendorPayment(Document):
	def validate(self):
		# Format checks only — a draft may be saved half-filled; completeness is
		# enforced by validate_for_submission when the form leaves Draft.
		if self.ifsc_code:
			self.ifsc_code = self.ifsc_code.strip().upper()
			if not IFSC_RE.match(self.ifsc_code):
				frappe.throw(_("Invalid IFSC Code '{0}'. Expected format: ABCD0123456.").format(self.ifsc_code))

		if self.gst_no:
			self.gst_no = self.gst_no.strip().upper()
			if not GST_RE.match(self.gst_no):
				frappe.throw(_("Invalid GST No. '{0}'.").format(self.gst_no))

		if self.bank_acc_number:
			self.bank_acc_number = self.bank_acc_number.strip()
			if not self.bank_acc_number.isdigit():
				frappe.throw(_("Bank Account Number must contain digits only."))

		total = 0
		for row in self.get(ITEMS_TABLE) or []:
			if cstr(row.amount).strip():
				amount = _parse_amount(row.amount)
				if amount is None or amount <= 0:
					frappe.throw(_("Row {0}: Amount '{1}' must be a positive number.").format(row.idx, row.amount))
				total += amount
		# Server-computed from the items; never taken from client input.
		self.total_amt = "{0:.2f}".format(total)
		# Up to the threshold no committee is needed, so drop any rows left from a larger total.
		if total <= COMMITTEE_THRESHOLD:
			self.set(COMMITTEE_TABLE, [])

		emails = [cstr(m.webmail_id).strip().lower() for m in self.get(COMMITTEE_TABLE) or [] if m.webmail_id]
		if len(emails) != len(set(emails)):
			frappe.throw(_("The same committee member is listed more than once."))
		if emails:
			allowed = {u.lower() for u in _permanent_employee_users()}
			outside = [m.webmail_id for m in self.get(COMMITTEE_TABLE) or []
				if m.webmail_id and cstr(m.webmail_id).strip().lower() not in allowed]
			if outside:
				frappe.throw(_("Committee members must be permanent employees: {0}").format(", ".join(outside)))

	def before_submit(self):
		# Submission happens on the Dean's Approve (Approved has doc_status 1).
		self.validate_for_submission()

	def validate_for_submission(self):
		"""Completeness checks, run when the applicant submits the draft into the workflow."""
		required = {
			"webmail_id": _("Webmail Id"),
			"acc_holder_name": _("Account Holder Name"),
			"bank_name": _("Bank Name"),
			"bank_acc_number": _("Bank Account Number"),
			"ifsc_code": _("IFSC Code"),
			"project_number": _("Project Number"),
			"account_head": _("Account Head"),
			"date": _("Invoice Date"),
			"invoice_bill_no": _("Invoice / Bill No."),
			"name_of_vendor": _("Name of Vendor"),
			APPROVAL_ATTACH: _("Approval for the procurement"),
		}
		missing = [label for field, label in required.items() if not self.get(field)]
		if missing:
			frappe.throw(_("Please fill the following before submitting: {0}").format(", ".join(missing)))

		if not cstr(self.get(APPROVAL_ATTACH)).lower().endswith(".pdf"):
			frappe.throw(_("Approval for the procurement must be a PDF file."))

		items = self.get(ITEMS_TABLE) or []
		if not items:
			frappe.throw(_("Add at least one item in Particulars / Services."))
		for row in items:
			if not row.particulars or _parse_amount(row.amount) is None:
				frappe.throw(_("Row {0}: Particulars and Amount are required.").format(row.idx))

		members = [m for m in self.get(COMMITTEE_TABLE) or [] if m.webmail_id]
		if flt(self.total_amt) > COMMITTEE_THRESHOLD and len(members) < MIN_COMMITTEE_MEMBERS:
			frappe.throw(_("At least {0} committee members are required when the total is above ₹2,00,000.").format(MIN_COMMITTEE_MEMBERS))

		if not all(self.get(f) for f in ("dec1", "dec2", "dec3", "dec4")):
			frappe.throw(_("Please accept all the declarations before submitting."))


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _permanent_employee_users():
	"""Enabled users whose employee class (User.empclass) is 'P - Permanent Employee'."""
	class_id = frappe.db.get_value("EmployeeClass_prornd", {"empclass_name": PERMANENT_EMPLOYEE_CLASS}, "name")
	if not class_id:
		return []
	return frappe.get_all(
		"User",
		filters={"enabled": 1, "empclass": class_id, "name": ["not in", ["Guest", "Administrator"]]},
		pluck="name",
		ignore_permissions=True,
	)


def _permanent_employee_options():
	"""value/label options for the committee webmail picker — label shows name and email."""
	users = _permanent_employee_users()
	if not users:
		return []
	rows = frappe.get_all(
		"User",
		filters={"name": ["in", users]},
		fields=["name", "full_name"],
		order_by="full_name asc",
		ignore_permissions=True,
	)
	return [
		{"value": r.name, "label": f"{r.full_name.strip()} ({r.name})" if (r.full_name or "").strip() else r.name}
		for r in rows
	]



def _parse_amount(value):
	"""'1,250.50' -> 1250.5; returns None for blank / non-numeric input."""
	text = cstr(value).replace(",", "").strip()
	if not text:
		return None
	try:
		return float(text)
	except ValueError:
		return None


def _load(data):
	if isinstance(data, str):
		data = json.loads(data or "{}")
	return data or {}


def _clean_name(value):
	return cstr(value).strip().strip('"').strip("'").strip()


def _is_admin(user=None):
	return "System Manager" in frappe.get_roles(user or frappe.session.user)


def _check_ownership(doc):
	"""Only the applicant (owner / webmail_id) or a System Manager may modify a draft."""
	user = frappe.session.user
	if _is_admin(user):
		return
	if user.lower() in {cstr(doc.owner).lower(), cstr(doc.webmail_id).lower()}:
		return
	frappe.throw(_("You are not authorised to modify this Vendor Payment."), frappe.PermissionError)


def _draft_state():
	return get_workflow(DOCTYPE).states[0].state


def _is_draft(doc):
	return doc.docstatus == 0 and (doc.workflow_state or _draft_state()) == _draft_state()


def _check_editable(doc):
	_check_ownership(doc)
	if not _is_draft(doc):
		frappe.throw(
			_("Cannot modify a Vendor Payment in '{0}' state. Only drafts can be changed.").format(
				doc.workflow_state
			)
		)


def _check_read_access(doc):
	if doc.has_permission("read"):
		return
	_check_ownership(doc)


def _is_new_upload(value):
	return isinstance(value, dict) and value.get("file_name") and value.get("file_data")


def _set_fields(doc, data):
	for field in SIMPLE_FIELDS:
		if field not in data:
			continue
		val = data[field]
		if field in CHECK_FIELDS:
			doc.set(field, 1 if val in (1, "1", True, "True", "true") else 0)
		else:
			doc.set(field, None if val in ("null", "") else val)

	# Attach field: a string is an existing file_url; a dict is a new upload, saved after insert.
	if APPROVAL_ATTACH in data and not _is_new_upload(data[APPROVAL_ATTACH]):
		doc.set(APPROVAL_ATTACH, data[APPROVAL_ATTACH] or None)


def _set_child_tables(doc, data):
	"""Replace child tables that are present in `data`. Returns pending uploads for item rows."""
	pending = []

	if ITEMS_TABLE in data:
		rows = _load(data[ITEMS_TABLE]) if isinstance(data[ITEMS_TABLE], str) else data[ITEMS_TABLE]
		doc.set(ITEMS_TABLE, [])
		for item in rows or []:
			row_data = {f: item.get(f) for f in ITEM_FIELDS if f in item}
			upload = row_data.get("attach")
			if _is_new_upload(upload):
				row_data["attach"] = None
			row = doc.append(ITEMS_TABLE, row_data)
			if _is_new_upload(upload):
				pending.append((row, upload))

	if COMMITTEE_TABLE in data:
		rows = _load(data[COMMITTEE_TABLE]) if isinstance(data[COMMITTEE_TABLE], str) else data[COMMITTEE_TABLE]
		doc.set(COMMITTEE_TABLE, [])
		for member in rows or []:
			doc.append(COMMITTEE_TABLE, {f: member.get(f) for f in COMMITTEE_FIELDS if f in member})

	return pending


def _save_upload(doc, upload, fieldname):
	saved = save_file(
		upload["file_name"],
		upload["file_data"],
		doc.doctype,
		doc.name,
		decode=True,
		is_private=0,
		df=fieldname,
	)
	return saved.file_url


def _save_with_uploads(doc, data):
	"""Save doc, then attach any new uploads (they need doc.name, so a new doc is inserted first)."""
	pending_items = _set_child_tables(doc, data)
	approval_upload = data.get(APPROVAL_ATTACH) if _is_new_upload(data.get(APPROVAL_ATTACH)) else None

	doc.flags.ignore_permissions = True
	doc.save()

	if approval_upload or pending_items:
		if approval_upload:
			doc.set(APPROVAL_ATTACH, _save_upload(doc, approval_upload, APPROVAL_ATTACH))
		for row, upload in pending_items:
			row.attach = _save_upload(doc, upload, "attach")
		doc.save()


def _field_meta(df):
	return {
		"fieldname": df.fieldname,
		"label": df.label,
		"fieldtype": df.fieldtype,
		"options": df.options,
		"mandatory": df.reqd,
		"hidden": df.hidden,
		"read_only": df.read_only,
		"in_list_view": df.in_list_view,
		"description": df.description or "",
		"default": df.default,
		"depends_on": df.depends_on,
		"mandatory_depends_on": df.mandatory_depends_on,
		"read_only_depends_on": df.read_only_depends_on,
	}


def _doc_response(doc):
	data = doc.as_dict()
	data["total_amount"] = flt(doc.total_amt)
	data["next_actions"] = _available_actions(doc)
	return data


def _list_with_totals(rows):
	for r in rows:
		r["total_amount"] = flt(r.total_amt)
	return rows


def _available_actions(doc):
	"""Workflow actions the session user can take on doc, in workflow order, de-duplicated."""
	try:
		actions = list(dict.fromkeys(t.action for t in get_transitions(doc)))
	except frappe.PermissionError:
		return []
	# Only the applicant may push their own draft into the workflow — staff hold
	# the Draft->Submit role too (for forms they raise themselves).
	if _is_draft(doc):
		try:
			_check_ownership(doc)
		except frappe.PermissionError:
			return []
	return actions


# ---------------------------------------------------------------------------
# Whitelisted APIs
# ---------------------------------------------------------------------------


@frappe.whitelist()
def get_vendor_payment_fields(doc_name=None):
	"""
	Field metadata (with child-table fields) plus prefill data for the form.
	doc_name: optional Project Registration name — prefills project fields and
	returns the project's account heads as options.
	"""
	from rndopsapp.rndopsapp.doctype.reimbursement.reimbursement import (
		get_pi_projects,
		get_project_account_heads,
	)

	fields = []
	for df in frappe.get_meta(DOCTYPE).fields:
		meta = _field_meta(df)
		if df.fieldtype == "Table" and df.options:
			meta["child_fields"] = [_field_meta(cf) for cf in frappe.get_meta(df.options).fields]
		fields.append(meta)

	prefill_data = {}
	link_options = {}
	related_project_data = {}

	user = frappe.session.user
	if user not in ("Administrator", "Guest"):
		prefill_data["webmail_id"] = user
		details = get_user_details_vendor_payment(user) or {}
		prefill_data["department"] = details.get("department_name")
		prefill_data["designation"] = details.get("designation_name")
		link_options["project_name"] = get_pi_projects(user)
	# Committee webmail ids are chosen from the permanent-employee class.
	link_options["committee_webmail_id"] = _permanent_employee_options()

	doc_name = _clean_name(doc_name)
	if doc_name:
		project = frappe.db.get_value(
			"Project Registration",
			doc_name,
			["name", "project_title", "project_no", "project_type"],
			as_dict=True,
		)
		if not project:
			frappe.throw(_("Project Registration '{0}' not found.").format(doc_name))

		related_project_data = project
		# Same convention as Reimbursement: project_name holds the PR docname,
		# project_number its human-readable project_no.
		prefill_data["project_name"] = project.name
		prefill_data["project_number"] = project.project_no
		link_options["account_head"] = get_project_account_heads(project.name)

	return {
		"fields": fields,
		"prefill_data": prefill_data,
		"link_options": link_options,
		"related_project_data": related_project_data,
	}


@frappe.whitelist()
def get_user_details_vendor_payment(user_email):
	"""Name, department and designation for a user — used for the applicant and committee rows."""
	user_email = _clean_name(user_email)
	if not user_email:
		frappe.throw(_("User Email is required."))

	user = frappe.db.get_value(
		"User", user_email, ["name", "full_name", "department_name", "designation_name"], as_dict=True
	)
	if not user:
		return None

	department = user.department_name
	if department:
		department = frappe.db.get_value("Department_prornd", department, "dept_name") or department

	return {
		"webmail_id": user.name,
		"full_name": user.full_name,
		"department_name": department,
		"designation_name": user.designation_name,
	}


@frappe.whitelist()
def get_vendor_payment(docname):
	"""Full document (parent + child tables); total_amount mirrors total_amt as a number."""
	doc = frappe.get_doc(DOCTYPE, _clean_name(docname))
	_check_read_access(doc)
	return _doc_response(doc)


@frappe.whitelist()
def get_my_vendor_payments(workflow_state=None, start=0, page_length=20):
	"""
	Vendor Payments raised by the current user.
	workflow_state: optional filter, e.g. 'Draft', 'Pending Staff Approval', 'Approved'.
	"""
	user = frappe.session.user
	filters = {}
	if workflow_state:
		filters["workflow_state"] = workflow_state

	return _list_with_totals(
		frappe.get_all(
			DOCTYPE,
			filters=filters,
			or_filters={"owner": user, "webmail_id": user},
			fields=LIST_FIELDS,
			order_by="modified desc",
			start=int(start or 0),
			page_length=int(page_length or 20),
		)
	)


@frappe.whitelist()
def get_pending_vendor_payments(start=0, page_length=20):
	"""
	Vendor Payments waiting on the session user: those in a non-draft state from
	which one of the user's roles has a workflow transition.
	"""
	workflow = get_workflow(DOCTYPE)
	roles = set(frappe.get_roles())
	states = sorted(
		{t.state for t in workflow.transitions if t.allowed in roles and t.state != workflow.states[0].state}
	)
	if not states:
		return []

	return _list_with_totals(
		frappe.get_list(
			DOCTYPE,
			filters={"workflow_state": ["in", states]},
			fields=LIST_FIELDS + ["webmail_id"],
			order_by="modified asc",
			start=int(start or 0),
			page_length=int(page_length or 20),
		)
	)


@frappe.whitelist()
def get_vendor_payment_workflow_actions(docname):
	"""Workflow actions available to the session user, e.g. ['Forward'] or ['Approve', 'Reject']."""
	doc = frappe.get_doc(DOCTYPE, _clean_name(docname))
	_check_read_access(doc)
	return _available_actions(doc)


@frappe.whitelist()
def perform_vendor_payment_action(docname, action):
	"""
	Apply a workflow action (Submit / Forward / Approve / Reject). Roles, self-approval
	and the submit on 'Approved' (doc_status 1) all come from the Workflow definition.
	"""
	try:
		doc = frappe.get_doc(DOCTYPE, _clean_name(docname))
		previous_state = doc.workflow_state

		if _is_draft(doc):
			_check_ownership(doc)
			doc.validate_for_submission()

		doc = apply_workflow(doc.as_dict(), action)
		frappe.db.commit()

		return {
			"status": "success",
			"message": _("Action '{0}' completed. New State: {1}").format(action, doc.workflow_state),
			"docname": doc.name,
			"previous_state": previous_state,
			"workflow_state": doc.workflow_state,
			"docstatus": doc.docstatus,
			"next_actions": _available_actions(doc),
		}

	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "Vendor Payment Action Error")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def save_vendor_payment_data(data):
	"""
	Create a Vendor Payment draft, or update one when data['name'] is given.
	Attach fields accept an existing file_url or {"file_name", "file_data" (base64)}.
	"""
	try:
		data = _load(data)
		docname = _clean_name(data.get("name"))
		if docname:
			doc = frappe.get_doc(DOCTYPE, docname)
			_check_editable(doc)
		else:
			doc = frappe.new_doc(DOCTYPE)
			if not data.get("webmail_id"):
				data["webmail_id"] = frappe.session.user

		_set_fields(doc, data)
		_save_with_uploads(doc, data)
		frappe.db.commit()

		return {"status": "success", "docname": doc.name, "data": _doc_response(doc)}

	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "Vendor Payment Save Error")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def edit_vendor_payment(data):
	"""Update an existing draft. data['name'] is required."""
	data = _load(data)
	if not _clean_name(data.get("name")):
		return {"status": "error", "message": _("Document name is required for editing.")}
	result = save_vendor_payment_data(data)
	if result.get("status") == "success":
		result["message"] = _("Vendor Payment updated successfully.")
	return result


@frappe.whitelist()
def submit_vendor_payment(docname):
	"""
	Send a draft into the workflow. The workflow routes it by the applicant's role:
	Permanent Employee -> Pending Staff Approval, staff RnD -> Pending HoS Approval.
	"""
	return perform_vendor_payment_action(docname, "Submit")


@frappe.whitelist()
def delete_vendor_payment(docname):
	"""Delete a draft owned by the current user."""
	try:
		doc = frappe.get_doc(DOCTYPE, _clean_name(docname))
		_check_editable(doc)

		frappe.delete_doc(DOCTYPE, doc.name, ignore_permissions=True)
		frappe.db.commit()
		return {"status": "success", "message": _("Vendor Payment deleted."), "docname": doc.name}

	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "Vendor Payment Delete Error")
		return {"status": "error", "message": str(e)}
