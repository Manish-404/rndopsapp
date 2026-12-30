# Copyright (c) 2026, rndops and contributors
# "Put Back" — force a document's workflow state backward to an earlier state
# in its own workflow chain. Normal workflow transitions are role-gated (see
# Workflow Transition's "allowed" role), so a user who wants to send a document
# back a step usually doesn't hold the role for that specific transition. This
# module bypasses that role check by writing workflow_state directly instead of
# going through doc.save(), and instead makes the action auditable by requiring
# the acting username and recording every put-back in the Activity Log doctype.

import frappe
from frappe.utils import cint, now_datetime
from rndopsapp.rndopsapp.role_delegation.context import guarded_action

# Some workflow states are entered only by automation — a Kafka consumer
# writing workflow_state straight to the DB, never a Workflow Transition a
# user clicks — so they have no predecessor edge in the transition graph for
# the backward walk below to find. Each such state is mapped to the state
# it should be treated as equivalent-position to for Put Back purposes: the
# walk starts from the aliased state's predecessors instead, so these states
# get the same put-back chain as whatever they sit alongside in the workflow.
#
# Fund Received: Pending Rectification / Pending Reconciliation / Rejected
# are ledger-driven siblings of PENDING_APPROVAL (same priority tier in
# FundReceivedConsumerMapper._STATE_PRIORITY) — put back should go to
# PENDING_APPROVAL's own predecessor (Pending Misc. Staff Approval), not to
# PENDING_APPROVAL itself.
STATE_ALIASES = {
	("Fund Received", "Pending Rectification"): "PENDING_APPROVAL",
	("Fund Received", "Pending Reconciliation"): "PENDING_APPROVAL",
	("Fund Received", "Rejected"): "PENDING_APPROVAL",
}

# Hardcoded put-back target list for specific (doctype, state) pairs, used
# in place of the generic backward walk below. Recruitment Adhoc Contractual
# can't express "Pending Staff Approval -> Draft" as a real Workflow
# Transition (Draft's Doc Status is 0/unsubmitted, Pending Staff Approval's
# is 1/submitted, and Frappe's Workflow doctype hard-blocks any transition
# from a submitted state to an unsubmitted one) — this is exactly the gap
# this module's direct-DB-write exists to cover. The generic walk would also
# offer "Pending Head Approval" as an intermediate hop before reaching
# "Draft"; staff, RnD should only be offered "Draft" itself.
PUT_BACK_STATE_OVERRIDES = {
	("Recruitment Adhoc Contractual", "Pending Staff Approval"): ["Draft"],
	# The PI reviews the UC Staff prepared; a mistake goes back to Staff for correction,
	# never to the PI's own Draft.
	("UC Request", "Pending PI Verification"): ["Pending Staff Review"],
}


PUT_BACK_TAG = "[Put Back] "


def _get_active_workflow(doctype):
	workflows = frappe.get_all("Workflow", filters={"document_type": doctype, "is_active": 1}, pluck="name")
	if not workflows:
		workflows = frappe.get_all("Workflow", filters={"document_type": doctype}, pluck="name")
	return workflows[0] if workflows else None

# Fields that can hold a document's project number, in priority order. The
# listed put-back doctypes name it differently (project_no, project_number,
# project_code, travel_project_number, igf_project_code, ...).
PROJECT_NO_FIELDS = (
	"project_no",
	"project_number",
	"project_code",
	"travel_project_number",
	"igf_project_code",
	"upfa_project_code",
	"disbursal_project_number",
	"ex_proj_no",  # Project Staff Extension
	"applicant_prj_num",  # Project Staff Resignation
)


def _resolve_project_no(doctype, docname):
	"""
	Best-effort project number for a document: first any of PROJECT_NO_FIELDS
	that exists on the doctype and is filled, then the project_no of the
	Project Registration reached through a Link field. Returns None if the
	document carries no project reference.
	"""
	meta = frappe.get_meta(doctype)
	for fieldname in PROJECT_NO_FIELDS:
		if meta.has_field(fieldname):
			value = (frappe.db.get_value(doctype, docname, fieldname) or "").strip()
			if value:
				return value

	for df in meta.get_link_fields():
		if df.options == "Project Registration":
			project = frappe.db.get_value(doctype, docname, df.fieldname)
			if project:
				project_no = frappe.db.get_value("Project Registration", project, "project_no")
				return (project_no or project).strip()
	return None


def _loan_request_states(doctype, docname, current_state):
	"""Put-back targets of a Loan Request, or None for any other doctype. Only a Co-PI's
	loan goes through the PI, which the generic walk cannot tell from the workflow."""
	if doctype != "Loan Request":
		return None
	from rndopsapp.rndopsapp.doctype.loan_request.loan_applicant import put_back_states

	loan = frappe.db.get_value(doctype, docname, ["applied_as"], as_dict=True) or {}
	return put_back_states(loan, current_state)


def _is_administrator(*users):
	return any((u or "").strip() == "Administrator" for u in users)


@frappe.whitelist()
def get_put_back_document_states(doctype, docname):
	"""
	Returns the chain of states that precede the document's current workflow
	state, walking backwards one transition at a time — e.g. current state
	"Pending HOS Approval" -> ["Pending Staff Approval", "Draft"]. These are
	the valid "put back" targets for set_put_back_workflow_state.
	"""
	try:
		if not frappe.db.exists(doctype, docname):
			return {"status": "error", "message": "Document not found"}

		workflow = _get_active_workflow(doctype)
		if not workflow:
			return {"status": "error", "message": "No workflow found"}

		current_state = frappe.db.get_value(doctype, docname, "workflow_state")
		if not current_state:
			return {"status": "success", "current_state": None, "states": []}

		override = _loan_request_states(doctype, docname, current_state)
		if override is None:
			override = PUT_BACK_STATE_OVERRIDES.get((doctype, current_state))
		if override is not None:
			return {"status": "success", "current_state": current_state, "states": override}

		transitions = frappe.get_all(
			"Workflow Transition",
			filters={"parent": workflow},
			fields=["state", "next_state"],
		)

		# Map each state to the state(s) that transition into it, so we can
		# walk backwards from the current state to the start of the workflow.
		predecessors = {}
		for t in transitions:
			predecessors.setdefault(t.next_state, []).append(t.state)

		# Automation-only sibling states (see STATE_ALIASES) are never
		# legitimate predecessors of one another — e.g. Fund Received's
		# "Rejected" must not be offered as a put-back step on the way from
		# "Pending Rectification", just because both alias to PENDING_APPROVAL
		# and one happens to have a real Forward transition into it. Excluding
		# them from `seen` up front keeps them out of every walk except as the
		# starting current_state itself.
		aliased_states_for_doctype = {s for (dt, s) in STATE_ALIASES if dt == doctype}

		states = []
		seen = {current_state} | aliased_states_for_doctype
		state = current_state
		while True:
			preds = [p for p in predecessors.get(state) or [] if p not in seen]
			if not preds:
				# Dead end — if this is a known automation-only state (see
				# STATE_ALIASES), resume the walk from its alias's own
				# predecessors instead of giving up with an empty list.
				alias = STATE_ALIASES.get((doctype, state))
				if alias and alias not in seen:
					preds = [p for p in predecessors.get(alias) or [] if p not in seen]
				if not preds:
					break
			prev_state = preds[0]
			states.append(prev_state)
			seen.add(prev_state)
			state = prev_state

		return {"status": "success", "current_state": current_state, "states": states}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "get_put_back_document_states failed")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
@guarded_action(default_action="Put Back")
def set_put_back_workflow_state(doctype, docname, state, username, comment=None):
	"""
	Forces workflow_state back to an earlier state. Writes straight to the
	database instead of doc.save(), which is what lets this bypass the
	Workflow Transition role check that would otherwise block it. The
	username performing the put back must be supplied explicitly and is
	always recorded (together with the logged-in session user and an
	optional reason/comment) in an Activity Log entry against the document,
	so the bypass stays auditable.
	"""
	try:
		if not frappe.db.exists(doctype, docname):
			return {"status": "error", "message": "Document not found"}

		username = (username or "").strip()
		if not username:
			return {"status": "error", "message": "username is required"}

		if not state:
			return {"status": "error", "message": "state is required"}

		comment = (comment or "").strip()

		workflow = _get_active_workflow(doctype)
		if workflow:
			valid_states = frappe.get_all(
				"Workflow Document State", filters={"parent": workflow}, pluck="state"
			)
			if state not in valid_states:
				return {"status": "error", "message": f"'{state}' is not a valid state for this workflow"}

		prev_state = frappe.db.get_value(doctype, docname, "workflow_state") or "Unknown"
		loan_states = _loan_request_states(doctype, docname, prev_state)
		if loan_states is not None and state not in loan_states:
			return {"status": "error", "message": f"This Loan Request cannot be put back to '{state}'"}
		session_user = frappe.session.user

		# Every put back by anyone except Administrator is registered in Put Back
		# Registry, where project_no is mandatory — so resolve it up front and
		# refuse the put back before touching the document if it can't be found.
		register = not _is_administrator(session_user, username)
		project_no = None
		if register:
			project_no = _resolve_project_no(doctype, docname)
			if not project_no:
				return {"status": "error", "message": f"Project No not found on {doctype} {docname}; put back not registered"}

		# Direct DB write — skips doc.save() entirely, so the Workflow Transition's
		# "allowed" role restriction never gets evaluated.
		frappe.db.set_value(doctype, docname, "workflow_state", state, update_modified=False)

		# Frappe's document "Activity" tab (docinfo.workflow_logs) is built from Comment
		# records with comment_type "Workflow" — it never reads the Activity Log doctype,
		# so the entry has to be a Comment to actually show up there.
		reason_text = f" | Reason: {comment}" if comment else ""
		workflow_comment = frappe.get_doc({
			"doctype": "Comment",
			"comment_type": "Workflow",
			"reference_doctype": doctype,
			"reference_name": docname,
			"content": f"[Put Back] {username}: {prev_state} → {state}{reason_text}",
		}).insert(ignore_permissions=True)

		# The comment list shows "Comment"-type entries (Workflow-type ones only appear in the
		# Activity tab), so add the reason there too, tagged "[Put Back]" like the Fund Received
		# put backs, instead of leaving the screen to post an untagged copy of the reason.
		if comment:
			frappe.get_doc({
				"doctype": "Comment",
				"comment_type": "Comment",
				"reference_doctype": doctype,
				"reference_name": docname,
				"content": f"{PUT_BACK_TAG}{comment}",
			}).insert(ignore_permissions=True)

		registry_doc = None
		if register:
			owner = frappe.db.get_value(doctype, docname, "owner")
			owner_info = frappe.db.get_value("User", owner, ["full_name", "email"], as_dict=True) or {}
			registry_doc = frappe.get_doc({
				"doctype": "Put Back Registry",
				"project_no": project_no,
				"reference_doctype": doctype,
				"reference_name": docname,
				"document_owner": owner,
				"owner_full_name": owner_info.get("full_name"),
				"owner_email": owner_info.get("email"),
				"put_back_by": username,
				"session_user": session_user,
				"put_back_by_roles": ", ".join(sorted(frappe.get_roles(session_user))),
				"from_state": prev_state,
				"to_state": state,
				"put_back_on": now_datetime(),
				"reason": comment or None,
				"is_read": 0,
			}).insert(ignore_permissions=True)

		frappe.db.commit()

		# Pending Action Email: tell whoever the document now waits on (the
		# owner if it went back to Draft/an applicant-facing state, otherwise
		# the new Head/PI/Other PI/Mentor) — after the commit above, since
		# notify_put_back's own enqueue only fires on a later commit anyway,
		# and the write it's reporting on must already be durable. Never
		# raises: failure here must not turn a successful put back into an
		# error response.
		try:
			from rndopsapp.rndopsapp.email.pending_action.notifier import notify_put_back

			notify_put_back(
				doctype,
				docname,
				from_state=prev_state,
				to_state=state,
				put_back_by=username,
				reason=comment,
				audit_ref=(registry_doc.name if registry_doc else workflow_comment.name),
			)
		except Exception:
			frappe.log_error(frappe.get_traceback(), "Pending Action Email: notify_put_back call failed")

		return {
			"status": "success",
			"message": f"{docname} → {state}",
			"from_state": prev_state,
			"to_state": state,
			"put_back_by": username,
			"session_user": session_user,
			"comment": comment or None,
		}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "set_put_back_workflow_state failed")
		return {"status": "error", "message": str(e)}


@frappe.whitelist(methods=["GET"])
def get_my_put_back_notifications(include_read=0, mark_read=1, limit=50, start=0):
	"""
	Put Back Registry rows for forms owned by the logged-in user, newest first.

	- Default: only unread rows, which are marked read as part of the fetch
	  (mark_read=0 peeks without marking), so a second call returns only put
	  backs that arrived since.
	- include_read=1: history — read and unread rows, paginated with
	  start/limit. Nothing is marked read in this mode.

	`count` is always the number of UNREAD rows (counted before this call
	marks anything), never the number of rows returned — it drives the bell
	badge, which must clear once everything has been read.

	frappe.get_all ignores doctype permissions, so the document_owner filter
	is the only thing keeping users from seeing each other's rows. It is
	always the session user, never a request argument.
	"""
	try:
		user = frappe.session.user
		include_read = cint(include_read)
		mark_read = cint(mark_read)
		limit = cint(limit) or 50
		start = cint(start)

		owner_filter = {"document_owner": user}
		unread_count = frappe.db.count("Put Back Registry", {**owner_filter, "is_read": 0})

		filters = dict(owner_filter) if include_read else {**owner_filter, "is_read": 0}
		rows = frappe.get_all(
			"Put Back Registry",
			filters=filters,
			fields=[
				"name", "project_no", "reference_doctype", "reference_name",
				"document_owner", "owner_full_name", "put_back_by", "put_back_by_roles",
				"from_state", "to_state", "reason", "put_back_on", "creation",
				"is_read", "read_on",
			],
			order_by="put_back_on desc, creation desc",
			start=start,
			page_length=limit + 1,
		)
		has_more = len(rows) > limit
		rows = rows[:limit]

		if rows and mark_read and not include_read:
			now = now_datetime()
			for r in rows:
				frappe.db.set_value(
					"Put Back Registry", r.name, {"is_read": 1, "read_on": now}, update_modified=False
				)
				r.is_read, r.read_on = 1, now
			frappe.db.commit()

		return {
			"status": "success",
			"count": unread_count,
			"has_more": has_more,
			"notifications": rows,
		}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "get_my_put_back_notifications failed")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_put_back_states_for_role(doctype, role):
	"""
	Returns every state that sits below a given ROLE's own approval level in
	the doctype's workflow — same backward walk as get_put_back_document_states,
	but anchored to wherever `role` is the "allowed" role on a transition,
	instead of a specific document's current state.

	e.g. for "staff, RnD" (the approver at "Pending Staff Approval") this
	returns just ["Draft"]; for "Dean, RnD" (approver further along, at
	"Pending Dean Approval") it returns every state before that — "Pending
	Staff Approval", "Pending HoD Approval", "Draft", etc. — since a more
	senior role's level sits below more of the chain.
	"""
	try:
		workflow = _get_active_workflow(doctype)
		if not workflow:
			return {"status": "error", "message": "No workflow found"}

		transitions = frappe.get_all(
			"Workflow Transition",
			filters={"parent": workflow},
			fields=["state", "next_state", "allowed"],
		)

		# The role's own level(s): every state from which a transition lets
		# this role act. A role can be the approver at more than one state.
		role_states = sorted({t.state for t in transitions if t.allowed == role})
		if not role_states:
			return {"status": "success", "role": role, "role_states": [], "states": []}

		# Map each state to the state(s) that transition into it, so we can
		# walk backwards from the role's level(s) to the start of the workflow.
		predecessors = {}
		for t in transitions:
			predecessors.setdefault(t.next_state, []).append(t.state)

		# Automation-only sibling states (see STATE_ALIASES) are never
		# legitimate predecessors — same exclusion as get_put_back_document_states.
		aliased_states_for_doctype = {s for (dt, s) in STATE_ALIASES if dt == doctype}

		states = []
		seen = set(role_states) | aliased_states_for_doctype
		queue = list(role_states)
		while queue:
			state = queue.pop(0)
			for prev_state in predecessors.get(state) or []:
				if prev_state in seen:
					continue
				states.append(prev_state)
				seen.add(prev_state)
				queue.append(prev_state)

		return {"status": "success", "role": role, "role_states": role_states, "states": states}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "get_put_back_states_for_role failed")
		return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_workflow_history_trace(doctype, docname):
	"""
	Returns a chronological trace of every workflow-state hop a document has
	been through: from_state -> to_state, who did it, and which role they did
	it under (resolved by intersecting the actor's current roles against the
	"allowed" role(s) on that exact (state, next_state) Workflow Transition).

	Two sources are merged, since this app writes workflow_state two ways:
	  - "Workflow Action" rows: created automatically by Frappe's workflow
	    engine whenever a document with an active workflow is saved/submitted
	    through the normal doc.save()/doc.submit() path (which is how every
	    *forward* transition in this app's *_action.py modules happens).
	  - "Comment" rows with comment_type "Workflow": this is also where
	    set_put_back_workflow_state's audit trail lands (see its own
	    docstring) — it writes workflow_state via a direct DB write, which
	    bypasses doc.save() entirely, so those hops never create a Workflow
	    Action row and would otherwise be invisible to this trace.
	"""
	try:
		if not frappe.db.exists(doctype, docname):
			return {"status": "error", "message": "Document not found"}

		workflow = _get_active_workflow(doctype)
		transitions = []
		if workflow:
			transitions = frappe.get_all(
				"Workflow Transition",
				filters={"parent": workflow},
				fields=["state", "next_state", "allowed"],
			)

		def _roles_for_hop(from_state, to_state, actor):
			candidates = [
				t.allowed for t in transitions
				if t.state == from_state and t.next_state == to_state and t.allowed
			]
			actor_roles = set(frappe.get_roles(actor)) if actor else set()
			matched = next((r for r in candidates if r in actor_roles), None)
			return matched, sorted(set(candidates))

		# Forward hops: each "Workflow Action" row names the state the
		# document was WAITING in, and (once Completed) who advanced it out
		# of that state. Ordered by creation, row[i]'s state -> row[i+1]'s
		# state is the hop row[i].completed_by performed at row[i].modified.
		wf_actions = frappe.get_all(
			"Workflow Action",
			filters={"reference_doctype": doctype, "reference_name": docname},
			fields=["workflow_state", "status", "completed_by", "creation", "modified"],
			order_by="creation asc",
		)

		steps = []
		for i in range(len(wf_actions) - 1):
			cur, nxt = wf_actions[i], wf_actions[i + 1]
			if cur.status != "Completed" or not cur.completed_by:
				continue
			matched_role, candidate_roles = _roles_for_hop(cur.workflow_state, nxt.workflow_state, cur.completed_by)
			steps.append({
				"from_state": cur.workflow_state,
				"to_state": nxt.workflow_state,
				"performed_by": cur.completed_by,
				"role": matched_role,
				"candidate_roles": candidate_roles,
				"timestamp": cur.modified,
				"source": "workflow_action",
			})

		# Put-back hops: set_put_back_workflow_state's Comment audit trail —
		# "[Put Back] username: <from> → <to> | Reason: <text>". These bypass
		# doc.save(), so they never appear in Workflow Action above.
		import re
		put_back_comments = frappe.get_all(
			"Comment",
			filters={
				"reference_doctype": doctype,
				"reference_name": docname,
				"comment_type": "Workflow",
				"content": ["like", "[Put Back]%"],
			},
			fields=["content", "creation"],
			order_by="creation asc",
		)
		pattern = re.compile(r"^\[Put Back\] (.+?): (.+?) → (.+?)(?: \| Reason: (.*))?$")
		for c in put_back_comments:
			m = pattern.match(c.content or "")
			if not m:
				continue
			username, from_state, to_state, reason = m.groups()
			matched_role, candidate_roles = _roles_for_hop(from_state, to_state, username)
			steps.append({
				"from_state": from_state,
				"to_state": to_state,
				"performed_by": username,
				"role": matched_role,
				"candidate_roles": candidate_roles,
				"timestamp": c.creation,
				"reason": reason,
				"source": "put_back",
			})

		steps.sort(key=lambda s: s["timestamp"])

		# "Started from" — the very first forward hop out of the workflow's
		# entry state, i.e. who submitted it and under which role.
		started = steps[0] if steps and steps[0]["source"] == "workflow_action" else None

		current_state = frappe.db.get_value(doctype, docname, "workflow_state")

		return {
			"status": "success",
			"doctype": doctype,
			"docname": docname,
			"current_state": current_state,
			"started_from_state": started["from_state"] if started else (wf_actions[0].workflow_state if wf_actions else None),
			"started_by": started["performed_by"] if started else frappe.db.get_value(doctype, docname, "owner"),
			"started_role": started["role"] if started else None,
			"trace": steps,
		}
	except Exception as e:
		frappe.log_error(frappe.get_traceback(), "get_workflow_history_trace failed")
		return {"status": "error", "message": str(e)}


@frappe.whitelist(allow_guest=True)
def get_put_back_document_states_test(doctype, docname):
	"""TESTING ONLY - guest-accessible clone of get_put_back_document_states. Remove before production."""
	return get_put_back_document_states(doctype, docname)


@frappe.whitelist(allow_guest=True)
def set_put_back_workflow_state_test(doctype, docname, state, username, comment=None):
	"""
	TESTING ONLY - guest-accessible clone of set_put_back_workflow_state.
	This one WRITES to the document and already bypasses role permissions,
	so with allow_guest anyone unauthenticated can revert any document's
	workflow state. Remove before production.
	"""
	return set_put_back_workflow_state(doctype, docname, state, username, comment=comment)
