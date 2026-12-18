"""Put-back / return report, split into research / consultancy / others, with Pending Rectification.

A "put back" (a document sent back to an earlier person) is not stored as one row. It is seen in:
  * Comment rows written by the put-back action:
        "[Put Back] user: Pending Staff Approval -> Draft | Reason: ..."
        "Put back to Submitter (Draft) by user from Pending Head Approval"
        "<strong>Action: Put Back to PI</strong><br>reason"
        "[Put Back to PI] reason"
  * Staff Activity Log rows that move a document back to Draft (the log has no put-back action).
This endpoint merges both and returns one row per document with its DocType, module and project number.
"""
import re

import frappe
from frappe.utils import cint, strip_html

ALLOWED_ROLES = {"System Manager", "staff, RnD"}
_PB_REGEX = r"^(\[Put Back|Put back|<strong>Action: Put Back)"
_BRACKET = re.compile(r"^\[Put Back[^\]]*\]\s*(?P<u>[^\s:]+@[^\s:]+):\s*(?P<f>.+?)\s*(?:→|->)\s*(?P<t>.+?)\s*\|\s*Reason:\s*(?P<r>.*)$", re.S)
_SUBMITTER = re.compile(r"^Put back to (?P<t>.+?) by (?P<u>\S+) from (?P<f>.+)$", re.S)
_ACTION = re.compile(r"^Action:\s*(?P<a>Put Back[^\n]*?)\s*(?P<r>.*)$", re.S)
_col_cache = {}
# the field that holds the project number differs per form
_PROJECT_COLS = ("project_no", "project_number", "travel_project_number", "disbursal_project_number",
	"applicant_prj_num", "ex_proj_no", "upfa_project_code", "project_code", "refnum_prj_num")
_PROJECT_LINK_COLS = ("prjreg_title",)


def _require_access():
	if frappe.session.user == "Guest" or not (ALLOWED_ROLES & set(frappe.get_roles())):
		frappe.throw("Not permitted", frappe.PermissionError)


def _parse(content):
	raw = (content or "").strip()
	text = strip_html(raw.replace("<br>", "\n")).strip()
	out = {"by": None, "from_state": None, "to_state": None, "reason": None, "kind": "Put Back"}
	m = _BRACKET.match(text)
	if m:
		out.update(by=m["u"], from_state=m["f"], to_state=m["t"], reason=m["r"].strip())
		return out
	m = _SUBMITTER.match(text)
	if m:
		out.update(by=m["u"], from_state=m["f"].strip(), to_state=m["t"])
		return out
	m = _ACTION.match(text)
	if m:
		out.update(kind=m["a"].strip(), reason=m["r"].strip() or None)
		return out
	m = re.match(r"^\[(Put Back[^\]]*)\]\s*(.*)$", text, re.S)
	if m:
		out.update(kind=m[1], reason=m[2].strip() or None)
	return out


def _has_col(doctype, col):
	key = (doctype, col)
	if key not in _col_cache:
		try:
			_col_cache[key] = frappe.db.has_column(doctype, col)
		except Exception:
			_col_cache[key] = False
	return _col_cache[key]


def _project_no(doctype, name, logged=None):
	if logged:
		return logged
	for col in _PROJECT_COLS:
		if _has_col(doctype, col):
			v = frappe.db.get_value(doctype, name, col)
			if v:
				return str(v)
	# forms that only link to a Project Registration document (e.g. Fund Received.prjreg_title)
	for col in _PROJECT_LINK_COLS:
		if _has_col(doctype, col):
			ref = frappe.db.get_value(doctype, name, col)
			if ref:
				return frappe.db.get_value("Project Registration", ref, "project_no") or None
	return None


@frappe.whitelist()
def get_put_back_documents(from_date=None, to_date=None, doctype=None, project_no=None,
		module=None, include_events=1, limit=100, start=0):
	"""Documents that were put back / returned, one row each, newest first.

	Each row: doctype, docname, module, project_no, put_back_count, last_put_back, current_state and
	(with include_events) the events [{when, by, from_state, to_state, reason, kind, source}].
	Result is grouped as research / consultancy / others (project type of the project number; PDF, DPF, Other and unknown go to others). A document in a Pending Rectification state is flagged pending_rectification even if never put back.
	Documents whose current state is Approved are left out.
	Filters: from_date/to_date (YYYY-MM-DD), doctype, project_no, module. Paged by limit/start (max 500).
	"""
	_require_access()
	limit = min(max(cint(limit), 1), 500)
	start = max(cint(start), 0)

	cond, vals = ["c.comment_type in ('Comment','Workflow')", "c.content regexp %(rx)s"], {"rx": _PB_REGEX}
	lcond, lvals = ["l.to_state = 'Draft'", "l.from_state != 'Draft'"], {}
	if from_date:
		cond.append("c.creation >= %(fd)s"); lcond.append("l.timestamp >= %(fd)s"); vals["fd"] = lvals["fd"] = from_date
	if to_date:
		cond.append("c.creation < date_add(%(td)s, interval 1 day)"); lcond.append("l.timestamp < date_add(%(td)s, interval 1 day)")
		vals["td"] = lvals["td"] = to_date
	if doctype:
		cond.append("c.reference_doctype = %(dt)s"); lcond.append("l.doctype_name = %(dt)s"); vals["dt"] = lvals["dt"] = doctype

	comments = frappe.db.sql(
		f"select c.reference_doctype dt, c.reference_name dn, c.creation ts, c.owner, c.content "
		f"from tabComment c where {' and '.join(cond)} order by c.creation", vals, as_dict=True)
	logs = frappe.db.sql(
		f"select l.doctype_name dt, l.document_name dn, l.timestamp ts, l.user, l.from_state, l.to_state, l.project_no "
		f"from `tabStaff Activity Log` l where {' and '.join(lcond)} order by l.timestamp", lvals, as_dict=True)

	docs, logged_project = {}, {}
	for c in comments:
		p = _parse(c.content)
		ev = {"when": str(c.ts), "by": p["by"] or c.owner, "from_state": p["from_state"], "to_state": p["to_state"],
			"reason": p["reason"], "kind": p["kind"], "source": "comment"}
		docs.setdefault((c.dt, c.dn), []).append(ev)
	for key, evs in docs.items():
		# the same put back is written as a Workflow comment and as the plain reason comment: keep one
		evs.sort(key=lambda e: e["when"])
		kept = []
		for e in evs:
			twin = next((k for k in kept if k["reason"] == e["reason"] and abs(
				(frappe.utils.get_datetime(k["when"]) - frappe.utils.get_datetime(e["when"])).total_seconds()) < 120), None)
			if twin:
				for f in ("from_state", "to_state", "by"):
					twin[f] = twin[f] or e[f]
			else:
				kept.append(e)
		docs[key] = kept
	for l in logs:
		key = (l.dt, l.dn)
		if l.project_no:
			logged_project[key] = l.project_no
		# the put-back comment is written seconds after the state change - don't count it twice
		if any(e["source"] == "comment" and abs((frappe.utils.get_datetime(e["when"]) - l.ts).total_seconds()) < 600
				for e in docs.get(key, [])):
			continue
		docs.setdefault(key, []).append({"when": str(l.ts), "by": l.user, "from_state": l.from_state, "to_state": l.to_state,
			"reason": None, "kind": "Returned to Draft", "source": "activity_log"})

	# documents sitting in a "Pending Rectification" style state right now (even if never put back)
	rect = {}
	for dt in _rectification_doctypes():
		if doctype and dt != doctype:
			continue
		for name, st in frappe.db.sql(
				f"select name, workflow_state from `tab{dt}` where workflow_state like %s", ("%ectif%",)):
			rect[(dt, name)] = st
			docs.setdefault((dt, name), [])

	mod_cache, rows = {}, []
	for (dt, dn), events in docs.items():
		if not frappe.db.exists("DocType", dt):
			continue
		if dt not in mod_cache:
			mod_cache[dt] = frappe.db.get_value("DocType", dt, "module")
		if module and mod_cache[dt] != module:
			continue
		exists = frappe.db.exists(dt, dn)
		pno = _project_no(dt, dn, logged_project.get((dt, dn))) if exists else logged_project.get((dt, dn))
		if project_no and (pno or "") != str(project_no):
			continue
		events.sort(key=lambda e: e["when"])
		state = frappe.db.get_value(dt, dn, "workflow_state") if exists and _has_col(dt, "workflow_state") else None
		if (state or "").strip().lower() == "approved":
			continue  # already approved - the put back is resolved, so it is not reported
		rect_events = [e for e in events if "ectif" in ((e["from_state"] or "") + (e["to_state"] or ""))]
		row = {"doctype": dt, "docname": dn, "module": mod_cache[dt], "project_no": pno,
			"project_category": _category(pno),
			"put_back_count": len(events), "last_put_back": events[-1]["when"] if events else None,
			"current_state": state,
			"pending_rectification": (dt, dn) in rect or "ectif" in (state or ""),
			"went_through_rectification": bool(rect_events)}
		if cint(include_events):
			row["events"] = events
		rows.append(row)

	rows.sort(key=lambda r: r["last_put_back"] or "", reverse=True)
	groups = {"research": [], "consultancy": [], "others": []}
	for r in rows:
		groups[r["project_category"]].append(r)
	summary = {k: {"documents": len(v), "put_backs": sum(x["put_back_count"] for x in v),
		"pending_rectification": sum(1 for x in v if x["pending_rectification"])} for k, v in groups.items()}
	# page each category separately so the three lists stay independent
	return {"total_documents": len(rows), "total_put_backs": sum(r["put_back_count"] for r in rows),
		"total_pending_rectification": sum(1 for r in rows if r["pending_rectification"]),
		"summary": summary, "start": start, "limit": limit,
		"research": groups["research"][start:start + limit],
		"consultancy": groups["consultancy"][start:start + limit],
		"others": groups["others"][start:start + limit]}


def _rectification_doctypes():
	"""DocTypes whose workflow has a state with 'rectification' in its name."""
	return [r[0] for r in frappe.db.sql(
		"""select distinct w.document_type from `tabWorkflow Transition` t join tabWorkflow w on w.name = t.parent
		where (t.state like '%ectif%' or t.next_state like '%ectif%') and w.is_active = 1""")]


_cat_cache = {}


def _category(project_no):
	"""research / consultancy / others - from the Project Registration that owns this project number."""
	if not project_no:
		return "others"
	if project_no not in _cat_cache:
		t = frappe.db.get_value("Project Registration", {"project_no": project_no}, "project_type")
		_cat_cache[project_no] = {"Research": "research", "Consultancy": "consultancy"}.get(t, "others")
	return _cat_cache[project_no]
