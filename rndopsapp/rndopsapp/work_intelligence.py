"""
Pending and completed work for an R&D staff user, grouped by what that user
actually does.

Endpoints (/api/method/rndopsapp.rndopsapp.work_intelligence.<name>):
	get_my_work          paged pending and completed records
	get_my_work_modules  metadata only: the modules the user usually works on
	get_staff_modules    every R&D staff member and the modules they deal with

No form or person is listed here. Forms come from the active workflows, and each
user's tier for a form comes from their own workflow history. Roles decide who
may see a form. Tiers sort records, and the pending list shows only the user's
usual tiers unless others are asked for.

Pages are cut in the database, and the history snapshot is rebuilt once a day at
midnight, so a request does not read every record. The indexes this relies on
are added by rndopsapp.patchs.add_work_intelligence_indexes.

This module never writes ERP records.
See docs/work_intelligence/work_intelligence.md.
"""

import json
from collections import defaultdict
from datetime import timedelta

import frappe
from frappe.model.workflow import is_transition_condition_satisfied
from frappe.utils import cint, get_datetime, now_datetime

from rndopsapp.rndopsapp.activity_logger import TRACKED_DOCTYPES

STAFF_ROLE = "staff, RnD"
STAFF_ROLE_PREFIX = "RnD "

TIERS = ("primary", "secondary", "occasional", "unclaimed", "eligible")

HALF_LIFE_DAYS = 60  # an application's weight halves every this many days
MIN_APPLICATIONS = 3  # needed for primary or secondary
SECONDARY_USER_SHARE = 0.02  # secondary also needs this share of the user's work
PRIMARY_USER_SHARE = 0.10  # share of this user's work
PRIMARY_FORM_SHARE = 0.15  # share of this form's work
AWAY_AFTER_DAYS = 14  # no recorded activity for this long counts as away

# A state is an optional follow-up when its name does not start with "Pending"
# and records rarely leave it.
FOLLOW_UP_EXIT_RATE = 0.20
FOLLOW_UP_MIN_RECORDS = 10

CACHE_KEY = "rndops_work_intelligence_v3"
# The snapshot is rebuilt at midnight. A copy older than this means that run was
# missed, so a request asks for a background rebuild.
REFRESH_AFTER_SECONDS = 25 * 3600
HISTORY_DAYS = 365  # history used for tiers, and the default span of completed records

# Pending states where every action has a condition are checked one record at a
# time; only this many of the oldest records are checked.
CONDITION_SCAN_LIMIT = 500
CHUNK = 1000

QUEUES = ("action_needed", "follow_up")
DEFAULT_PAGE_SIZE = 50
MAX_PAGE_SIZE = 100

# "Usually works on": the default pending list and get_my_work_modules.
USUAL_TIERS = ("primary", "secondary")
# New forms listed in every staff user's modules (when their role has a step on the form)
# until staff build up history on them; remove a form once it is handled regularly.
ALWAYS_LISTED = ("Vendor Payment", "Project Staff Extension")

# Shown with a record when the form has the field.
DETAIL_FIELDS = ("project_no", "project_number", "project_title", "project_name", "applicant_name")

# History of workflow steps: (table, user column, form column, document column,
# time column, extra condition).
ACTIVITY_SOURCES = (
	("tabStaff Activity Log", "user", "doctype_name", "document_name", "timestamp", ""),
	(
		"tabWorkflow Action",
		"completed_by",
		"reference_doctype",
		"reference_name",
		"modified",
		"status = 'Completed'",
	),
	("tabVersion", "owner", "ref_doctype", "docname", "creation", """data like '%%"workflow_state"%%'"""),
	(
		"tabComment",
		"comment_email",
		"reference_doctype",
		"reference_name",
		"creation",
		"comment_type = 'Workflow'",
	),
)


@frappe.whitelist()
def get_my_work(
	status="pending", tier=None, form=None, page=1, page_size=DEFAULT_PAGE_SIZE, days=HISTORY_DAYS, user=None
):
	"""
	status : "pending", "completed" or "all"
	tier   : primary, secondary, occasional, unclaimed or eligible, several
	         separated by commas, or "all". When omitted, pending shows primary
	         and secondary (every tier if form is given) and completed shows all.
	form   : only records of this form
	page   : page number, starting at 1
	page_size : records per page (default 50, maximum 100)
	days   : completed records acted on in the last this many days
	         (default 365, 0 for all)
	user   : another user's work (System Manager only)

	"pending" and "completed" each return one page of records with total_count,
	total_pages and has_next. counts_by_tier covers every tier, including
	those not listed, so the other work can be offered separately.
	"""
	user = _resolve_user(user)
	status = (status or "pending").strip().lower()
	if status not in ("pending", "completed", "all"):
		frappe.throw("status must be pending, completed or all")
	tiers = _parse_tiers(tier)
	page = max(cint(page), 1)
	page_size = min(cint(page_size) if cint(page_size) > 0 else DEFAULT_PAGE_SIZE, MAX_PAGE_SIZE)

	workflows, steps, snapshot, profile = _user_context(user)
	if form and form not in profile:
		frappe.throw(f"No work found on '{form}' for this user")

	response = {
		"status": "success",
		"user": user,
		"history_updated_at": snapshot["generated_at"],
		"forms": _sorted_profiles(profile),
	}
	if status in ("pending", "all"):
		# Asking for a form by name shows it whatever its tier.
		shown = tiers or (TIERS if form else USUAL_TIERS)
		response["pending"] = _pending_page(user, steps, workflows, snapshot, profile, shown, form, page, page_size)
	if status in ("completed", "all"):
		days = HISTORY_DAYS if days in (None, "") else max(cint(days), 0)
		response["completed"] = _completed_page(
			user, workflows, snapshot, profile, tiers or TIERS, form, days, page, page_size
		)
	return response


@frappe.whitelist()
def get_my_work_modules(include_all=0, user=None):
	"""
	Metadata only, no records: the modules (forms) the user usually works on,
	meaning the primary and secondary tiers.

	include_all : 1 also lists occasional, unclaimed and eligible modules
	user        : another user's modules (System Manager only)
	"""
	user = _resolve_user(user)
	_workflows, _steps, snapshot, profile = _user_context(user)

	modules = []
	for item in _sorted_profiles(profile):
		if cint(include_all) or item["tier"] in USUAL_TIERS or item["form"] in ALWAYS_LISTED:
			entry = dict(item)
			entry["module_name"] = entry.pop("form")
			modules.append(entry)

	return {
		"status": "success",
		"user": user,
		"history_updated_at": snapshot["generated_at"],
		"total_count": len(modules),
		"module_names": [m["module_name"] for m in modules],
		"modules": modules,
	}


@frappe.whitelist()
def get_staff_modules(module=None, include_all=0):
	"""
	Every enabled R&D staff user with name, email and the modules they process,
	and the same grouped by module. For R&D staff and System Managers.

	module      : only this module and the staff dealing with it
	include_all : 1 also counts forms a user handled only occasionally; by
	              default only primary and secondary ones are listed
	"""
	current = frappe.session.user
	if current != "Administrator" and not any(
		_is_staff_role(r) or r == "System Manager" for r in frappe.get_roles(current)
	):
		frappe.throw("This is available only to R&D staff.", frappe.PermissionError)

	workflows = _active_workflows()
	module = (module or "").strip() or None
	if module and module not in workflows:
		frappe.throw(f"Unknown module '{module}'")
	snapshot = _snapshot()

	# Only forms a user has actually handled, never what their roles merely allow.
	handled = defaultdict(list)
	for user, form in snapshot["activity"]:
		if form in workflows and (not module or form == module):
			item = _form_profile(user, form, snapshot)
			if cint(include_all) or item["tier"] in USUAL_TIERS:
				handled[user].append(item)

	users = _staff_users()
	staff = []
	dealing = defaultdict(list)
	if users:
		for row in frappe.get_all("User", filters={"name": ["in", users]}, fields=["name", "full_name", "email"]):
			items = _sorted_profiles({i["form"]: i for i in handled.get(row.name, [])})
			if module and not items:
				continue
			person = {
				"name": " ".join((row.full_name or row.name).split()),
				"email": row.email or row.name,
			}
			for item in items:
				dealing[item["form"]].append(
					dict(person, **{k: item[k] for k in ("tier", "applications", "form_share", "last_activity")})
				)
			staff.append(
				dict(
					person,
					module_names=[i["form"] for i in items],
					modules=[dict({k: v for k, v in i.items() if k != "form"}, module_name=i["form"]) for i in items],
				)
			)
	staff.sort(key=lambda s: (s["name"].lower(), s["email"]))

	modules = [
		{
			"module_name": form,
			"category": _category(form),
			"total_staff": len(people),
			"staff": sorted(
				people, key=lambda s: (TIERS.index(s["tier"]), -s["applications"], s["name"].lower())
			),
		}
		for form, people in sorted(dealing.items())
	]

	return {
		"status": "success",
		"history_updated_at": snapshot["generated_at"],
		"total_count": len(staff),
		"staff": staff,
		"modules": modules,
	}


# ── Access ────────────────────────────────────────────────────────────────


def _is_staff_role(role):
	return role == STAFF_ROLE or role.startswith(STAFF_ROLE_PREFIX)


def _staff_roles(user):
	roles = {r for r in frappe.get_roles(user) if _is_staff_role(r)}
	if not roles:
		frappe.throw("This is available only to users with an R&D staff role.", frappe.PermissionError)
	return roles


def _resolve_user(user):
	current = frappe.session.user
	if current == "Guest":
		frappe.throw("Please log in.", frappe.PermissionError)
	user = (user or "").strip() or current
	if user != current:
		if current != "Administrator" and "System Manager" not in frappe.get_roles(current):
			frappe.throw("You can only view your own work.", frappe.PermissionError)
		if not frappe.db.exists("User", user):
			frappe.throw(f"User '{user}' not found")
	return user


def _parse_tiers(value):
	"""The tiers asked for, or None when the caller did not choose."""
	wanted = {part.strip() for part in (value or "").lower().split(",") if part.strip()}
	if not wanted:
		return None
	if wanted == {"all"}:
		return TIERS
	if wanted - set(TIERS):
		frappe.throw("tier must be all, or any of: " + ", ".join(TIERS))
	return tuple(t for t in TIERS if t in wanted)


def _user_context(user):
	"""Workflows, the user's possible steps, the history snapshot and per-form tiers."""
	roles = _staff_roles(user)
	workflows = _active_workflows()
	snapshot = _snapshot()
	steps = _role_steps(workflows, roles)
	history_forms = {f for (u, f) in snapshot["activity"] if u == user}
	profile = {f: _form_profile(user, f, snapshot) for f in sorted(set(steps) | history_forms)}
	return workflows, steps, snapshot, profile


def _sorted_profiles(profile):
	return sorted(profile.values(), key=lambda p: (TIERS.index(p["tier"]), -p["applications"], p["form"]))


# ── Workflows ─────────────────────────────────────────────────────────────


def _active_workflows():
	"""{form: {"state_field": str, "transitions": [..]}} for forms that have a table."""
	workflows = {}
	for row in frappe.get_all(
		"Workflow", filters={"is_active": 1}, fields=["name", "document_type", "workflow_state_field"]
	):
		form = row.document_type
		field = row.workflow_state_field or "workflow_state"
		if not frappe.db.table_exists(form) or not frappe.db.has_column(form, field):
			continue
		workflows[form] = {
			"state_field": field,
			"transitions": frappe.get_all(
				"Workflow Transition",
				filters={"parent": row.name},
				fields=["state", "action", "allowed", "condition", "allow_self_approval"],
				order_by="idx",
			),
		}
	return workflows


def _role_steps(workflows, roles):
	"""{form: {state: [transitions the roles may take]}}, drafts excluded."""
	steps = {}
	for form, workflow in workflows.items():
		states = defaultdict(list)
		for transition in workflow["transitions"]:
			if transition.allowed in roles and transition.state != "Draft":
				states[transition.state].append(transition)
		if states:
			steps[form] = dict(states)
	return steps


def _category(form):
	wanted = form.lower().replace("_", " ")
	for name, category in TRACKED_DOCTYPES.items():
		if name.lower().replace("_", " ") == wanted:
			return category
	return "Uncategorised"


# ── History ───────────────────────────────────────────────────────────────


def _activity(users, forms, since=None):
	"""{(user, form, document): latest time the user moved it through a step}."""
	if not users or not forms:
		return {}
	queries = []
	for table, user_col, form_col, doc_col, time_col, extra in ACTIVITY_SOURCES:
		conditions = [f"{user_col} in %(users)s", f"{form_col} in %(forms)s"]
		if since:
			conditions.append(f"{time_col} >= %(since)s")
		if extra:
			conditions.append(extra)
		# The database groups each source, so only one row per document comes back.
		queries.append(
			f"""select {user_col}, {form_col}, {doc_col}, max({time_col}) from `{table}`
			where {" and ".join(conditions)} group by {user_col}, {form_col}, {doc_col}"""
		)
	rows = frappe.db.sql(
		" union all ".join(queries), {"users": tuple(users), "forms": tuple(forms), "since": since}
	)
	latest = {}
	for user, form, document, when in rows:
		if not document or not when:
			continue
		when = get_datetime(when)
		key = (user, form, str(document))
		if key not in latest or when > latest[key]:
			latest[key] = when
	return latest


def _staff_users():
	rows = frappe.db.sql(
		"""select distinct u.name from `tabUser` u
		join `tabHas Role` h on h.parent = u.name and h.parenttype = 'User'
		where u.enabled = 1 and (h.role = %(role)s or h.role like %(prefix)s)""",
		{"role": STAFF_ROLE, "prefix": STAFF_ROLE_PREFIX + "%"},
	)
	return [r[0] for r in rows]


# ── History snapshot (cached) ─────────────────────────────────────────────


def refresh_snapshot():
	"""Rebuild the cached snapshot. Runs daily at midnight (hooks.py)."""
	snapshot = _build_snapshot(_active_workflows())
	frappe.cache().set_value(CACHE_KEY, snapshot)
	return snapshot


def _snapshot():
	"""
	The cached snapshot. When there is none (first run, or after a cache clear)
	this request builds it; later ones never wait, even when it is old.
	"""
	snapshot = frappe.cache().get_value(CACHE_KEY)
	if not snapshot:
		return refresh_snapshot()
	if (now_datetime() - get_datetime(snapshot["generated_at"])).total_seconds() > REFRESH_AFTER_SECONDS:
		try:
			frappe.enqueue(
				"rndopsapp.rndopsapp.work_intelligence.refresh_snapshot",
				queue="long",
				job_id=CACHE_KEY,
				deduplicate=True,
			)
		except Exception:
			frappe.log_error(frappe.get_traceback(), "Work intelligence: could not queue a refresh")
	return snapshot


def _build_snapshot(workflows):
	now = now_datetime()
	since = now - timedelta(days=HISTORY_DAYS)

	# (user, form) -> times, one per document
	documents = defaultdict(list)
	for (user, form, _document), when in _activity(_staff_users(), list(workflows), since).items():
		documents[user, form].append(when)

	activity = {}
	user_total = defaultdict(float)
	form_total = defaultdict(float)
	last_seen = {}
	for (user, form), times in documents.items():
		weight = sum(
			0.5 ** (max((now - when).total_seconds(), 0) / 86400 / HALF_LIFE_DAYS) for when in times
		)
		first, last = min(times), max(times)
		activity[user, form] = {"applications": len(times), "weight": weight, "first": first, "last": last}
		user_total[user] += weight
		form_total[form] += weight
		last_seen[user] = max(last, last_seen.get(user, last))

	# Forms that currently have someone present who treats them as primary work.
	covered = set()
	for (user, form), item in activity.items():
		item["user_share"] = item["weight"] / user_total[user] if user_total[user] else 0
		item["form_share"] = item["weight"] / form_total[form] if form_total[form] else 0
		item["base_tier"] = _base_tier(item)
		if item["base_tier"] == "primary" and (now - last_seen[user]).days < AWAY_AFTER_DAYS:
			covered.add(form)

	return {
		"generated_at": str(now),
		"activity": activity,
		"covered_forms": covered,
		"follow_up_states": _follow_up_states(workflows, since),
	}


def _base_tier(item):
	if item["applications"] < MIN_APPLICATIONS:
		return "occasional"
	if item["user_share"] >= PRIMARY_USER_SHARE or item["form_share"] >= PRIMARY_FORM_SHARE:
		return "primary"
	if item["user_share"] >= SECONDARY_USER_SHARE:
		return "secondary"
	return "occasional"


def _follow_up_states(workflows, since):
	"""(form, state) pairs that hold records which normally stay there."""
	wanted = {
		(form, t.state)
		for form, workflow in workflows.items()
		for t in workflow["transitions"]
		if not t.state.lower().startswith("pending")
	}
	if not wanted:
		return set()
	forms = tuple({form for form, _state in wanted})

	left = defaultdict(set)
	values = {"forms": forms, "since": since}
	for form, document, state in frappe.db.sql(
		"""select doctype_name, document_name, from_state from `tabStaff Activity Log`
		where doctype_name in %(forms)s and timestamp >= %(since)s""",
		values,
	):
		if (form, state) in wanted:
			left[form, state].add(document)
	for form, document, state in frappe.db.sql(
		"""select reference_doctype, reference_name, workflow_state from `tabWorkflow Action`
		where status = 'Completed' and reference_doctype in %(forms)s and modified >= %(since)s""",
		values,
	):
		if (form, state) in wanted:
			left[form, state].add(document)
	for form in forms:
		field = workflows[form]["state_field"]
		for document, data in frappe.db.sql(
			"""select docname, data from `tabVersion`
			where ref_doctype = %(form)s and creation >= %(since)s and data like '%%"workflow_state"%%'""",
			{"form": form, "since": since},
		):
			try:
				changes = json.loads(data).get("changed") or []
			except ValueError:
				continue
			for change in changes:
				if change[0] == field and (form, change[1]) in wanted:
					left[form, change[1]].add(document)

	follow_up = set()
	for form, state in wanted:
		field = workflows[form]["state_field"]
		documents = left.get((form, state))
		here = frappe.db.count(form, {field: state, "docstatus": ["<", 2]})
		back = sum(
			frappe.db.count(form, {field: state, "docstatus": ["<", 2], "name": ["in", chunk]})
			for chunk in _chunks(list(documents or []))
		)
		gone = len(documents or []) - back
		total = here + gone
		if total >= FOLLOW_UP_MIN_RECORDS and gone / total < FOLLOW_UP_EXIT_RATE:
			follow_up.add((form, state))
	return follow_up


def _form_profile(user, form, snapshot):
	item = snapshot["activity"].get((user, form))
	tier = item["base_tier"] if item else "eligible"
	if tier in ("occasional", "eligible") and form not in snapshot["covered_forms"]:
		tier = "unclaimed"
	applications = item["applications"] if item else 0
	return {
		"form": form,
		"category": _category(form),
		"tier": tier,
		"applications": applications,
		"user_share": round(item["user_share"], 3) if item else 0,
		"form_share": round(item["form_share"], 3) if item else 0,
		"confidence": round(applications / (applications + 5), 2),
		"first_activity": str(item["first"]) if item else None,
		"last_activity": str(item["last"]) if item else None,
	}


# ── Records (always read live) ────────────────────────────────────────────


def _chunks(values):
	for start in range(0, len(values), CHUNK):
		yield values[start : start + CHUNK]


def _page_info(total, page, page_size, tiers, tier_counts, records):
	total_pages = (total + page_size - 1) // page_size
	return {
		"total_count": total,
		"page": page,
		"page_size": page_size,
		"total_pages": total_pages,
		"has_next": page < total_pages,
		"tiers": list(tiers),
		"counts_by_tier": tier_counts,
		"records": records,
	}


def _records_for(keys, workflows):
	"""List-ready records for one page of (form, name) keys, in the same order."""
	names = defaultdict(list)
	for form, name in keys:
		names[form].append(name)

	found = {}
	for form, wanted in names.items():
		meta = frappe.get_meta(form)
		field = workflows[form]["state_field"]
		title_field = meta.title_field if meta.title_field and meta.has_field(meta.title_field) else None
		details = [f for f in DETAIL_FIELDS if meta.has_field(f)]
		fields = ["name", "owner", "creation", "modified", "docstatus", field] + details
		if title_field and title_field not in fields:
			fields.append(title_field)
		for row in frappe.get_all(form, filters={"name": ["in", wanted]}, fields=fields):
			title = (
				(row.get(title_field) if title_field else None)
				or row.get("project_title")
				or row.get("project_name")
				or row.get("applicant_name")
				or row.name
			)
			record = {
				"form": form,
				"name": row.name,
				"title": title,
				"state": row.get(field),
				"docstatus": row.docstatus,
				"owner": row.owner,
				"creation": str(row.creation),
				"modified": str(row.modified),
			}
			record.update({f: row.get(f) for f in DETAIL_FIELDS if row.get(f)})
			found[form, str(row.name)] = record

	owners = list({r["owner"] for r in found.values()})
	full_names = {}
	if owners:
		full_names = dict(
			frappe.get_all("User", filters={"name": ["in", owners]}, fields=["name", "full_name"], as_list=True)
		)
	records = []
	for form, name in keys:
		record = found.get((form, str(name)))
		if record:
			record["owner_name"] = full_names.get(record["owner"]) or record["owner"]
			records.append(record)
	return records


# Pending ─


def _pending_parts(user, steps, workflows, snapshot, profile, only_form):
	"""
	One part per (form, state) the user can act on, with the SQL condition that
	selects its records.
	"""
	parts = []
	for form, states in steps.items():
		tier = profile[form]["tier"]
		if only_form and form != only_form:
			continue
		field = workflows[form]["state_field"]
		for state, transitions in states.items():
			where = f"`{field}` = %s and docstatus < 2"
			values = [state]
			unconditional = [t for t in transitions if not t.condition]
			if not any(t.allow_self_approval for t in unconditional):
				if unconditional and not any(t.condition for t in transitions):
					where += " and owner != %s"
					values.append(user)
				else:
					names = _names_passing_conditions(user, form, field, state, transitions)
					if not names:
						continue
					where += " and name in ({})".format(", ".join(["%s"] * len(names)))
					values += names
			queue = "follow_up" if (form, state) in snapshot["follow_up_states"] else "action_needed"
			parts.append(
				{
					"form": form,
					"state": state,
					"tier": tier,
					"queue": queue,
					"where": where,
					"values": values,
					"actions": list(dict.fromkeys(t.action for t in transitions)),
				}
			)
	return parts


def _names_passing_conditions(user, form, field, state, transitions):
	rows = frappe.get_all(
		form,
		filters={field: state, "docstatus": ["<", 2]},
		fields=["name", "owner"],
		order_by="modified asc",
		limit=CONDITION_SCAN_LIMIT,
	)
	return [row.name for row in rows if _can_act(user, form, row, transitions)]


def _can_act(user, form, row, transitions):
	"""Apply the workflow's self-approval rule and transition conditions."""
	open_transitions = [t for t in transitions if t.allow_self_approval or row.owner != user]
	if any(not t.condition for t in open_transitions):
		return True
	if not open_transitions:
		return False
	doc = frappe.get_doc(form, row.name)
	for transition in open_transitions:
		try:
			if is_transition_condition_satisfied(transition, doc):
				return True
		except Exception:
			frappe.log_error(frappe.get_traceback(), f"Work intelligence: condition failed on {form}")
	return False


def _pending_page(user, steps, workflows, snapshot, profile, tiers, only_form, page, page_size):
	"""
	Order: tier, then action needed before follow-up, then longest waiting. Tier
	and queue are the same for a whole (form, state), so the records are counted
	per group and only the groups that reach into this page are read.
	"""
	parts = _pending_parts(user, steps, workflows, snapshot, profile, only_form)
	counts = []
	if parts:
		query = " union all ".join(
			f"select {i}, count(*) from `tab{part['form']}` where {part['where']}" for i, part in enumerate(parts)
		)
		rows = dict(frappe.db.sql(query, [v for part in parts for v in part["values"]]))
		counts = [rows.get(i, 0) for i in range(len(parts))]

	tier_counts = {name: 0 for name in TIERS}
	queue_counts = {name: 0 for name in QUEUES}
	groups = defaultdict(list)
	for part, count in zip(parts, counts):
		tier_counts[part["tier"]] += count
		if part["tier"] not in tiers:
			continue
		queue_counts[part["queue"]] += count
		if count:
			groups[TIERS.index(part["tier"]), QUEUES.index(part["queue"])].append((part, count))

	skip = (page - 1) * page_size
	keys, extra = [], {}
	for group in sorted(groups):
		needed = page_size - len(keys)
		if needed <= 0:
			break
		size = sum(count for _part, count in groups[group])
		if skip >= size:
			skip -= size
			continue
		queries, values = [], []
		for part, _count in groups[group]:
			# No table has to return more than the rows up to the end of this page.
			queries.append(
				f"""(select %s as form, %s as state, cast(name as char) as name, modified
				from `tab{part['form']}` where {part['where']} order by modified limit %s)"""
			)
			values += [part["form"], part["state"], *part["values"], skip + needed]
			extra[part["form"], part["state"]] = part
		rows = frappe.db.sql(
			" union all ".join(queries) + " order by modified, form, name limit %s, %s",
			values + [skip, needed],
		)
		keys += [(form, name, state) for form, state, name, _modified in rows]
		skip = 0

	records = _records_for([(form, name) for form, name, _state in keys], workflows)
	states = {(form, name): state for form, name, state in keys}
	for record in records:
		part = extra[record["form"], states[record["form"], str(record["name"])]]
		record.update(
			{
				"queue": part["queue"],
				"actions": part["actions"],
				"tier": part["tier"],
				"category": profile[record["form"]]["category"],
			}
		)

	info = _page_info(sum(tier_counts[t] for t in tiers), page, page_size, tiers, tier_counts, records)
	info["counts_by_queue"] = queue_counts
	return info


# Completed ─


def _completed_page(user, workflows, snapshot, profile, tiers, only_form, days, page, page_size):
	"""Records the user moved through a step, newest first."""
	forms = [only_form] if only_form else list(workflows)
	forms = [f for f in forms if f in workflows]
	since = now_datetime() - timedelta(days=days) if days else None
	handled = defaultdict(dict)
	for (_user, form, document), when in _activity([user], forms, since).items():
		handled[form][document] = when

	rows = []
	for form, documents in handled.items():
		# Work older than the snapshot window can be on a form with no tier yet.
		if form not in profile:
			profile[form] = _form_profile(user, form, snapshot)
		# Drop deleted and cancelled records. Only names are read here.
		for chunk in _chunks(list(documents)):
			for name in frappe.get_all(form, filters={"name": ["in", chunk], "docstatus": ["<", 2]}, pluck="name"):
				if str(name) in documents:
					rows.append((documents[str(name)], form, str(name)))
	tier_counts = {name: 0 for name in TIERS}
	for _when, form, _name in rows:
		tier_counts[profile[form]["tier"]] += 1
	rows = sorted((row for row in rows if profile[row[1]]["tier"] in tiers), reverse=True)

	start = (page - 1) * page_size
	selected = rows[start : start + page_size]
	records = _records_for([(form, name) for _when, form, name in selected], workflows)
	times = {(form, name): str(when) for when, form, name in selected}
	for record in records:
		record.update(
			{
				"last_action_by_user": times[record["form"], str(record["name"])],
				"tier": profile[record["form"]]["tier"],
				"category": profile[record["form"]]["category"],
			}
		)

	info = _page_info(len(rows), page, page_size, tiers, tier_counts, records)
	info["days"] = days
	return info
