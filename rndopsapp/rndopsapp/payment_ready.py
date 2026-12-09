# Copyright (c) 2026, rndops and contributors
#
# "Ready for payment" notifications for R&D staff.
#
# A payment form (Travel advance, Temporary Advance, Direct Purchase, Disbursal of
# Honorarium / Consultancy, Top Up Fellowship) is processed by an R&D staff member at
# "Pending Staff Approval", then approved further up (Dean, Director or Associate Dean).
# Once it is Approved, the staff member who processed it is told — through the bell in
# the header — so they can initiate the payment.
#
# The forms' action handlers persist the state in different ways (doc.save() in some,
# frappe.db.set_value() in others, which skips doc_events), so instead of a save hook
# each handler is wrapped with @track_payment_ready, which compares the stored
# workflow_state before and after the action.

import functools

import frappe
from frappe.utils import cint, get_fullname, now_datetime

PRN_DOCTYPE = "Payment Ready Notification"
STAFF_ROLE = "staff, RnD"
STAFF_STATE = "Pending Staff Approval"
APPROVED_STATE = "Approved"

# Actions that send a form backwards or end it: never "processing" it.
_NOT_PROCESSING_PREFIXES = ("put back", "reject", "cancel", "send back", "return", "revert")
_NOT_PROCESSING_STATES = {"Draft", "Rejected", "Cancelled"}


def _state(doctype, docname):
	return frappe.db.get_value(doctype, docname, "workflow_state") or ""


def _project_no(doctype, docname):
	try:
		from rndopsapp.rndopsapp.put_back_action import _resolve_project_no

		value = (_resolve_project_no(doctype, docname) or "").strip()
	except Exception:
		return ""
	# Some forms (Travel) can hold the Project Registration docname instead of the number.
	if value and frappe.db.exists("Project Registration", value):
		value = (frappe.db.get_value("Project Registration", value, "project_no") or value).strip()
	return value


# Where each form keeps its applicant's name; a webmail field is turned into the user's
# full name. Anything else falls back to the full name of the form's owner.
_APPLICANT_NAME_FIELDS = {
	"Travel": "applicant_name_travel",
	"Direct Purchase": "applicant_name",
	"Disbursal of Honorarium": "name_of_applicant",
	"Disbursal of Consultancy": "pi_name",
}
_APPLICANT_USER_FIELDS = {
	"Temporary Advance": "applicant_webmail",
}


def _applicant_name(doctype, docname):
	try:
		field = _APPLICANT_NAME_FIELDS.get(doctype)
		if field:
			name = (frappe.db.get_value(doctype, docname, field) or "").strip()
			if name:
				return name
		user_field = _APPLICANT_USER_FIELDS.get(doctype)
		user = frappe.db.get_value(doctype, docname, user_field) if user_field else None
		user = user or frappe.db.get_value(doctype, docname, "owner")
		return (get_fullname(user) or user or "").strip() if user else ""
	except Exception:
		return ""


def _is_staff(user):
	return bool(user) and user not in ("Guest", "Administrator") and STAFF_ROLE in frappe.get_roles(user)


def _needs_payment(doctype, docname):
	"""Whether an approved form leads to a payment the staff must initiate."""
	if doctype == "Travel":
		# A travel is paid at approval only when it asked for an advance; otherwise the
		# money goes out at TA/DA settlement, which staff approve themselves.
		fa, advance = frappe.db.get_value(
			"Travel", docname, ["travel_financial_assistance", "do_you_need_advance"]
		) or ("", "")
		return (fa or "").strip().lower() == "yes" and (advance or "").strip().lower() == "yes"
	return True


def _existing(doctype, docname):
	return frappe.db.get_value(
		PRN_DOCTYPE, {"reference_doctype": doctype, "reference_name": docname}, "name"
	)


def _record_processor(doctype, docname, user):
	"""Staff moved the form on from Pending Staff Approval: remember who."""
	values = {
		"processed_by": user,
		"processed_on": now_datetime(),
		"status": "Awaiting Approval",
		"is_read": 0,
		"read_on": None,
		"approved_by": None,
		"approved_by_name": None,
		"approved_on": None,
		"message": None,
	}
	name = _existing(doctype, docname)
	if name:
		frappe.db.set_value(PRN_DOCTYPE, name, values, update_modified=True)
		return
	frappe.get_doc({
		"doctype": PRN_DOCTYPE,
		"reference_doctype": doctype,
		"reference_name": docname,
		"project_no": _project_no(doctype, docname),
		**values,
	}).insert(ignore_permissions=True)


def _fallback_processor(doctype, docname, approver):
	"""
	For a form processed before this was deployed (no record yet): the staff member who
	staged its commitment, else the latest staff member who acted on it.
	"""
	for owner in frappe.get_all(
		"Kafka Commit Staging",
		filters={"reference_doctype": doctype, "reference_name": docname},
		order_by="creation desc",
		pluck="owner",
	):
		if owner != approver and _is_staff(owner):
			return owner
	for owner in frappe.get_all(
		"Comment",
		filters={
			"reference_doctype": doctype,
			"reference_name": docname,
			"comment_type": ["in", ["Workflow", "Comment"]],
		},
		order_by="creation desc",
		pluck="owner",
	):
		if owner != approver and _is_staff(owner):
			return owner
	return None


def _notify_ready(doctype, docname, approver):
	"""The form is Approved: tell the staff member who processed it."""
	if not _needs_payment(doctype, docname):
		return
	name = _existing(doctype, docname)
	if not name:
		processor = _fallback_processor(doctype, docname, approver)
		if not processor:
			return
		_record_processor(doctype, docname, processor)
		name = _existing(doctype, docname)

	approver_name = get_fullname(approver) or approver
	applicant = _applicant_name(doctype, docname)
	project_no = _project_no(doctype, docname)
	about = " ".join(filter(None, [
		f"of {applicant}" if applicant else "",
		f"(Project {project_no})" if project_no else "",
	]))
	frappe.db.set_value(
		PRN_DOCTYPE,
		name,
		{
			"status": "Ready for Payment",
			"applicant_name": applicant,
			"project_no": project_no,
			"approved_by": approver,
			"approved_by_name": approver_name,
			"approved_on": now_datetime(),
			"message": f"{approver_name} approved {doctype} {docname}{' ' + about if about else ''}. It is ready for payment: please initiate the payment.",
			"is_read": 0,
			"read_on": None,
		},
		update_modified=True,
	)


def track_payment_ready(doctype):
	"""
	Wrap a form's workflow action handler `fn(docname, action, ...)`.

	Never affects the action itself: any failure here is logged and swallowed.
	"""

	def decorator(fn):
		@functools.wraps(fn)
		def wrapper(docname, action, *args, **kwargs):
			try:
				before = _state(doctype, docname)
			except Exception:
				before = None

			result = fn(docname, action, *args, **kwargs)

			if before is None:
				return result
			try:
				after = _state(doctype, docname)
				user = frappe.session.user
				if after and after != before:
					act = str(action or "").strip().lower()
					if (
						before == STAFF_STATE
						and after not in _NOT_PROCESSING_STATES
						and not act.startswith(_NOT_PROCESSING_PREFIXES)
						and _is_staff(user)
					):
						_record_processor(doctype, docname, user)
					if after == APPROVED_STATE:
						_notify_ready(doctype, docname, user)
					frappe.db.commit()
			except Exception:
				frappe.log_error(frappe.get_traceback(), f"Payment ready notification failed: {doctype} {docname}")
			return result

		return wrapper

	return decorator


@frappe.whitelist(methods=["GET"])
def get_my_payment_ready_notifications(include_read=0, mark_read=0, limit=50, start=0):
	"""
	"Ready for payment" notifications for the logged-in staff member, newest first.

	- Default: unread only. mark_read=1 marks the returned rows read.
	- include_read=1: history (read and unread); nothing is marked read.

	`count` is always the number of unread rows (before marking), for the bell badge.
	frappe.get_all ignores permissions, so the processed_by filter (always the session
	user, never an argument) is what keeps users to their own rows.
	"""
	try:
		user = frappe.session.user
		include_read, mark_read = cint(include_read), cint(mark_read)
		limit, start = cint(limit) or 50, cint(start)

		base = {"processed_by": user, "status": "Ready for Payment"}
		unread_count = frappe.db.count(PRN_DOCTYPE, {**base, "is_read": 0})
		filters = dict(base) if include_read else {**base, "is_read": 0}
		rows = frappe.get_all(
			PRN_DOCTYPE,
			filters=filters,
			fields=[
				"name", "reference_doctype", "reference_name", "applicant_name", "project_no",
				"approved_by", "approved_by_name", "approved_on", "message",
				"is_read", "read_on",
			],
			order_by="approved_on desc, modified desc",
			start=start,
			page_length=limit + 1,
		)
		has_more = len(rows) > limit
		rows = rows[:limit]

		if rows and mark_read and not include_read:
			now = now_datetime()
			for r in rows:
				frappe.db.set_value(PRN_DOCTYPE, r.name, {"is_read": 1, "read_on": now}, update_modified=False)
				r.is_read, r.read_on = 1, now
			frappe.db.commit()

		return {"status": "success", "count": unread_count, "has_more": has_more, "notifications": rows}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "get_my_payment_ready_notifications failed")
		return {"status": "error", "message": str(e)}
