# Copyright (c) 2026, rndops and contributors
"""
Read-only "why is this employee's salary missing for this month" diagnosis.

It walks the same checks `commitPayment.salary_payment_data` applies, in the same order,
against this site's database, and reports the first one that fails. It never writes, never
posts to Mattermost and never calls the Accounts Portal.

The last step - the commit's status on the ledger - lives in the Accounts Portal, so it is
always reported as "not checked here".

Used by the Pragati chatbot (chatbot_assistant.chat); callable directly too:
    from rndopsapp.rndopsapp.salary_diagnosis import diagnose_salary
"""

import frappe
from frappe.utils import flt, getdate, today

from rndopsapp.rndopsapp import commitPayment as cp


def _check(step, ok, detail):
	"""ok: True passed, False failed, None could not be checked here."""
	return {"step": step, "ok": ok, "detail": detail}


def diagnose_salary(ps_emp_id, yyyy_month=None):
	"""Return {employee_id, month, checks, first_problem, conclusion, payments, not_checked}."""
	ps_emp_id = (ps_emp_id or "").strip()
	checks = []
	month_range = cp._get_month_range(yyyy_month) if yyyy_month else None

	def done(first_problem=None, conclusion="", payments=None):
		return {
			"employee_id": ps_emp_id,
			"month": yyyy_month,
			"checks": checks,
			"first_problem": first_problem,
			"conclusion": conclusion,
			"payments": payments or [],
			"not_checked": [
				"Status of the commit on the Accounts Portal ledger (the salary list only offers commits "
				f"in status {', '.join(cp.SALARY_COMMIT_STATUSES)})."
			],
		}

	# 1. staff record -------------------------------------------------------------------
	staff_rows = frappe.get_all(
		"Project Staff Details",
		filters={"ps_emp_id": ps_emp_id},
		fields=["name", "scr_id", "project_no", "workflow_state"],
	)
	if not staff_rows:
		checks.append(_check("staff_record", False, "No Project Staff Details record has this employee ID."))
		return done("staff_record", f"No staff record found for employee ID {ps_emp_id}.")
	staff = staff_rows[0]
	checks.append(_check(
		"staff_record", True,
		f"Project Staff Details found (project {staff.project_no}, state {staff.workflow_state}).",
	))

	# 2. resignation --------------------------------------------------------------------
	block = cp._resignation_block_message(ps_emp_id, yyyy_month)
	if block:
		checks.append(_check("resignation", False, block))
		return done("resignation", block)
	checks.append(_check("resignation", True, "No resignation blocks this month."))

	# 3. already staged for the month ---------------------------------------------------
	payments_info = cp._get_staff_salary_payments(ps_emp_id, staff.project_no)
	payments = [
		{k: p.get(k) for k in ("year_month", "status", "payment_status", "payment_amount")}
		for p in payments_info.get("months", [])
	]
	if yyyy_month and cp._salary_staging_has_ps_emp_id(ps_emp_id, yyyy_month):
		checks.append(_check("already_staged", True, f"Salary for {yyyy_month} is already staged."))
		return done(None, f"Salary for {yyyy_month} IS present in Salary Staging, so it was not skipped.", payments)
	checks.append(_check(
		"already_staged", True,
		f"No salary record for {yyyy_month} in Salary Staging." if yyyy_month
		else "No month was given, so the month-specific checks were skipped.",
	))

	# 4. tenure overlapping the month ---------------------------------------------------
	staff_doc = frappe.get_doc("Project Staff Details", staff.name)
	current_date = getdate(today())
	tenures, overlapping = [], []
	for t in staff_doc.get("table_ymed") or []:
		end = t.get("pstd_term_completion_date")
		if not end:
			continue
		end = getdate(end)
		tenures.append(f"{t.get('pstd_joining_date')} to {end}")
		if cp._tenure_overlap_days(t.get("pstd_joining_date"), end, current_date, month_range) is not None:
			overlapping.append(f"{t.get('pstd_joining_date')} to {end}")
	if not overlapping and staff_doc.get("ps_term_completion_date"):
		end = getdate(staff_doc.get("ps_term_completion_date"))
		tenures.append(f"{staff_doc.get('ps_joining_date')} to {end} (staff record)")
		if cp._tenure_overlap_days(staff_doc.get("ps_joining_date"), end, current_date, month_range) is not None:
			overlapping.append(f"{staff_doc.get('ps_joining_date')} to {end}")
	if not overlapping:
		msg = f"No tenure overlaps {yyyy_month or 'today'}. Tenures on record: {'; '.join(tenures) or 'none'}."
		checks.append(_check("tenure", False, msg))
		return done("tenure", msg, payments)
	detail = f"Tenure overlapping the month: {'; '.join(overlapping)}."
	gap = cp._get_salary_gap_for_month(staff_doc, yyyy_month)
	if gap:
		detail += f" Note: {gap['gap_days']} unpaid gap day(s) fall in this month, so it is part-paid."
	checks.append(_check("tenure", True, detail))

	# 5. funding source -----------------------------------------------------------------
	scr_id = staff.scr_id
	interview_id = frappe.db.get_value("Selection Committee Report", scr_id, "interview_id") if scr_id else None
	funding_doctype = funding_name = None
	if interview_id and frappe.db.exists("Recruitment Adhoc Contractual", interview_id):
		funding_doctype, funding_name = "Recruitment Adhoc Contractual", interview_id
		checks.append(_check("funding_source", True, f"Funded by Recruitment Adhoc Contractual {interview_id}."))
	else:
		project_ref = frappe.db.get_value("Project Registration", {"project_no": staff.project_no}, "name")
		mc = frappe.db.get_value(
			"Miscellaneous Commit", scr_id,
			["name", "module", "commit_decommit", "workflow_state", "project_number", "commit_amount"],
			as_dict=True,
		) if scr_id else None
		if not mc:
			msg = (
				f"scr_id '{scr_id}' is neither a Selection Committee Report with a Recruitment Adhoc "
				"Contractual nor a Miscellaneous Commit, so no funding source can be found."
			)
			checks.append(_check("funding_source", False, msg))
			return done("funding_source", msg, payments)
		problems = []
		if mc.workflow_state != "Approved":
			problems.append(f"workflow state is '{mc.workflow_state}', not Approved")
		if mc.module != "Recruitment Adhoc Contractual":
			problems.append(f"module is '{mc.module}', not Recruitment Adhoc Contractual")
		if mc.commit_decommit != "Commit":
			problems.append(f"type is '{mc.commit_decommit}', not Commit")
		if mc.project_number != project_ref:
			problems.append(f"project is {mc.project_number}, expected {project_ref}")
		if problems:
			msg = f"Miscellaneous Commit {mc.name} cannot be used: {'; '.join(problems)}."
			checks.append(_check("funding_source", False, msg))
			return done("funding_source", msg, payments)
		funding_doctype, funding_name = "Miscellaneous Commit", mc.name
		checks.append(_check(
			"funding_source", True,
			f"Migrated-employee fallback: Miscellaneous Commit {mc.name} (Approved, amount {flt(mc.commit_amount):,.0f}).",
		))

	# 6. commit balance -----------------------------------------------------------------
	committed = flt(frappe.db.get_value(funding_doctype, funding_name, "commit_amount")) if funding_doctype == "Miscellaneous Commit" else None
	if committed:
		staged_total = flt(payments_info.get("total_staged_amount"))
		remaining = committed - staged_total
		checks.append(_check(
			"commit_balance", remaining > 0,
			f"Committed {committed:,.0f}, staged so far {staged_total:,.0f}, remaining {remaining:,.0f}."
			" (Approximate: counts this employee's staged payments only.)",
		))
		if remaining <= 0:
			return done("commit_balance", "The commit has no balance left for another month.", payments)
	else:
		checks.append(_check("commit_balance", None, "Commit amount is not stored locally for this funding source."))

	# 7. ledger -------------------------------------------------------------------------
	checks.append(_check(
		"ledger_status", None,
		"Not checked from here. All local checks passed, so if the employee is still missing the likely cause is "
		"the commit's status on the Accounts Portal (or what the Salary Module requested that day).",
	))
	return done(
		None,
		"Every check that can be made locally passes, so nothing in this system excludes the employee. "
		"The remaining possibility is the ledger status of the commit, or the list that was requested at the time.",
		payments,
	)
