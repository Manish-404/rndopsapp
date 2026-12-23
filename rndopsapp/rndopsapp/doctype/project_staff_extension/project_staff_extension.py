# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

import json

from rndopsapp.rndopsapp.form_fields import get_dynamic_form_data
from rndopsapp.rndopsapp.working_days import add_working_days
import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils.html_utils import sanitize_html
from rndopsapp.rndopsapp.role_delegation.context import guarded_action
from rndopsapp.rndopsapp.date_validation import validate_date_year


# ── Extension eligibility policy (IIT-G) ──────────────────────────────────────
# 1. Apply only within the last APPLICATION_WINDOW_MONTHS of the term completion date.
# 2. Total service may not exceed MAX_TOTAL_SERVICE_MONTHS.
# 3. Max grantable extension = MAX_TOTAL_SERVICE_MONTHS - months already worked.
MAX_TOTAL_SERVICE_MONTHS = 33
APPLICATION_WINDOW_MONTHS = 1


def extract_eval_expression(expression):
	"""
	Extracts the JavaScript expression from a Frappe 'eval:' string.
	Returns the expression without 'eval:' prefix for frontend evaluation.
	"""
	if not expression:
		return None
	
	expression = str(expression).strip()
	
	if expression.startswith("eval:"):
		return expression[5:].strip()
	
	return expression


class ProjectStaffExtension(Document):
	def validate(self):
		self.set_fields_from_project_staff_details()
		self.refresh_new_tenure_preview()
		self.validate_project_staff_dates()

	def validate_project_staff_dates(self):
		date_fields = {
			"ex_doj": _("Date of Joining"),
			"ex_date_of_expiry": _("Date of Expiry of Tenure"),
			"ex_last_ex_date": _("Date of Last Extension"),
			"ex_computed_new_joining_date": _("System Suggested New Term Start Date"),
			"ex_computed_new_completion_date": _("System Suggested New Term Completion Date"),
			"ex_final_new_joining_date": _("Final New Term Start Date"),
			"ex_final_new_completion_date": _("Final New Term Completion Date"),
		}
		for fieldname, label in date_fields.items():
			validate_date_year(self.get(fieldname), label)

	def before_update_after_submit(self):
		# In the installed Frappe version validate() does not run for updates
		# after submit; only before_update_after_submit() runs before the
		# allow_on_submit field checks.
		self.validate_project_staff_dates()

	def before_submit(self):
		# Fires on the applicant's initial submission (docstatus 0 -> 1), which in
		# this workflow is the Draft -> Pending PI Approval transition, as well as
		# the direct-submit fallback. Enforce applicant eligibility here so no
		# submission path (workflow action or raw submit) can bypass it.
		self.validate_applicant_eligibility()

	# ── Eligibility policy helpers ────────────────────────────────────────────
	def get_service_context(self):
		"""Return (total_months_worked, current_term_completion_date) from the
		linked Project Staff Details tenure rows. Falls back to values stored on
		this document when tenure history is unavailable."""
		from frappe.utils import getdate

		total_months = 0
		term_completion = getdate(self.ex_date_of_expiry) if self.ex_date_of_expiry else None

		ps_details_name = None
		if self.ex_emp_id:
			ps_details_name = frappe.db.get_value(
				"Project Staff Details", {"ps_emp_id": self.ex_emp_id}, "name"
			)
		if ps_details_name:
			parent_doc = frappe.get_doc("Project Staff Details", ps_details_name)
			tenures = parent_doc.get("table_ymed") or []
			valid_tenures = [t for t in tenures if t.pstd_joining_date and t.pstd_term_completion_date]
			if valid_tenures:
				sorted_tenures = sorted(valid_tenures, key=lambda x: getdate(x.pstd_joining_date))
				for t in sorted_tenures:
					d1 = getdate(t.pstd_joining_date)
					d2 = getdate(t.pstd_term_completion_date)
					days = (d2 - d1).days + 1
					total_months += round(days / 30.437)
				term_completion = getdate(sorted_tenures[-1].pstd_term_completion_date)

		# Fallback to the applicant-entered months when no tenure history exists.
		if total_months == 0 and self.ex_no_of_mon_worked:
			try:
				total_months = int(float(self.ex_no_of_mon_worked))
			except (ValueError, TypeError):
				pass

		return total_months, term_completion

	def _validate_application_window(self, term_completion):
		"""Rule 1: apply only within the last APPLICATION_WINDOW_MONTHS of the
		(current/new) term completion date."""
		from frappe.utils import getdate, add_months, today, formatdate

		if not term_completion:
			return  # Can't determine the term completion date — don't block.
		window_open = add_months(getdate(term_completion), -APPLICATION_WINDOW_MONTHS)
		if getdate(today()) < getdate(window_open):
			frappe.throw(_(
				"You can apply for an extension only within the last {0} month of your "
				"term completion date ({1}). The application window opens on {2}."
			).format(APPLICATION_WINDOW_MONTHS, formatdate(term_completion), formatdate(window_open)))

	def _validate_service_cap(self, total_months):
		"""Rule 2: total service may not exceed MAX_TOTAL_SERVICE_MONTHS."""
		if total_months > MAX_TOTAL_SERVICE_MONTHS:
			frappe.throw(_(
				"You have already completed {0} months of service, which exceeds the "
				"maximum permissible {1} months. No further extension can be applied for."
			).format(total_months, MAX_TOTAL_SERVICE_MONTHS))
		if total_months >= MAX_TOTAL_SERVICE_MONTHS:
			frappe.throw(_(
				"You have completed the maximum permissible service period of {0} months. "
				"No further extension can be applied for."
			).format(MAX_TOTAL_SERVICE_MONTHS))

	def validate_period_cap(self, period, total_months, label):
		"""Rule 3: months_worked + granted period may not exceed the cap."""
		if period in (None, ""):
			return
		try:
			period_int = int(float(period))
		except (ValueError, TypeError):
			frappe.throw(_("Invalid extension period: {0}").format(period))
		max_allowed = max(0, MAX_TOTAL_SERVICE_MONTHS - total_months)
		if period_int > max_allowed:
			frappe.throw(_(
				"The extension {0} ({1} months) cannot exceed the maximum of {2} month(s) "
				"({3} - {4} already worked). Total service cannot exceed {3} months."
			).format(label, period_int, max_allowed, MAX_TOTAL_SERVICE_MONTHS, total_months))

	def validate_applicant_eligibility(self):
		"""Applicant-stage gate: window + service cap + sought-period cap."""
		total_months, term_completion = self.get_service_context()
		self._validate_application_window(term_completion)
		self._validate_service_cap(total_months)
		self.validate_period_cap(self.ex_period, total_months, _("sought"))

	def set_fields_from_project_staff_details(self):
		if self.ex_emp_id:
			ps_details_name = frappe.db.get_value("Project Staff Details", {"ps_emp_id": self.ex_emp_id}, "name")
			if ps_details_name:
				doc = frappe.get_doc("Project Staff Details", ps_details_name)
				self.ex_last_ex_date = doc.get_date_of_last_extension()

				# Get current details from the newest/latest row
				tenures = doc.get("table_ymed") or []
				valid_tenures = [t for t in tenures if t.pstd_joining_date]
				if valid_tenures:
					from frappe.utils import getdate
					sorted_tenures = sorted(valid_tenures, key=lambda x: getdate(x.pstd_joining_date))
					latest_tenure = sorted_tenures[-1]

					self.ex_doj = doc.ps_joining_date or sorted_tenures[0].pstd_joining_date
					self.ex_date_of_expiry = latest_tenure.pstd_term_completion_date
					self.ex_current_basic = latest_tenure.pstd_basic_salary

	def refresh_new_tenure_preview(self):
		"""Recompute the system-suggested new term dates whenever the
		staff-allowed period changes, and default the editable "final" dates to
		that suggestion the first time — once the staff (or HR) has edited the
		final dates, later re-saves no longer overwrite their edit."""
		if not self.ex_period_staff or not self.ex_emp_id:
			return
		try:
			preview = self.compute_new_tenure_preview()
		except frappe.ValidationError:
			return  # e.g. no tenure history yet — nothing to preview.

		self.ex_computed_new_joining_date = preview["new_joining_date"]
		self.ex_computed_new_completion_date = preview["new_completion_date"]

		if not self.ex_final_new_joining_date:
			self.ex_final_new_joining_date = preview["new_joining_date"]
		if not self.ex_final_new_completion_date:
			self.ex_final_new_completion_date = preview["new_completion_date"]

	def compute_new_tenure_preview(self, period=None, increment=None):
		"""Dry-run computation (no DB writes) of the new tenure start/end dates
		and basic salary that granting `period` months of extension would
		produce, based on this employee's current tenure history. Falls back to
		the staff-approval fields on this doc when period/increment are not
		passed explicitly. Used both to populate the read-only "system
		suggested" fields and by the standalone preview API."""
		if not self.ex_emp_id:
			frappe.throw(_("Employee Id is required to compute the new tenure preview."))
		period = period if period not in (None, "") else self.ex_period_staff
		increment = increment if increment not in (None, "") else self.increment_by_staff
		return compute_new_tenure(self.ex_emp_id, period, increment)

	def auto_create_tenure_record(self):
		"""Called once, at the moment this extension reaches Approved. Locks in
		the final new-term dates/salary on this doc and appends the new term's row
		to the Project Staff Details tenure table (table_ymed) straight away.
		The parent's current-term fields (joining / completion date, basic) are
		what the Salary Module reads, so they switch to the new term only once the
		CURRENT term has ended: immediately if it already has, otherwise via
		apply_pending_project_staff_extensions(), the daily scheduled job.
		"""
		from frappe.utils import getdate, today

		if not self.ex_emp_id:
			return

		if self.tenure_row_created:
			# Already rolled over (idempotency guard — e.g. a duplicate workflow
			# action replay should never append a second tenure row).
			return

		if not self.ex_period_staff:
			frappe.throw(_("Period Of Re-Engagement/Extension Allowed by Staff (ex_period_staff) is required to calculate Term Completion Date."))

		preview = self.compute_new_tenure_preview()
		validate_date_year(preview["new_joining_date"], _("New Joining Date"))
		validate_date_year(preview["new_completion_date"], _("New Term Completion Date"))

		# Rule 3 (final guard): the staff-allowed period cannot push total service
		# beyond the cap. total_months here is the prior service (new row not yet added).
		self.validate_period_cap(self.ex_period_staff, preview["total_months_worked"], _("allowed by Staff"))

		# The staff-facing dashboard shows these system-suggested dates and lets
		# the applicant/HR edit them before approval; the edited value (if any)
		# takes precedence over the computed one.
		self.db_set("ex_computed_new_joining_date", preview["new_joining_date"])
		self.db_set("ex_computed_new_completion_date", preview["new_completion_date"])

		new_joining_date = self.ex_final_new_joining_date or preview["new_joining_date"]
		new_term_completion_date = self.ex_final_new_completion_date or preview["new_completion_date"]
		validate_date_year(new_joining_date, _("New Joining Date"))
		validate_date_year(new_term_completion_date, _("New Term Completion Date"))
		new_basic_salary = preview["new_basic_salary"]

		# Lock these onto the extension doc regardless of whether the rollover
		# is applied now or deferred, so they're final from the moment of Approval.
		self.db_set("ex_current_basic", new_basic_salary)
		self.db_set("ex_final_new_joining_date", new_joining_date)
		self.db_set("ex_final_new_completion_date", new_term_completion_date)

		current_term_end = getdate(self.ex_date_of_expiry) if self.ex_date_of_expiry else None
		if current_term_end and getdate(today()) < current_term_end:
			# Current term still running: record the new term in the tenure table
			# now, but leave the parent's current-term fields on the running term.
			# apply_pending_project_staff_extensions() switches them once it ends.
			self._append_tenure_row(new_joining_date, new_term_completion_date, new_basic_salary)
			frappe.msgprint(
				_(
					"Extension approved. The new term ({1} to {2}) has been added to the "
					"employee's tenure details; the current term runs until {0}, after "
					"which it becomes the employee's current term automatically."
				).format(frappe.utils.formatdate(current_term_end), frappe.utils.formatdate(new_joining_date), frappe.utils.formatdate(new_term_completion_date)),
				alert=True,
				indicator="blue",
			)
			return

		self._apply_tenure_to_project_staff_details(new_joining_date, new_term_completion_date, new_basic_salary)

	def _get_project_staff_details(self):
		ps_details_name = frappe.db.get_value("Project Staff Details", {"ps_emp_id": self.ex_emp_id}, "name")
		if not ps_details_name:
			frappe.throw(_("No Project Staff Details record found for Employee Id {0}.").format(self.ex_emp_id))
		return frappe.get_doc("Project Staff Details", ps_details_name)

	def _append_tenure_row(self, new_joining_date, new_term_completion_date, new_basic_salary):
		"""Appends the approved new term to the tenure table (table_ymed) — once.
		Does not touch the parent's current-term fields."""
		if self.tenure_row_created:
			return
		parent_doc = self._get_project_staff_details()
		self._add_tenure_row(parent_doc, new_joining_date, new_term_completion_date, new_basic_salary)
		parent_doc.flags.ignore_permissions = True
		parent_doc.save()
		self.db_set("tenure_row_created", 1)

	def _apply_tenure_to_project_staff_details(self, new_joining_date, new_term_completion_date, new_basic_salary):
		"""Makes the approved new term the employee's current term: appends its
		tenure row (if not already appended at approval) and switches the parent's
		current-term fields to it. Only call this once the current term has
		actually ended — see auto_create_tenure_record() and
		apply_pending_project_staff_extensions()."""
		parent_doc = self._get_project_staff_details()
		if not self.tenure_row_created:
			self._add_tenure_row(parent_doc, new_joining_date, new_term_completion_date, new_basic_salary)

		parent_doc.ps_basic_salary = new_basic_salary

		# The parent doc's top-level joining/term-completion dates are what every
		# other module (Salary Module included) reads directly — without this,
		# an approved extension only shows up inside table_ymed and everything
		# else keeps displaying the stale pre-extension date.
		parent_doc.ps_joining_date = new_joining_date
		parent_doc.ps_term_completion_date = new_term_completion_date

		# Record the committee that authorized this extension on the parent
		# record too, mirroring how scr_id is set at initial joining — so the
		# most recent extension's committee is always the one on file.
		if self.ex_scr_id:
			parent_doc.scr_id = self.ex_scr_id

		parent_doc.flags.ignore_permissions = True
		parent_doc.save()

		if not self.tenure_row_created:
			self.db_set("tenure_row_created", 1)

	def _add_tenure_row(self, parent_doc, new_joining_date, new_term_completion_date, new_basic_salary):
		parent_doc.append("table_ymed", {
			"pstd_joining_date": new_joining_date,
			"pstd_term_completion_date": new_term_completion_date,
			"pstd_basic_salary": new_basic_salary,
			"pstd_increment": self.increment_by_staff or None,
			"pstd_extension_sought": self.ex_period_staff or self.ex_period,
			"pstd_pi_extension_sought": self.ex_period_pi,
			"pstd_staff_extension_sought": self.ex_period_staff,
			"pstd_scr_id": self.ex_scr_id or None,
		})


def apply_pending_project_staff_extensions():
	"""Daily scheduled job. For Approved/Completed extensions whose current term
	was still running at approval and has now ended, makes the new term the
	employee's current term on Project Staff Details. Covers both extensions
	whose tenure row was appended at approval (parent still on the old term)
	and older ones approved before rows were appended up front (no row yet)."""
	from frappe.utils import getdate, today

	candidates = frappe.get_all(
		"Project Staff Extension",
		filters={
			"workflow_state": ["in", ["Approved", "Completed"]],
			"ex_date_of_expiry": ["<=", today()],
			"ex_final_new_joining_date": ["is", "set"],
			"ex_final_new_completion_date": ["is", "set"],
		},
		fields=["name", "ex_emp_id", "ex_date_of_expiry", "tenure_row_created"],
	)
	pending = []
	for c in candidates:
		if not c.tenure_row_created:
			pending.append(c.name)
			continue
		# Row already appended: switch only while the parent still points at the
		# term this extension followed (once switched, or corrected, it no longer does).
		parent_end = frappe.db.get_value(
			"Project Staff Details", {"ps_emp_id": c.ex_emp_id}, "ps_term_completion_date"
		)
		if parent_end and getdate(parent_end) == getdate(c.ex_date_of_expiry):
			pending.append(c.name)

	for name in pending:
		try:
			doc = frappe.get_doc("Project Staff Extension", name)
			doc._apply_tenure_to_project_staff_details(
				doc.ex_final_new_joining_date,
				doc.ex_final_new_completion_date,
				doc.ex_current_basic,
			)
			frappe.db.commit()
		except Exception:
			frappe.db.rollback()
			frappe.log_error(frappe.get_traceback(), "Project Staff Extension Rollover Error")


def _safe_float(val):
	if val is None or val == "":
		return 0.0
	try:
		return float(str(val).replace(",", "").strip())
	except (ValueError, TypeError):
		return 0.0


def compute_new_tenure(ex_emp_id, period, increment=None):
	"""Pure computation (no DB writes): returns the new tenure start date, end
	date, and basic salary that would result from granting `period` months of
	extension to the employee `ex_emp_id`, based on their current Project
	Staff Details tenure history. Shared by the doc's own approval-time logic
	and by the standalone preview API used for the staff dashboard."""
	from frappe.utils import getdate, add_days, add_months

	if not ex_emp_id:
		frappe.throw(_("Employee Id is required."))
	if period in (None, ""):
		frappe.throw(_("Extension period (in months) is required."))

	try:
		extension_period = int(float(period))
	except (ValueError, TypeError):
		frappe.throw(_("Invalid Extension Period: {0}").format(period))

	ps_details_name = frappe.db.get_value("Project Staff Details", {"ps_emp_id": ex_emp_id}, "name")
	if not ps_details_name:
		frappe.throw(_("Project Staff Details not found for Employee ID {0}").format(ex_emp_id))

	parent_doc = frappe.get_doc("Project Staff Details", ps_details_name)
	tenures = parent_doc.get("table_ymed") or []
	valid_tenures = [t for t in tenures if t.pstd_joining_date and t.pstd_term_completion_date]
	if not valid_tenures and parent_doc.get("ps_joining_date") and parent_doc.get("ps_term_completion_date"):
		# No tenure history rows yet: fall back to the staff record's own current term.
		valid_tenures = [
			frappe._dict(
				pstd_joining_date=parent_doc.ps_joining_date,
				pstd_term_completion_date=parent_doc.ps_term_completion_date,
				pstd_basic_salary=parent_doc.get("ps_basic_salary"),
			)
		]
	if not valid_tenures:
		frappe.throw(_("No existing tenure records found in Project Staff Details."))

	sorted_tenures = sorted(valid_tenures, key=lambda x: getdate(x.pstd_joining_date))

	# Step 1: Calculate Total Months Worked
	total_months = 0
	for t in sorted_tenures:
		d1 = getdate(t.pstd_joining_date)
		d2 = getdate(t.pstd_term_completion_date)
		days = (d2 - d1).days + 1
		total_months += round(days / 30.437)

	# Step 2: Determine New Joining Date. Term gap is 3 working days when total
	# months worked so far is a multiple of 11, otherwise 1 working day —
	# working days skip weekends and institute holidays (see working_days.py).
	latest_tenure = sorted_tenures[-1]
	latest_term_completion = getdate(latest_tenure.pstd_term_completion_date)
	gap_days = 3 if (total_months > 0 and total_months % 11 == 0) else 1
	new_joining_date = add_working_days(latest_term_completion, gap_days)

	# Step 3: Calculate New Term Completion Date based on the granted period
	new_term_completion_date = add_days(add_months(new_joining_date, extension_period), -1)

	# Step 4: Calculate New Basic Salary: (Basic in previous tenure row) + increment
	prev_basic_val = _safe_float(
		latest_tenure.pstd_basic_salary or getattr(parent_doc, "ps_basic_salary", None)
	)
	increment_val = _safe_float(increment)
	calc_basic = prev_basic_val + increment_val
	new_basic_salary = int(calc_basic) if calc_basic.is_integer() else round(calc_basic, 2)

	return {
		"total_months_worked": total_months,
		"gap_days": gap_days,
		"new_joining_date": new_joining_date,
		"new_completion_date": new_term_completion_date,
		"prev_basic_salary": prev_basic_val,
		"new_basic_salary": new_basic_salary,
	}


@frappe.whitelist()
def preview_new_tenure(ex_emp_id, period, increment=None):
	"""Dry-run preview (no DB writes) for the staff dashboard: as the staff
	member types in a number of months (and optional increment), this returns
	the probable new tenure start date, end date, and basic salary so it can
	be displayed before the extension is submitted/approved."""
	return compute_new_tenure(ex_emp_id, period, increment)


def _get_applicant_staff_details(ext_doc):
	ps_details_name = frappe.db.get_value("Project Staff Details", {"ps_emp_id": ext_doc.ex_emp_id}, "name")
	if not ps_details_name:
		frappe.throw(_("Project Staff Details not found for Employee ID {0}").format(ext_doc.ex_emp_id))
	return frappe.get_doc("Project Staff Details", ps_details_name)


def _serialize_tenures(parent_doc):
	from frappe.utils import getdate

	tenures = [t for t in (parent_doc.get("table_ymed") or []) if t.pstd_joining_date]
	tenures.sort(key=lambda t: getdate(t.pstd_joining_date))
	return [
		{
			"name": t.name,
			"joining_date": str(t.pstd_joining_date) if t.pstd_joining_date else None,
			"term_completion_date": str(t.pstd_term_completion_date) if t.pstd_term_completion_date else None,
			"basic_salary": t.pstd_basic_salary,
		}
		for t in tenures
	]


def _can_act_on_staff_stage(ext_doc):
	"""True when the session user may act on this extension at 'Pending Staff
	Approval' — the same role rule the workflow transitions use."""
	if (ext_doc.workflow_state or "Draft") != "Pending Staff Approval":
		return False
	return _has_staff_stage_role()


def _has_staff_stage_role():
	"""True when the session user holds a role allowed on the 'Pending Staff
	Approval' workflow transitions (i.e. R&D Staff), or is a System Manager."""
	user_roles = frappe.get_roles(frappe.session.user)
	if "System Manager" in user_roles:
		return True
	workflow_name = frappe.db.get_value(
		"Workflow", {"document_type": "Project Staff Extension", "is_active": 1}, "name"
	)
	if not workflow_name:
		return False
	for t in frappe.get_doc("Workflow", workflow_name).transitions:
		if t.state != "Pending Staff Approval":
			continue
		allowed_roles = t.get("allowed") or []
		if isinstance(allowed_roles, str):
			allowed_roles = [allowed_roles]
		if any(role in user_roles for role in allowed_roles):
			return True
	return False


@frappe.whitelist()
def get_applicant_tenures(docname):
	"""Tenure history (table_ymed of the applicant's Project Staff Details) for an
	extension document, oldest first. Reviewers need this because their own
	get_my_basic_details describes themselves, not the applicant."""
	ext_doc = frappe.get_doc("Project Staff Extension", docname)
	can_edit = _can_act_on_staff_stage(ext_doc)
	if ext_doc.owner != frappe.session.user and not can_edit and not ext_doc.has_permission("read"):
		frappe.throw(_("Not permitted to view this tenure history."), frappe.PermissionError)
	return {
		"tenures": _serialize_tenures(_get_applicant_staff_details(ext_doc)),
		"can_edit": can_edit,
	}


@frappe.whitelist()
def update_applicant_tenures(docname, tenures):
	"""Staff-only correction of the joining / completion dates of existing tenure
	rows. Allowed only while the extension is at 'Pending Staff Approval' and the
	user may act on that stage; rows are matched by child row name."""
	from frappe.utils import getdate

	ext_doc = frappe.get_doc("Project Staff Extension", docname)
	if not _can_act_on_staff_stage(ext_doc):
		frappe.throw(
			_("Tenure details can only be edited by R&D Staff at the Staff Approval stage."),
			frappe.PermissionError,
		)

	if isinstance(tenures, str):
		tenures = json.loads(tenures)
	updates = [row for row in (tenures or []) if row.get("name")]

	parent_doc = _get_applicant_staff_details(ext_doc)
	rows_by_name = {t.name: t for t in (parent_doc.get("table_ymed") or [])}
	changed_names = set()

	# The row the parent's current-term fields mirror, found before any edit. Usually
	# the latest row, but not while an approved extension's future term (appended at
	# approval) is waiting for the current term to end.
	def _same(a, b):
		return bool(a) and bool(b) and getdate(a) == getdate(b)

	current_row = next(
		(
			t for t in rows_by_name.values()
			if _same(t.pstd_joining_date, parent_doc.ps_joining_date)
			and _same(t.pstd_term_completion_date, parent_doc.ps_term_completion_date)
		),
		None,
	)

	for idx, upd in enumerate(updates, start=1):
		row = rows_by_name.get(upd["name"])
		if not row:
			frappe.throw(_("Tenure row {0} not found.").format(idx))
		joining = upd.get("joining_date")
		completion = upd.get("term_completion_date")
		if not joining or not completion:
			frappe.throw(_("Term {0}: both Date of Joining and Term Completion Date are required.").format(idx))
		if getdate(completion) < getdate(joining):
			frappe.throw(_("Term {0}: Term Completion Date cannot be before Date of Joining.").format(idx))
		if getdate(joining) != getdate(row.pstd_joining_date) or (
			not row.pstd_term_completion_date or getdate(completion) != getdate(row.pstd_term_completion_date)
		):
			changed_names.add(row.name)
		row.pstd_joining_date = joining
		row.pstd_term_completion_date = completion

	# Terms must not overlap once sorted by joining date.
	dated = sorted(
		(t for t in rows_by_name.values() if t.pstd_joining_date and t.pstd_term_completion_date),
		key=lambda t: getdate(t.pstd_joining_date),
	)
	for prev, nxt in zip(dated, dated[1:]):
		if getdate(nxt.pstd_joining_date) <= getdate(prev.pstd_term_completion_date):
			frappe.throw(
				_("Tenure terms overlap: a term starting {0} begins on or before the previous term ends ({1}).").format(
					nxt.pstd_joining_date, prev.pstd_term_completion_date
				)
			)

	if not changed_names:
		return {"tenures": _serialize_tenures(parent_doc), "can_edit": True}

	# The parent's top-level joining / term-completion dates mirror the current
	# term (the Salary Module reads them directly) — so sync them only when the
	# edited row is that term. Edits to other terms touch only their own row.
	if current_row is None and dated:
		current_row = dated[-1]
	latest_changed = current_row is not None and current_row.name in changed_names
	if latest_changed:
		parent_doc.ps_joining_date = current_row.pstd_joining_date
		parent_doc.ps_term_completion_date = current_row.pstd_term_completion_date

	parent_doc.flags.ignore_permissions = True
	parent_doc.save()
	# The extension's own current-term dates follow the latest term too.
	if latest_changed:
		ext_doc.db_set(
			{
				"ex_doj": current_row.pstd_joining_date,
				"ex_date_of_expiry": current_row.pstd_term_completion_date,
			},
			update_modified=False,
		)
	ext_doc.add_comment("Info", sanitize_html(_("Tenure details corrected by {0}.").format(frappe.session.user)))
	frappe.db.commit()
	return {
		"tenures": _serialize_tenures(parent_doc),
		"can_edit": True,
		"ex_doj": str(ext_doc.ex_doj or ""),
		"ex_date_of_expiry": str(ext_doc.ex_date_of_expiry or ""),
	}


# ── Extension / Re-engagement office order ────────────────────────────────────
# Issued by R&D Staff from the Task Registry once an extension is Approved. The
# staff edits the generated order and prints it; the edited copy and who printed
# it (and when) are recorded on the extension.
ORDER_TYPE_EXTENSION = "Extension"
ORDER_TYPE_REENGAGEMENT = "Re-engagement"
# Workflow: Approved --(Print Ext.Order, staff, RnD)--> Completed. The transition is
# applied by save_extension_order on the first print, never from the Actions menu.
STATE_APPROVED = "Approved"
STATE_COMPLETED = "Completed"
ORDER_PRINT_STATES = (STATE_APPROVED, STATE_COMPLETED)


def _get_order_doc(docname):
	ext_doc = frappe.get_doc("Project Staff Extension", docname)
	if not _has_staff_stage_role():
		frappe.throw(_("Only R&D Staff can issue extension orders."), frappe.PermissionError)
	if (ext_doc.workflow_state or "") not in ORDER_PRINT_STATES:
		frappe.throw(_("An order can be issued only after the extension is Approved."))
	return ext_doc


def _order_print_action():
	"""Name of the Approved -> Completed transition in the active workflow."""
	workflow_name = frappe.db.get_value(
		"Workflow", {"document_type": "Project Staff Extension", "is_active": 1}, "name"
	)
	if not workflow_name:
		return None
	return frappe.db.get_value(
		"Workflow Transition",
		{"parent": workflow_name, "state": STATE_APPROVED, "next_state": STATE_COMPLETED},
		"action",
	)


def _extension_order_context(ext_doc):
	"""Everything the order letter needs. Re-engagement when the months completed
	BEFORE this new term is a multiple of 11 (same rule as the legacy checkGap and
	compute_new_tenure's 3-working-day gap); otherwise an extension."""
	from frappe.utils import getdate

	psd = _get_applicant_staff_details(ext_doc)
	new_joining = ext_doc.ex_final_new_joining_date or ext_doc.ex_computed_new_joining_date
	new_completion = ext_doc.ex_final_new_completion_date or ext_doc.ex_computed_new_completion_date

	# Terms before this extension's new term — the new term's own row may or may
	# not exist yet (it is appended on approval / by the scheduler).
	prior = sorted(
		(
			t for t in (psd.get("table_ymed") or [])
			if t.pstd_joining_date and t.pstd_term_completion_date
			and (not new_joining or getdate(t.pstd_joining_date) < getdate(new_joining))
		),
		key=lambda t: getdate(t.pstd_joining_date),
	)
	total_months = sum(
		round(((getdate(t.pstd_term_completion_date) - getdate(t.pstd_joining_date)).days + 1) / 30.437)
		for t in prior
	)
	is_reengagement = total_months > 0 and total_months % 11 == 0

	increment = _safe_float(ext_doc.increment_by_staff or ext_doc.increment_by_pi)
	new_row = next(
		(
			t for t in (psd.get("table_ymed") or [])
			if new_joining and t.pstd_joining_date and getdate(t.pstd_joining_date) == getdate(new_joining)
		),
		None,
	)
	if new_row and new_row.pstd_basic_salary:
		new_basic = _safe_float(new_row.pstd_basic_salary)
	else:
		prev_basic = _safe_float((prior[-1].pstd_basic_salary if prior else None) or psd.ps_basic_salary)
		new_basic = prev_basic + increment

	project_no = ext_doc.ex_proj_no or psd.project_no
	pr = (
		frappe.db.get_value(
			"Project Registration", {"project_no": project_no},
			["project_title", "principal_investigator_name", "pi_userid", "pi_webmail"], as_dict=True,
		)
		if project_no else None
	) or {}
	pi_user = pr.get("pi_userid") or pr.get("pi_webmail")
	pi_name = (
		pr.get("principal_investigator_name")
		or (frappe.db.get_value("User", pi_user, "full_name") if pi_user else None)
		or pi_user
		or ""
	)
	department = (
		frappe.db.get_value("Department_prornd", psd.ps_department, "dept_name") if psd.ps_department else None
	) or ext_doc.department or psd.ps_department or ""

	def _num(v):
		return int(v) if float(v).is_integer() else round(v, 2)

	order_no = ext_doc.get("ex_order_no") or ""

	return {
		"order_type": ORDER_TYPE_REENGAGEMENT if is_reengagement else ORDER_TYPE_EXTENSION,
		"total_months_completed": total_months,
		"order_no": order_no,
		# Prefix only — ex_order_no already holds the full "<project no>/<number>".
		"ref": f"{project_no or ''}/",
		"staff_name": ext_doc.ex_name or " ".join(
			p for p in (psd.ps_first_name, psd.ps_middle_name, psd.ps_last_name) if p
		),
		"emp_id": ext_doc.ex_emp_id,
		"gender": psd.ps_gender or "",
		"designation": ext_doc.ex_designation or psd.ps_designation or "",
		"project_no": project_no or "",
		"project_title": pr.get("project_title") or ext_doc.ex_proj_name or "",
		"pi_name": pi_name,
		"department": department,
		"from_date": str(new_joining) if new_joining else "",
		"to_date": str(new_completion) if new_completion else "",
		"basic": _num(new_basic),
		"increment": _num(increment),
		"hra": psd.ps_hra or "",
		"medical": psd.ps_ma or "",
	}


@frappe.whitelist()
def get_extension_order(docname):
	"""Data for the order editor: the generated context, plus the staff's last
	saved (edited) copy of the order if any."""
	ext_doc = _get_order_doc(docname)
	return {
		"context": _extension_order_context(ext_doc),
		"order_html": ext_doc.get("ex_order_html") or "",
		"order_no": ext_doc.get("ex_order_no") or "",
		"order_printed": bool(ext_doc.get("ex_order_printed")),
		"workflow_state": ext_doc.workflow_state,
	}


@frappe.whitelist()
def save_extension_order(docname, order_html, order_type=None, mark_printed=0, order_no=None):
	"""Store the staff-edited order and its order number. With mark_printed=1 it
	is also recorded as printed (by whom and when); an order number is required
	for that and must be unique across extensions. The first print of an Approved
	extension moves it to Completed (the workflow's Print Ext.Order step)."""
	from frappe.utils import cint, now_datetime

	ext_doc = _get_order_doc(docname)
	values = {"ex_order_html": sanitize_html(order_html or "")}
	if order_type in (ORDER_TYPE_EXTENSION, ORDER_TYPE_REENGAGEMENT):
		values["ex_order_type"] = order_type

	if order_no is not None:
		order_no = order_no.strip()
		if order_no and frappe.db.exists(
			"Project Staff Extension", {"ex_order_no": order_no, "name": ("!=", ext_doc.name)}
		):
			frappe.throw(_("Order Number {0} is already used by another extension.").format(order_no))
		values["ex_order_no"] = order_no
	if cint(mark_printed) and not values.get("ex_order_no", ext_doc.get("ex_order_no")):
		frappe.throw(_("Enter the Extension Order Number before printing the order."))
	completing = cint(mark_printed) and ext_doc.workflow_state == STATE_APPROVED
	if cint(mark_printed):
		values.update({
			"ex_order_printed": 1,
			"ex_order_printed_on": now_datetime(),
			"ex_order_printed_by": frappe.session.user,
		})
	if completing:
		# Already submitted (Approved and Completed are both doc_status 1), so only
		# the state changes.
		values["workflow_state"] = STATE_COMPLETED
	ext_doc.db_set(values)
	if completing:
		ext_doc.add_comment(
			"Workflow",
			sanitize_html(f"[{_order_print_action() or 'Print Ext.Order'}] {_('Extension order printed.')}"),
		)
	if cint(mark_printed):
		ext_doc.add_comment(
			"Info", sanitize_html(_("{0} order printed by {1}.").format(
				values.get("ex_order_type") or ext_doc.get("ex_order_type") or ORDER_TYPE_EXTENSION,
				frappe.session.user,
			))
		)
	frappe.db.commit()
	return {
		"status": "success",
		"order_printed": bool(cint(mark_printed)),
		"workflow_state": ext_doc.workflow_state,
	}


# Roles that review extensions and may read the issued order (R&D Staff is covered by
# _has_staff_stage_role).
ORDER_VIEWER_ROLES = {
	"Ado_RnD",
	"Hos, RnD (Head of Section, RnD)",
	"Dean, RnD",
	"Director",
}


def _can_view_issued_order(ext_doc):
	"""Reviewers, the applicant (owner) and the project's PI may read an issued order."""
	user = frappe.session.user
	if _has_staff_stage_role() or ORDER_VIEWER_ROLES & set(frappe.get_roles(user)):
		return True
	if ext_doc.owner == user or frappe.has_permission("Project Staff Extension", "read", ext_doc):
		return True
	if ext_doc.ex_proj_no:
		pi = frappe.db.get_value(
			"Project Registration", {"project_no": ext_doc.ex_proj_no}, ["pi_userid", "pi_webmail"], as_dict=True
		) or {}
		if user in (pi.get("pi_userid"), pi.get("pi_webmail")):
			return True
	return False


@frappe.whitelist()
def get_issued_extension_order(docname):
	"""Read-only copy of the order as R&D Staff printed it, for the form's
	"View Extension/Re-engagement Order" button. Empty until it has been printed."""
	ext_doc = frappe.get_doc("Project Staff Extension", docname)
	if not _can_view_issued_order(ext_doc):
		frappe.throw(_("You are not permitted to view this order."), frappe.PermissionError)
	issued = bool(ext_doc.get("ex_order_printed")) and bool(ext_doc.get("ex_order_html"))
	return {
		"issued": issued,
		"order_type": (ext_doc.get("ex_order_type") or ORDER_TYPE_EXTENSION) if issued else "",
		"order_no": (ext_doc.get("ex_order_no") or "") if issued else "",
		"order_html": ext_doc.get("ex_order_html") if issued else "",
	}


@frappe.whitelist()
def get_project_staff_extension_fields(doc_name=None):
	"""
	API to return Project Staff Extension field metadata and prefill data.
	"""
	res = get_dynamic_form_data("Project Staff Extension", doc_name)
	fields = res.get("fields", [])
	link_options = res.get("link_options", {})
	prefill_data = res.get("prefill_data", {})

	# Set up dynamic depends_on and read_only expressions on the fields metadata
	for field in fields:
		fn = field["fieldname"]
		
		# 1. Read-only fields
		if fn in [
			"ex_proj_name", "ex_proj_no", "ex_name", "ex_emp_id",
			"ex_designation", "department", "ex_doj", "ex_date_of_expiry",
			"ex_current_basic", "ex_last_ex_date",
			"ex_computed_new_joining_date", "ex_computed_new_completion_date"
		]:
			field["read_only"] = True
			field["read_only_depends_on"] = None
			field["read_only_depends_on_eval"] = None

		# 2. Applicant fields (editable only in Draft)
		elif fn in ["ex_period", "ex_no_of_mon_worked", "ex_no_of_days_worked"]:
			field["read_only_depends_on"] = "eval:doc.workflow_state && doc.workflow_state != 'Draft'"
			field["read_only_depends_on_eval"] = "doc.workflow_state && doc.workflow_state != 'Draft'"

		# 3. PI evaluation fields (editable only in Pending PI Approval for PI role)
		elif fn in ["ex_period_pi", "increment_by_pi"]:
			field["depends_on"] = "eval:doc.workflow_state && doc.workflow_state != 'Draft'"
			field["depends_on_eval"] = "doc.workflow_state && doc.workflow_state != 'Draft'"
			field["read_only_depends_on"] = "eval:doc.workflow_state != 'Pending PI Approval' || !doc._isPI"
			field["read_only_depends_on_eval"] = "doc.workflow_state != 'Pending PI Approval' || !doc._isPI"

		# 4. Staff evaluation fields (editable only in Pending Staff Approval for Staff role)
		elif fn in [
			"ex_period_staff", "increment_by_staff",
			"ex_final_new_joining_date", "ex_final_new_completion_date"
		]:
			field["depends_on"] = "eval:doc.workflow_state && doc.workflow_state != 'Draft' && doc.workflow_state != 'Pending PI Approval'"
			field["depends_on_eval"] = "doc.workflow_state && doc.workflow_state != 'Draft' && doc.workflow_state != 'Pending PI Approval'"
			field["read_only_depends_on"] = "eval:doc.workflow_state != 'Pending Staff Approval' || !doc._isRnDStaff"
			field["read_only_depends_on_eval"] = "doc.workflow_state != 'Pending Staff Approval' || !doc._isRnDStaff"

		# 5. Order number: set by R&D Staff when issuing the order (save_extension_order)
		elif fn == "ex_order_no":
			field["depends_on"] = "eval:['Approved', 'Completed'].includes(doc.workflow_state)"
			field["depends_on_eval"] = "['Approved', 'Completed'].includes(doc.workflow_state)"
			field["read_only"] = True
			field["read_only_depends_on"] = None
			field["read_only_depends_on_eval"] = None

		# 6. Conditional field: ex_no_of_days_worked
		if fn == "ex_no_of_days_worked":
			field["depends_on"] = "eval:!doc.ex_no_of_mon_worked || doc.ex_no_of_mon_worked == '0' || parseInt(doc.ex_no_of_mon_worked) < 1"
			field["depends_on_eval"] = "!doc.ex_no_of_mon_worked || doc.ex_no_of_mon_worked == '0' || parseInt(doc.ex_no_of_mon_worked) < 1"

	# Link options for dropdowns
	link_options["amended_from"] = frappe.get_all(
		"Project Staff Extension", fields=["name as value", "name as label"], limit=200,
		ignore_permissions=True,
	)

	return {
		"fields": fields,
		"prefill_data": prefill_data,
		"link_options": link_options,
	}


# Fields a reviewer fills on the submitted extension, by the stage that owns them.
PI_STAGE_FIELDS = ("ex_period_pi", "increment_by_pi")
STAFF_STAGE_FIELDS = (
	"ex_period_staff", "increment_by_staff", "ex_scr_id",
	"ex_final_new_joining_date", "ex_final_new_completion_date",
)
REVIEWER_DATE_FIELDS = ("ex_final_new_joining_date", "ex_final_new_completion_date")


def _save_reviewer_fields(doc, data):
	"""Writes the PI's / R&D Staff's inputs on a submitted extension. Each group is
	written only at its own stage (PI fields at Pending PI Approval, staff fields at
	Pending Staff Approval by R&D Staff); the form always sends both groups, so the
	other group's values are ignored. Nothing is editable once approved — the new
	tenure row has been built from these values by then."""
	from frappe.utils import getdate

	state = doc.workflow_state or ""
	if state == "Pending PI Approval":
		writable = PI_STAGE_FIELDS
	elif state == "Pending Staff Approval" and _has_staff_stage_role():
		writable = STAFF_STAGE_FIELDS
	else:
		frappe.throw(_("This extension cannot be edited at the '{0}' stage.").format(state))

	values = {}
	for field in writable:
		if field not in data:
			continue
		value = data[field]
		if isinstance(value, str):
			value = value.strip()
		# Blank dates are stored as NULL, never as an empty string.
		if field in REVIEWER_DATE_FIELDS and not value:
			value = None
		values[field] = value

	joining = values.get("ex_final_new_joining_date", doc.ex_final_new_joining_date)
	completion = values.get("ex_final_new_completion_date", doc.ex_final_new_completion_date)
	if joining and completion and getdate(completion) < getdate(joining):
		frappe.throw(_("New Term End cannot be before New Term Start."))

	if values:
		doc.db_set(values)

	# Keep the system-suggested dates for the staff-allowed period on the doc, so the
	# form can tell a final date staff left as suggested from one they changed.
	if writable is STAFF_STAGE_FIELDS and doc.ex_period_staff and doc.ex_emp_id:
		preview = doc.compute_new_tenure_preview()
		doc.db_set({
			"ex_computed_new_joining_date": preview["new_joining_date"],
			"ex_computed_new_completion_date": preview["new_completion_date"],
		})


@frappe.whitelist()
def save_project_staff_extension(doc_data):
	"""Saves or updates the Project Staff Extension data from the React form."""
	try:
		data = json.loads(doc_data) if isinstance(doc_data, str) else doc_data
		print("Received data for Project Staff Extension:", data)  # Debug log

		doc_name = data.get("name")
		if doc_name:
			doc = frappe.get_doc("Project Staff Extension", doc_name)
			doc.flags.ignore_permissions = True
			if doc.docstatus == 2:
				frappe.throw(_("Cannot edit a cancelled document."))
			elif doc.docstatus == 1:
				_save_reviewer_fields(doc, data)
				frappe.db.commit()
				return {"status": "success", "docname": doc.name}
		else:
			doc = frappe.new_doc("Project Staff Extension")

		field_mapping = {
			"ex_proj_name": "ex_proj_name",
			"ex_proj_no": "ex_proj_no",
			"ex_name": "ex_name",
			"ex_emp_id": "ex_emp_id",
			"ex_designation": "ex_designation",
			"department": "department",
			"ex_doj": "ex_doj",
			"ex_date_of_expiry": "ex_date_of_expiry",
			"ex_last_ex_date": "ex_last_ex_date",
			"ex_no_of_mon_worked": "ex_no_of_mon_worked",
			"ex_no_of_days_worked": "ex_no_of_days_worked",
			"ex_period": "ex_period",
			"ex_current_basic": "ex_current_basic",
			"ex_period_pi": "ex_period_pi",
			"ex_period_staff": "ex_period_staff",
			"increment_by_pi": "increment_by_pi",
			"increment_by_staff": "increment_by_staff",
			"ex_final_new_joining_date": "ex_final_new_joining_date",
			"ex_final_new_completion_date": "ex_final_new_completion_date",
		}

		for form_field, doctype_field in field_mapping.items():
			if form_field in data and data[form_field] not in [None, ""]:
				doc.set(doctype_field, data[form_field])

		if doc_name:
			doc.save(ignore_permissions=True)
		else:
			doc.insert(ignore_permissions=True)
		frappe.db.commit()

		print(f"Successfully saved Project Staff Extension: {doc.name}")  # Debug log

		return {"status": "success", "docname": doc.name}

	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Project Staff Extension Save Error")
		frappe.db.rollback()
		frappe.throw(f"Failed to save Project Staff Extension: {str(e)}")


@frappe.whitelist()
def submit_project_staff_extension(docname):
	"""
	Submit a Project Staff Extension document.
	"""
	try:
		doc = frappe.get_doc("Project Staff Extension", docname)
		doc.flags.ignore_permissions = True

		if doc.docstatus == 0:
			doc.submit()
			frappe.db.commit()
			return {
				"status": "success",
				"message": f"Project Staff Extension '{docname}' submitted successfully.",
				"docname": docname,
				"docstatus": doc.docstatus,
			}
		elif doc.docstatus == 1:
			return {
				"status": "info",
				"message": f"Project Staff Extension '{docname}' is already submitted.",
				"docname": docname,
				"docstatus": doc.docstatus,
			}
		else:
			return {
				"status": "error",
				"message": f"Project Staff Extension '{docname}' is cancelled and cannot be submitted.",
				"docname": docname,
				"docstatus": doc.docstatus,
			}

	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "Project Staff Extension Submit Error")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_project_staff_extension_list():
	"""
	Fetch all Project Staff Extension documents.
	"""
	try:
		extensions = frappe.get_all(
			"Project Staff Extension",
			fields=[
				"name",
				"ex_name",
				"ex_emp_id",
				"ex_proj_no",
				"ex_proj_name",
				"ex_designation",
				"department",
				"ex_doj",
				"ex_date_of_expiry",
				"ex_current_basic",
				"ex_last_ex_date",
				"ex_no_of_mon_worked",
				"ex_no_of_days_worked",
				"ex_period",
				"ex_period_pi",
				"ex_period_staff",
				"increment_by_pi",
				"increment_by_staff",
				"ex_computed_new_joining_date",
				"ex_computed_new_completion_date",
				"ex_final_new_joining_date",
				"ex_final_new_completion_date",
				"workflow_state",
				"docstatus",
				"modified",
				"creation",
				"owner",
			],
			order_by="modified desc",
			ignore_permissions=True,
		)
		return {"status": "success", "data": extensions}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Error fetching Project Staff Extension list")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_project_staff_extension_workflow_actions(docname):
	"""
	Returns the workflow actions available to the current user for this document.
	"""
	try:
		doc = frappe.get_doc("Project Staff Extension", docname)
		doc.flags.ignore_permissions = True
		current_state = doc.workflow_state or "Draft"
		user_roles = frappe.get_roles(frappe.session.user)

		workflow_name = frappe.db.get_value(
			"Workflow",
			{"document_type": "Project Staff Extension", "is_active": 1},
			"name",
		)
		if not workflow_name:
			return {"status": "success", "actions": [], "workflow_state": current_state, "docstatus": doc.docstatus}

		workflow = frappe.get_doc("Workflow", workflow_name)
		allowed_actions = []

		for transition in workflow.get("transitions", []):
			if transition.state != current_state:
				continue
			# Approved -> Completed is applied by printing the extension order.
			if current_state == STATE_APPROVED:
				continue
			allowed_roles = transition.get("allowed") or []
			if isinstance(allowed_roles, str):
				allowed_roles = [allowed_roles]
			if any(role in user_roles for role in allowed_roles) or "System Manager" in user_roles:
				allowed_actions.append(transition.action)

		return {
			"status": "success",
			"actions": list(dict.fromkeys(allowed_actions)),
			"workflow_state": current_state,
			"docstatus": doc.docstatus,
		}

	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "Project Staff Extension Workflow Actions Error")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
@guarded_action("Project Staff Extension")
def perform_project_staff_extension_action(docname, action, comment=""):
	"""
	Executes a workflow action on a Project Staff Extension document.
	"""
	try:
		if not comment or not str(comment).strip():
			frappe.throw(_("A comment is required before performing this action."))

		doc = frappe.get_doc("Project Staff Extension", docname)
		doc.flags.ignore_permissions = True
		current_state = doc.workflow_state or "Draft"
		user_roles = frappe.get_roles(frappe.session.user)
		if current_state == STATE_APPROVED:
			frappe.throw(_("Generate and print the extension order to complete this extension."))

		workflow_name = frappe.db.get_value(
			"Workflow",
			{"document_type": "Project Staff Extension", "is_active": 1},
			"name",
		)
		if not workflow_name:
			frappe.throw(_("No active workflow found for Project Staff Extension."))

		workflow = frappe.get_doc("Workflow", workflow_name)

		next_state = None
		for t in workflow.transitions:
			if t.state != current_state or t.action != action:
				continue
			allowed_roles = t.get("allowed") or []
			if isinstance(allowed_roles, str):
				allowed_roles = [allowed_roles]
			if any(role in user_roles for role in allowed_roles) or "System Manager" in user_roles:
				next_state = t.next_state
				break

		if not next_state:
			frappe.throw(_(f"No valid transition found for action '{action}' from state '{current_state}'."))

		# Per-stage policy gate on positive (forward/approve) transitions. Rejections
		# and cancellations are never blocked by the caps.
		if next_state not in ("Rejected", "Cancelled"):
			if current_state == "Draft":
				# Applicant submission: window + service cap + sought-period cap.
				# Also enforced in before_submit; kept here so the rule holds even if
				# the workflow keeps the doc at doc_status 0 past Draft.
				doc.validate_applicant_eligibility()
			else:
				# The PI's suggested period is not capped; only the staff-allowed one is.
				total_months, _term = doc.get_service_context()
				if current_state == "Pending Staff Approval":
					doc.validate_period_cap(doc.ex_period_staff, total_months, _("allowed by Staff"))

		# Record comment
		doc.add_comment(
			"Workflow",
			sanitize_html(f"[{action}] {comment}"),
		)

		doc.workflow_state = next_state

		state_meta = next((s for s in workflow.states if s.state == next_state), None)
		if state_meta and int(state_meta.doc_status or 0) == 1 and doc.docstatus == 0:
			doc.flags.ignore_permissions = True
			doc.submit()
		elif state_meta and int(state_meta.doc_status or 0) == 2 and doc.docstatus != 2:
			doc.flags.ignore_permissions = True
			doc.cancel()
		else:
			doc.save(ignore_permissions=True)

		# Create the tenure record only on final approval, once the staff-entered
		# ex_period_staff / increment_by_staff values are available.
		if next_state == "Approved":
			doc.auto_create_tenure_record()

		frappe.db.commit()

		next_actions_resp = get_project_staff_extension_workflow_actions(docname)
		return {
			"status": "success",
			"message": _(f"Action '{action}' completed. New state: {next_state}"),
			"docname": docname,
			"workflow_state": next_state,
			"docstatus": doc.docstatus,
			"next_actions": next_actions_resp.get("actions", []),
		}

	except Exception as e:
		frappe.db.rollback()
		frappe.log_error(frappe.get_traceback(), "Project Staff Extension Action Error")
		return {"status": "error", "message": str(e)}
