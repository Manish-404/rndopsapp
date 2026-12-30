"""
Pending Action Email — recipient resolution.

This module answers exactly one question: "for this document, sitting in
this workflow state, is there a SINGLE named person whose dashboard
(get_pending_task / get_pending_application in
rndopsapp.rndopsapp.doctype.module_registry.module_registry) shows it right
now?" If yes, that person's email is returned. If no — the state is
role-wide, the field is blank, the resolved user is disabled, or more than
one candidate is found — None is returned and nobody is emailed.

Nothing here re-implements the dashboard's scoping rules. It imports the
exact same constants and helper functions get_pending_task /
get_pending_application already use (HEAD_FIELD_MAP, SPECIFIC_APPROVER_MAP,
_CANCEL_PERSON_STAGE_FIELDS, _cancellation_head_user,
_dept_head_of, settlement_pi, ...) so the two can never disagree about who a
document is really waiting on. See
docs/email_manager/pending_action_notifications_plan.md for the full design
and the table this module implements.

Critical invariant (see the 2026-08-31 broadcast incident documented in
docs/email_manager/implementation.md §5): this module NEVER expands a role
into a list of users. Every branch below resolves to at most one email
address read off a specific field, or returns None.
"""

import frappe

from rndopsapp.rndopsapp.doctype.module_registry.module_registry import (
	HEAD_FIELD_MAP,
	SPECIFIC_APPROVER_MAP,
	_CANCEL_PERSON_STAGE_FIELDS,
	_cancellation_head_user,
	_dept_head_of,
)

# States, per doctype, scoped to a SINGLE named person — the only states this
# module will ever resolve a recipient for. Anything not listed here is
# treated as role-wide and resolves to None, by design (fail closed).
#
# Each value is either:
#   - a plain field name: read straight off the document;
#   - a callable(doc) -> str | None: custom resolution (project-staff
#     fallbacks, department-head lookups, Cancellation Request, ...).
#
# NOTE: "Pending PI Approval" is handled specially in resolve_pending_assignee
# below rather than through this table, because up to three different rules
# can apply to it depending on doctype (named field, settlement_pi, or the
# project-staff -> piheadmentor_user_id fallback) — see _resolve_pi_approval.


def _project_staff_owner_pi(doc):
	"""
	The PI of `doc`'s owner, ONLY when that owner holds the "project staff"
	role — mirrors the staff_owner_emails fallback in
	module_registry.get_pending_application (project staff leave the
	project/account head to their PI, so these forms park at "Pending PI
	Approval" for the owner's registered PI, not for whoever the form itself
	names). Returns None for any other applicant.
	"""
	owner = doc.get("owner")
	if not owner or not _has_role(owner, "project staff"):
		return None
	return _clean(frappe.db.get_value("User", owner, "piheadmentor_user_id"))


def _resolve_pi_approval(doc):
	"""
	"Pending PI Approval" is the single messiest state to resolve: depending
	on doctype it can be (a) a named field on the document, (b) resolved via
	settlement_pi's multi-step lookup, or (c) the project-staff owner
	fallback — or some doctypes support more than one of these depending on
	whether a project has been chosen yet. Order matches
	module_registry.get_pending_application exactly.
	"""
	dt = doc.doctype

	if dt == "Leave Module":
		return _clean(doc.get("pi"))

	if dt in ("Project Staff Extension", "Project Staff Resignation"):
		# get_pending_application also matches via ex_emp_id / applicant_emp_id
		# against Project Staff Details.pi_id, which can name a DIFFERENT PI
		# than the owner's own User.piheadmentor_user_id when that data is
		# stale. Rather than risk emailing the wrong (or two) PIs, only the
		# owner's own PI field is used here — single-valued by construction,
		# never ambiguous. See open decision #5 in the implementation plan.
		return _clean(frappe.db.get_value("User", doc.get("owner"), "piheadmentor_user_id"))

	if dt == "TA DA Settlement":
		from rndopsapp.rndopsapp.doctype.ta_da_settlement.ta_da_settlement import settlement_pi

		pi = settlement_pi(doc)
		return pi or None

	if dt == "Travel":
		# A project-staff applicant with no project chosen yet reaches this
		# state instead of "Pending Other PI". _is_staff_pi_step (not
		# _project_staff_pi, which has no such gate on its own) is the
		# function that actually enforces "no project yet" — using the
		# wrong one here resolved a recipient even once a project had been
		# chosen, which get_pending_application never would have shown.
		from rndopsapp.rndopsapp.doctype.travel.travel import _is_staff_pi_step

		return _is_staff_pi_step(doc, state="Pending PI Approval")

	if dt == "Loan Request":
		return _clean(doc.get("project_pi"))

	if dt == "Reimbursement":
		sa = SPECIFIC_APPROVER_MAP.get(dt)
		if sa and sa[0] == "Pending PI Approval":
			field_value = _clean(doc.get(sa[1]))
			if field_value:
				return field_value
		return _project_staff_owner_pi(doc)

	if dt in ("Indent General Form", "Indent Cum Sanction Sheet", "Direct Purchase"):
		# These doctypes' own SPECIFIC_APPROVER_MAP entry is keyed to "Pending
		# Other PI", not "Pending PI Approval" — if they are ever parked at
		# "Pending PI Approval" instead, it is the same project-staff-with-no-
		# project situation Travel handles explicitly above.
		return _project_staff_owner_pi(doc)

	return None


def _resolve_other_pi_or_mapped(doc, state):
	"""The generic SPECIFIC_APPROVER_MAP branch: doctype's own state must
	match, and the named field must be filled."""
	sa = SPECIFIC_APPROVER_MAP.get(doc.doctype)
	if not sa:
		return None
	sa_state, sa_field = sa
	if sa_state != state:
		return None
	return _clean(doc.get(sa_field))


def _resolve_head_approval(doc):
	dt = doc.doctype

	if dt == "Travel":
		override = _clean(doc.get("travel_head_approver_id"))
		if override:
			return override
		dept = doc.get("department_travel")
		return _clean(_dept_head_of(dept))

	head_field = HEAD_FIELD_MAP.get(dt)
	if head_field:
		named = _clean(doc.get(head_field))
		if named:
			return named

	# Doctypes with no explicit head field of their own (Direct Purchase,
	# ICSS, Top Up Fellowship, ...) are a known gap — see implementation plan
	# §3 "Gaps". track_application resolves these via DEPT_FIELD_MAP for
	# *display* purposes, but until that is confirmed as the intended
	# approver this module deliberately does NOT email anyone for them.
	return None


def _resolve_cancellation_request(doc, state):
	"""
	Cancellation Request's named-person stages. Mirrors the field set
	module_registry._cancellation_named_person_ok checks membership against,
	but resolves to a value instead of testing one — same source fields, so
	the two can't drift apart. Ambiguous (more than one distinct non-empty
	value recorded) resolves to None rather than guessing.
	"""
	ref_dt = doc.get("reference_doctype")
	ref_name = doc.get("reference_name")
	if not ref_dt or not ref_name or not frappe.db.exists(ref_dt, ref_name):
		return None
	ref_doc = frappe.db.get_value(ref_dt, ref_name, "*", as_dict=True)
	if not ref_doc:
		return None

	if state == "Pending Head Approval":
		return _clean(_cancellation_head_user(ref_dt, ref_doc))

	if state in _CANCEL_PERSON_STAGE_FIELDS:
		fields = list(_CANCEL_PERSON_STAGE_FIELDS.get(state, []))
		sa = SPECIFIC_APPROVER_MAP.get(ref_dt)
		if sa and sa[1] not in fields:
			fields.append(sa[1])
		candidates = {_clean(ref_doc.get(f)) for f in fields}
		candidates.discard(None)
		if len(candidates) == 1:
			return next(iter(candidates))
		if len(candidates) > 1:
			# frappe.log_error's positional order is (title, message) despite
			# the common `log_error(message, title)` calls elsewhere in this
			# app — those rely on frappe.get_traceback() containing "\n" to
			# trigger log_error's own swap heuristic. This message doesn't,
			# so title/message are passed explicitly by keyword instead, or
			# a long single-line string here would be silently truncated to
			# the Title field's 140 chars (confirmed by
			# test_cancellation_request_ambiguous_resolves_none).
			frappe.log_error(
				title="Pending Action Email: ambiguous recipient",
				message=(
					f"Ambiguous Cancellation Request recipient for "
					f"{doc.get('name')} at '{state}' — candidates: {sorted(candidates)}. Not sent."
				),
			)
		return None

	return None


def resolve_pending_assignee(doc, state):
	"""
	The single person (email) whose dashboard shows `doc` while it sits in
	`state`, or None if that cannot be determined to be exactly one person.
	`doc` may be a full Document or a frappe._dict with the fields this
	module reads (owner, and whichever named-approver field applies).
	"""
	if not state or not doc:
		return None

	dt = doc.doctype

	if dt == "Cancellation Request":
		recipient = _resolve_cancellation_request(doc, state)
	elif state == "Pending Head Approval":
		recipient = _resolve_head_approval(doc)
	elif state == "Pending PI Approval":
		recipient = _resolve_pi_approval(doc)
	elif state in ("Needs Correction (PE)", "Needs Correction (HOD)", "Needs Correction"):
		recipient = _clean(doc.get("pi_webmail")) if dt == "Project Registration" else None
	else:
		# Covers "Pending Other PI", "Pending Mentor Approval" (Project
		# Registration), "Pending PI Verification" (UC Request) — every
		# doctype/state pair recorded verbatim in SPECIFIC_APPROVER_MAP.
		recipient = _resolve_other_pi_or_mapped(doc, state)

	return _valid_recipient(recipient)


def resolve_put_back_recipient(doc, to_state):
	"""
	Recipient for a Put Back: the person who must act next, now that the
	document sits at `to_state`.

	  - `to_state` is "Draft" (or any state meaning "back to the applicant to
	    fix and resubmit", listed in OWNER_PUT_BACK_STATES): the document
	    owner — the applicant/PI/project-staff member who filed it.
	  - Otherwise: whoever resolve_pending_assignee names for `to_state` (the
	    new Head / PI / Other PI / Mentor it now waits on). If nobody
	    resolves, no email is sent — Put Back never falls back to "notify
	    everyone with the role" either.
	"""
	if to_state in OWNER_PUT_BACK_STATES:
		return _valid_recipient(doc.get("owner"))
	return resolve_pending_assignee(doc, to_state)


# Workflow states a Put Back can land on that mean "back to the applicant",
# across the doctypes observed to use them (Draft is universal; "Put Back"
# itself is a literal state name on IGF/ICSS/Recruitment/Loan Request/...).
OWNER_PUT_BACK_STATES = {"Draft", "Put Back"}


def _has_role(user, role):
	if not user:
		return False
	return bool(frappe.db.exists("Has Role", {"parent": user, "parenttype": "User", "role": role}))


def _clean(value):
	value = (value or "").strip()
	return value or None


def _valid_recipient(email):
	"""An enabled, real human user — never Administrator/Guest, never a
	disabled account. Fails closed: anything uncertain returns None."""
	email = _clean(email)
	if not email or email in ("Administrator", "Guest"):
		return None
	if not frappe.db.get_value("User", email, "enabled"):
		return None
	return email


__all__ = [
	"resolve_pending_assignee",
	"resolve_put_back_recipient",
	"OWNER_PUT_BACK_STATES",
]
