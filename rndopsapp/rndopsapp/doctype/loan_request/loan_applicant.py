# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

"""
Who may apply for a loan on a project, and whose PDF a Co-PI's loan comes from.

A loan can be raised by the project's PI or by one of its Co-PIs / additional PIs:

  PI     : Draft -> Pending Staff Approval -> ...            (unchanged)
  Co-PI  : Draft -> Pending PI Approval -> Pending Staff Approval -> ...

Everything here is worked out on the server from the document's owner. The values the
browser sends for these fields are never trusted: a Co-PI who could mark their own loan
as the PI's would skip the PI.

A PDF loan raised by a Co-PI is lent from the Co-PI's OWN Professional Development Fund.
Accounts debits (and, on settlement, repays) the employee named in `lenderEmployeeId`; a
version of Accounts that ignores the field would charge the project PI instead. These
loans are therefore refused until static_config.COPI_PDF_LOAN_ENABLED is switched on.
"""

import frappe
from frappe import _
from frappe.utils import flt

from rndopsapp import static_config

DOCTYPE = "Loan Request"

APPLIED_AS_PI = "PI"
APPLIED_AS_COPI = "Co-PI"

STATE_DRAFT = "Draft"
STATE_PENDING_PI = "Pending PI Approval"

# The route a loan takes; the PI stage applies to a Co-PI's loan only.
APPROVAL_CHAIN = (
	STATE_DRAFT,
	STATE_PENDING_PI,
	"Pending Staff Approval",
	"Pending HoS Approval",
	"Pending Dean Approval",
	"Pending @ Staff (Deposit Loan)",
)

# May enter or correct a loan on the applicant's behalf.
OFFICE_ROLES = {
	"staff, RnD",
	"Hos, RnD (Head of Section, RnD)",
	"Dean, RnD",
	"Ado_RnD",
	"System Manager",
}

# What the approvers agreed to: fixed once the application leaves Draft.
LOCKED_FIELDS = (
	"applicant_webmail",
	"loan_for_webmail_id",
	"project_name",
	"project_number",
	"loan_account_type",
	"applied_as",
	"project_pi",
	"lender_employee_id",
)


def _same(a, b):
	return bool(a and b) and str(a).strip().lower() == str(b).strip().lower()


def _is_office(user):
	return user == "Administrator" or bool(OFFICE_ROLES & set(frappe.get_roles(user)))


def is_draft(state):
	return (state or STATE_DRAFT) == STATE_DRAFT


def is_pdf_loan(doc):
	return (doc.get("loan_account_type") or "").split("(")[0].strip().upper() == "PDF"


def is_copi_pdf_loan(doc):
	return doc.get("applied_as") == APPLIED_AS_COPI and is_pdf_loan(doc)


# ---------------------------------------------------------------------------
# Who is applying
# ---------------------------------------------------------------------------

def project_people(project_name):
	"""(PI, [Co-PIs and additional PIs]) of a project, as User ids."""
	pi = frappe.db.get_value("Project Registration", project_name, "pi_webmail")
	parent = {"parent": project_name, "parenttype": "Project Registration"}
	copis = frappe.get_all("Project Co-Investigator", filters=parent, pluck="copi_email")
	copis += frappe.get_all("Project Additional PI", filters=parent, pluck="pi_email")
	return pi, [c for c in copis if c and not _same(c, pi)]


def _holds_delegation(delegator, user, project_name):
	from rndopsapp.rndopsapp.delegate_user.delegate_user import (
		_access_delegation_for_create,
		_active_create_rows,
	)

	return bool(_access_delegation_for_create(_active_create_rows(delegator, user), project_name))


def resolve_applicant(project_name, user, named_applicant=None):
	"""
	(applied_as, principal, pi) for a loan that `user` raises on a project.

	`principal` is the PI or Co-PI the loan belongs to: `user`, or the person `user` acts
	for. `named_applicant` is only believed when R&D staff fill the form in. Being a Co-PI
	wins over holding the PI's delegation, so a delegated Co-PI cannot skip the PI.

	Throws PermissionError for anyone with no connection to the project.
	"""
	pi, copis = project_people(project_name)

	if _same(user, pi):
		return APPLIED_AS_PI, pi, pi
	for copi in copis:
		if _same(user, copi):
			return APPLIED_AS_COPI, copi, pi

	if pi and _holds_delegation(pi, user, project_name):
		return APPLIED_AS_PI, pi, pi
	for copi in copis:
		if _holds_delegation(copi, user, project_name):
			return APPLIED_AS_COPI, copi, pi

	if _is_office(user):
		for copi in copis:
			if _same(named_applicant, copi):
				return APPLIED_AS_COPI, copi, pi
		return APPLIED_AS_PI, pi, pi

	frappe.throw(
		_("Only the PI or a Co-PI of this project can apply for a loan on it."),
		frappe.PermissionError,
	)


def set_applicant_details(doc):
	"""Fill applied_as / project_pi / lender on a draft. Overwrites what the client sent."""
	if not doc.get("project_name"):
		return

	owner = doc.owner or frappe.session.user
	applied_as, principal, pi = resolve_applicant(
		doc.project_name, owner, doc.get("applicant_webmail")
	)

	if applied_as == APPLIED_AS_COPI and not pi:
		frappe.throw(_("This project has no PI recorded, so a Co-PI's loan cannot be sent for approval."))

	if _same(owner, principal):
		doc.applicant_webmail = principal

	doc.applied_as = applied_as
	doc.project_pi = pi
	doc.project_pi_name = frappe.db.get_value("User", pi, "full_name") if pi else None
	# The published message and the settlement both go by this number.
	doc.project_number = (
		frappe.db.get_value("Project Registration", doc.project_name, "project_no") or doc.project_number
	)
	doc.lender_employee_id = None

	if is_copi_pdf_loan(doc):
		_require_copi_pdf_enabled()
		doc.lender_employee_id = _employee_id(principal)


def can_edit(doc, user):
	"""Owner, applicant, their delegate, or the R&D office."""
	from rndopsapp.rndopsapp.delegate_user.delegate_user import is_active_delegation

	people = [doc.owner, doc.get("applicant_webmail"), doc.get("loan_for_webmail_id")]
	if any(_same(user, p) for p in people) or _is_office(user):
		return True
	return any(
		is_active_delegation(p, user, doctype=DOCTYPE, docname=doc.name, action_type="write")
		for p in people if p
	)


def require_edit_access(doc, user):
	if not can_edit(doc, user):
		frappe.throw(_("You are not permitted to change this Loan Request."), frappe.PermissionError)


def block_changes_after_submission(doc):
	"""Refuse edits to what is being approved, whichever endpoint they come through."""
	before = doc.get_doc_before_save()
	if not before or is_draft(before.get("workflow_state")):
		return
	if "System Manager" in frappe.get_roles():
		return

	changed = [f for f in LOCKED_FIELDS if (before.get(f) or "") != (doc.get(f) or "")]
	if flt(before.get("loan_amount"), 2) != flt(doc.get("loan_amount"), 2):
		changed.append("loan_amount")
	if _breakup(before) != _breakup(doc):
		changed.append("account_head_fund_breakup")
	if changed:
		labels = ", ".join(_(doc.meta.get_label(f)) for f in changed)
		frappe.throw(
			_("This Loan Request is under approval and cannot be changed ({0}). Put it back to Draft first.")
			.format(labels)
		)


def _breakup(doc):
	from rndopsapp.rndopsapp.budget_head_utils import resolve_budget_head

	return [
		(resolve_budget_head(r.get("budget_head")) or "", flt(r.get("account_head_amount"), 2))
		for r in doc.get("account_head_fund_breakup") or []
	]


# ---------------------------------------------------------------------------
# PI stage
# ---------------------------------------------------------------------------

def is_pi_approver(doc, user):
	"""
	Only this project's PI (or someone holding their Workflow Action delegation) acts at
	Pending PI Approval. Never the applicant, even one who holds the PI's delegation.
	"""
	from rndopsapp.rndopsapp.delegate_user.delegate_user import is_active_delegation

	pi = doc.get("project_pi")
	if _same(user, doc.owner) or _same(user, doc.get("applicant_webmail")):
		# R&D staff may have entered it for the Co-PI; the PI can still be neither.
		return False
	if _same(user, pi) or user == "Administrator" or "System Manager" in frappe.get_roles(user):
		return True
	return bool(pi) and is_active_delegation(
		pi, user, doctype=DOCTYPE, docname=doc.name, action_type="workflow"
	)


def matches_route(doc, transition):
	"""Submit leads to the PI for a Co-PI's loan and straight to R&D staff otherwise."""
	if transition.state != STATE_DRAFT or transition.action != "Submit":
		return True
	return (transition.next_state == STATE_PENDING_PI) == (doc.get("applied_as") == APPLIED_AS_COPI)


def put_back_states(doc, current_state):
	"""Earlier stages this loan really went through, nearest first."""
	if current_state not in APPROVAL_CHAIN:
		return []
	earlier = APPROVAL_CHAIN[: APPROVAL_CHAIN.index(current_state)]
	return [
		s for s in reversed(earlier)
		if s != STATE_PENDING_PI or doc.get("applied_as") == APPLIED_AS_COPI
	]


# ---------------------------------------------------------------------------
# A Co-PI's PDF
# ---------------------------------------------------------------------------

def copi_pdf_enabled():
	return bool(getattr(static_config, "COPI_PDF_LOAN_ENABLED", False))


def _require_copi_pdf_enabled():
	if not copi_pdf_enabled():
		frappe.throw(
			_("Co-PIs cannot lend from their PDF yet. This will open once Accounts supports it. "
			  "Please choose another loan account type.")
		)


def _employee_id(user):
	employee_id = str(frappe.db.get_value("User", user, "employee_id") or "").strip()
	if not employee_id:
		frappe.throw(_("No employee ID is recorded for {0}, so their PDF cannot be used.").format(user))
	return employee_id


def pdf_balance(employee_id):
	"""What the employee's PDF can lend now, live from Accounts. Raises when unreachable."""
	from rndopsapp.rndopsapp.overhead_fund import get_overhead_summary

	summary = get_overhead_summary("PDF", {"employeeId": str(employee_id)})
	return flt(summary["data"]["availableCommitAmount"], 2)


def check_lender_balance(doc):
	"""
	The lender's PDF must cover the loan. Checked on every forward step, because the
	balance can be spent while the loan is being approved. Refuses when it cannot be read.
	"""
	if not is_copi_pdf_loan(doc):
		return
	_require_copi_pdf_enabled()
	if not doc.get("lender_employee_id"):
		frappe.throw(_("The lender's employee ID is missing on this PDF loan."))
	try:
		balance = pdf_balance(doc.lender_employee_id)
	except Exception:
		frappe.log_error(frappe.get_traceback(), "Loan Request - Lender PDF Balance")
		frappe.throw(_("Could not read the lender's PDF balance from Accounts. Please try again."))
	if flt(doc.loan_amount, 2) > balance:
		frappe.throw(
			_("The loan amount {0} is more than the lender's available PDF balance {1}.").format(
				frappe.format_value(doc.loan_amount, {"fieldtype": "Currency"}),
				frappe.format_value(balance, {"fieldtype": "Currency"}),
			)
		)


@frappe.whitelist()
def get_applicant_context(project):
	"""
	How the logged-in user would apply for a loan on `project` (docname or project number):
	drives the notices on the loan form. The balance is only ever the caller's own.
	"""
	name = frappe.db.exists("Project Registration", project) or frappe.db.get_value(
		"Project Registration", {"project_no": project}, "name"
	)
	if not name:
		return {"allowed": False, "message": _("Project not found.")}

	user = frappe.session.user
	try:
		applied_as, principal, pi = resolve_applicant(name, user)
	except frappe.PermissionError as e:
		frappe.clear_messages()
		return {"allowed": False, "message": str(e)}

	context = {
		"allowed": True,
		"applied_as": applied_as,
		"project_pi": pi,
		"project_pi_name": frappe.db.get_value("User", pi, "full_name") if pi else None,
		"copi_pdf_enabled": copi_pdf_enabled(),
		"pdf_balance": None,
	}
	if applied_as == APPLIED_AS_COPI and context["copi_pdf_enabled"] and _same(principal, user):
		employee_id = frappe.db.get_value("User", user, "employee_id")
		if employee_id:
			try:
				context["pdf_balance"] = pdf_balance(employee_id)
			except Exception:
				frappe.log_error(frappe.get_traceback(), "Loan Request - Applicant PDF Balance")
	return context
