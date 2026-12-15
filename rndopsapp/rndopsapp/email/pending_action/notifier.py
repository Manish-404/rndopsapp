"""
Pending Action Email — orchestration.

Notifies the ONE named person a document is currently pending with (Head /
PI / Other PI / Mentor / applicant-on-Put-Back — see resolver.py) that it
needs their action. Separate from, and running alongside,
rndopsapp.rndopsapp.email.workflow_monitor's existing pipeline, which emails
a document's OWNER a status update. Both share the Email Send Logs doctype
as their audit trail (distinguished by `notification_type`) and the same
Celery/RabbitMQ send path (celery_app.send_status_email), but have
independent dedupe and independent kill switches.

See docs/email_manager/pending_action_notifications_plan.md for the full
design this module implements.

Entry points, by trigger path (see the plan's §4 table):
  T1  on_workflow_state_change   -- doc_events hook: on_update /
                                     on_update_after_submit / on_submit.
                                     Covers every doc.save()/doc.submit()
                                     transition.
  T2  notify_put_back             -- called from put_back_action.py after its
                                      direct `frappe.db.set_value` write
                                      (which bypasses doc_events entirely).
  T3  notify_state_write           -- called from direct_purchase.py's own
                                      `frappe.db.set_value` branch (same
                                      reason: bypasses doc_events).
  T4  notify_state_write           -- called from commitPayment.py's
                                      set_workflow_state admin override
                                      (same reason).

Every path funnels into _enqueue, which:
  - resolves nothing itself (that's resolver.py's job) -- it is handed an
    already-resolved recipient and simply logs + queues it;
  - is a no-op if the pipeline is disabled, the doctype is on the
    per-doctype disable list, or the circuit breaker has tripped;
  - registers the actual background job via frappe.enqueue(...,
    enqueue_after_commit=True) so a save that rolls back never queues
    anything -- the queue-side work only happens once the write that
    produced it has actually landed in the database.
"""

import hashlib
from urllib.parse import quote as _urlquote

import frappe
from frappe.utils import now_datetime

from rndopsapp.rndopsapp.email.pending_action.resolver import (
	resolve_pending_assignee,
	resolve_put_back_recipient,
)
from rndopsapp.rndopsapp.email.workflow_monitor import STATE_FIELD_OVERRIDES

SETTINGS_DOCTYPE = "Pending Action Email Settings"

# DocTypes opted in via Email Manager's own "Notify Pending Approver"
# checkbox (admin-facing; see docs/email_manager/pending_action_implementation.md
# "Email Manager integration"). This is the per-doctype opt-IN; Pending
# Action Email Settings.disabled_doctypes (checked separately in
# _pipeline_enabled) stays as an emergency opt-OUT that overrides it without
# an admin having to find and uncheck the right Email Manager row mid-incident.
_PENDING_ACTION_DOCTYPES_CACHE_KEY = "pending_action_email_doctypes"
_PENDING_ACTION_DOCTYPES_CACHE_TTL = 300


def _notify_pending_action_doctypes():
	cached = frappe.cache().get_value(_PENDING_ACTION_DOCTYPES_CACHE_KEY)
	if cached is not None:
		return set(cached)

	doctypes = set(
		frappe.get_all("Email Manager", filters={"notify_pending_action": 1}, pluck="module")
	)
	frappe.cache().set_value(
		_PENDING_ACTION_DOCTYPES_CACHE_KEY, list(doctypes), expires_in_sec=_PENDING_ACTION_DOCTYPES_CACHE_TTL
	)
	return doctypes


def clear_pending_action_doctypes_cache():
	"""Called from doctype/email_manager/email_manager.py's on_update/on_trash
	-- an admin ticking or unticking "Notify Pending Approver" takes effect on
	the very next save, not after a 5-minute cache delay."""
	frappe.cache().delete_value(_PENDING_ACTION_DOCTYPES_CACHE_KEY)


# ---------------------------------------------------------------------------
# T1 -- doc_events hook
# ---------------------------------------------------------------------------


def on_workflow_state_change(doc, method=None):
	"""doc_events hook (on_update / on_update_after_submit / on_submit).
	Registered in hooks.py ALONGSIDE workflow_monitor's own handler of the
	same name -- both run on every save, independently."""
	try:
		_handle_transition(doc)
	except Exception:
		# Must never break the save that triggered this.
		frappe.log_error(frappe.get_traceback(), "Pending Action Email: on_workflow_state_change failed")


def _handle_transition(doc):
	settings = _get_settings()
	if not _pipeline_enabled(settings, doc.doctype):
		return

	state_field = STATE_FIELD_OVERRIDES.get(doc.doctype, "workflow_state")
	new_state = getattr(doc, state_field, None)
	if not new_state:
		return

	doc_before = doc.get_doc_before_save()
	if not doc_before:
		# New insert (after_insert carries no "before" snapshot) -- nothing
		# to compare against, and a document can't already be "pending with"
		# someone before its first save produced a state for it.
		return

	old_state = getattr(doc_before, state_field, None)

	new_recipient = resolve_pending_assignee(doc, new_state)
	if not new_recipient:
		# Role-wide stage, field blank, ambiguous, or recipient invalid --
		# resolver.py already logged anything worth logging. Nobody to tell.
		return

	if old_state == new_state:
		# State didn't change -- only notify if the resolved person DID
		# (e.g. a Project Registration's head_approver was edited while the
		# document is still sitting at "Pending Head Approval"). Re-resolving
		# against the pre-save snapshot is cheap and doctype-agnostic.
		old_recipient = resolve_pending_assignee(doc_before, old_state)
		if old_recipient == new_recipient:
			return

	_enqueue(
		doctype=doc.doctype,
		docname=doc.name,
		state=new_state,
		old_state=old_state,
		recipient=new_recipient,
		trigger_source="Workflow",
		notification_type="Pending Action",
		event_ref=doc.modified,
		remarks=None,
		settings=settings,
	)


# ---------------------------------------------------------------------------
# T2 -- Put Back (direct DB write, bypasses doc_events)
# ---------------------------------------------------------------------------


def notify_put_back(doctype, docname, from_state, to_state, put_back_by, reason=None, audit_ref=None):
	"""
	Called by put_back_action.set_put_back_workflow_state after its direct
	`frappe.db.set_value("workflow_state", ...)` write (and its own commit)
	-- never from a hook, since that write deliberately skips doc_events.

	Recipient is resolve_put_back_recipient's call: the document owner if
	`to_state` means "back to the applicant", otherwise whoever
	resolve_pending_assignee names for `to_state` (the new Head / PI /
	Other PI / Mentor it now waits on). No fallback to "notify everyone with
	the role" if neither resolves -- consistent with every other path here.

	`audit_ref` should be the Put Back Registry row name (or, when not
	registered -- an Administrator-performed put back -- the Comment row
	name) already created by the caller: a stable, unique anchor for the
	idempotency key, instead of a wall-clock timestamp.
	"""
	try:
		settings = _get_settings()
		if not _pipeline_enabled(settings, doctype):
			return

		doc = frappe.get_doc(doctype, docname)
		recipient = resolve_put_back_recipient(doc, to_state)
		if not recipient:
			return

		remarks = f"Put back by {put_back_by}"
		if reason:
			remarks += f" — {reason}"

		_enqueue(
			doctype=doctype,
			docname=docname,
			state=to_state,
			old_state=from_state,
			recipient=recipient,
			trigger_source="Put Back",
			notification_type="Returned",
			event_ref=audit_ref or f"putback:{now_datetime().isoformat()}",
			remarks=remarks,
			settings=settings,
		)
	except Exception:
		# Put Back's own success must never depend on this.
		frappe.log_error(frappe.get_traceback(), "Pending Action Email: notify_put_back failed")


# ---------------------------------------------------------------------------
# T3 / T4 -- direct `frappe.db.set_value("workflow_state", ...)` writes that
# bypass doc_events: Direct Purchase's own post-submit action handler, and
# commitPayment.set_workflow_state's admin override.
# ---------------------------------------------------------------------------


def notify_state_write(doctype, docname, new_state, trigger_source, old_state=None, audit_ref=None):
	"""
	Called after a `frappe.db.set_value(doctype, docname, "workflow_state",
	new_state)` write that does NOT go through doc.save() -- so the
	on_workflow_state_change hook never fires for it. `trigger_source` should
	be "Direct Purchase Action" or "Admin Override" (the two real callers);
	anything else is accepted but not expected.
	"""
	try:
		settings = _get_settings()
		if not _pipeline_enabled(settings, doctype):
			return

		doc = frappe.get_doc(doctype, docname)
		recipient = resolve_pending_assignee(doc, new_state)
		if not recipient:
			return

		_enqueue(
			doctype=doctype,
			docname=docname,
			state=new_state,
			old_state=old_state,
			recipient=recipient,
			trigger_source=trigger_source,
			notification_type="Pending Action",
			event_ref=audit_ref or f"{trigger_source}:{doc.modified}",
			remarks=None,
			settings=settings,
		)
	except Exception:
		frappe.log_error(frappe.get_traceback(), "Pending Action Email: notify_state_write failed")


# ---------------------------------------------------------------------------
# Shared enqueue + the actual background job
# ---------------------------------------------------------------------------


def _enqueue(doctype, docname, state, old_state, recipient, trigger_source, notification_type, event_ref, remarks, settings):
	event_key = _make_event_key(doctype, docname, state, recipient, event_ref)

	frappe.enqueue(
		"rndopsapp.rndopsapp.email.pending_action.notifier.dispatch_pending_action_email",
		queue="short",
		enqueue_after_commit=True,
		job_name=f"pending-action-{event_key[:16]}",
		doctype_name=doctype,
		docname=docname,
		state=state,
		old_state=old_state,
		recipient=recipient,
		trigger_source=trigger_source,
		notification_type=notification_type,
		event_key=event_key,
		remarks=remarks,
	)


def dispatch_pending_action_email(
	doctype_name,
	docname,
	state,
	recipient,
	trigger_source,
	notification_type,
	event_key,
	old_state=None,
	remarks=None,
):
	"""
	Runs in the background worker (or synchronously, in a test calling it
	directly). Idempotent on `event_key`: if an Email Send Logs row for this
	exact event already exists, this is a no-op.

	Order of checks mirrors the plan's §5.1: idempotency gate first (cheapest,
	and protects against the enqueue itself ever firing twice), then
	"has the document already moved on" (Superseded), then recipient
	validity, then the circuit breaker, then the actual render + publish.
	"""
	try:
		if event_key and frappe.db.exists("Email Send Logs", {"event_key": event_key}):
			return {"status": "duplicate", "event_key": event_key}

		settings = _get_settings()

		log = frappe.get_doc(
			{
				"doctype": "Email Send Logs",
				"reference_doctype": doctype_name,
				"reference_name": docname,
				"previous_status": old_state,
				"new_status": state,
				"recipients": recipient,
				"recipient_user": recipient,
				"stage": state,
				"subject": f"[Pragati] Action required: {doctype_name} {docname} — {state}",
				"notification_type": notification_type,
				"trigger_source": trigger_source,
				"event_key": event_key,
				"remarks": remarks,
				"attempt_number": 1,
				"retry_count": 0,
				"status": "Pending",
			}
		).insert(ignore_permissions=True)
		frappe.db.commit()

		if not frappe.db.exists(doctype_name, docname):
			log.db_set({"status": "Superseded", "final_result": "Document no longer exists"}, update_modified=True)
			frappe.db.commit()
			return {"status": "superseded", "log_name": log.name}

		doc = frappe.get_doc(doctype_name, docname)
		state_field = STATE_FIELD_OVERRIDES.get(doctype_name, "workflow_state")
		current_state = getattr(doc, state_field, None)
		if current_state != state:
			log.db_set(
				{
					"status": "Superseded",
					"final_result": f"Document moved to '{current_state}' before this notification was sent.",
				},
				update_modified=True,
			)
			frappe.db.commit()
			return {"status": "superseded", "log_name": log.name}

		if not _recipient_still_valid(recipient):
			log.db_set(
				{"status": "Skipped", "final_result": "Recipient is no longer a valid, enabled user"},
				update_modified=True,
			)
			frappe.db.commit()
			return {"status": "skipped", "log_name": log.name}

		if _rate_limited(settings, exclude_name=log.name):
			log.db_set(
				{"status": "Skipped", "final_result": "Circuit breaker: notification rate limit exceeded"},
				update_modified=True,
			)
			frappe.db.commit()
			# Keyword args, not positional -- see resolver.py's identical note:
			# log_error's (title, message) order only self-corrects when the
			# first argument contains a newline, which a single-line f-string
			# here does not.
			frappe.log_error(
				title="Pending Action Email: rate limit exceeded",
				message=(
					f"Rate limit exceeded, skipped {log.name} "
					f"({doctype_name} {docname} -> {state} for {recipient})"
				),
			)
			return {"status": "skipped", "log_name": log.name}

		html = _render(doc, state, old_state, remarks, settings)

		if not settings.enabled or settings.dry_run:
			log.db_set(
				{"status": "Skipped", "final_result": "Dry-run / disabled: notification simulated, not queued"},
				update_modified=True,
			)
			frappe.db.commit()
			return {"status": "skipped", "log_name": log.name}

		from rndopsapp.rndopsapp.email.rabbitmq_client import publish_task

		task_id = publish_task(
			log_name=log.name,
			to_addresses=[recipient],
			subject=log.subject,
			html_body=html,
		)
		log.db_set({"task_id": task_id, "status": "Pending"}, update_modified=True)
		frappe.db.commit()
		return {"status": "queued", "log_name": log.name}

	except Exception:
		frappe.log_error(
			frappe.get_traceback(),
			f"Pending Action Email: dispatch_pending_action_email failed ({doctype_name} {docname})",
		)
		return {"status": "error"}


# ---------------------------------------------------------------------------
# Settings, idempotency key, recipient re-validation, rate limiting, render
# ---------------------------------------------------------------------------


def _get_settings():
	try:
		return frappe.get_single(SETTINGS_DOCTYPE)
	except Exception:
		# Doctype not migrated yet (fresh clone before `bench migrate`) --
		# fail closed: pipeline behaves as disabled rather than raising.
		return frappe._dict(enabled=0, dry_run=1, disabled_doctypes="", rate_limit_count=500, rate_limit_window_minutes=10, frontend_base_url=None)


def _pipeline_enabled(settings, doctype):
	"""Three gates, all must pass:
	  1. The global kill switch (Pending Action Email Settings.enabled).
	  2. The emergency opt-out list (Settings.disabled_doctypes) -- checked
	     before the opt-in below, so it always wins regardless of (3).
	  3. The per-doctype opt-in (Email Manager.notify_pending_action) -- a
	     DocType must be EXPLICITLY ticked on to get pending-action emails
	     at all; there is no doctype-wide default-on behavior here, unlike
	     resolver.py's per-STATE rules, which are fixed in code regardless
	     of this setting.
	"""
	if not settings.enabled:
		return False
	disabled = {d.strip() for d in (settings.disabled_doctypes or "").splitlines() if d.strip()}
	if doctype in disabled:
		return False
	return doctype in _notify_pending_action_doctypes()


def _make_event_key(doctype, docname, state, recipient, event_ref):
	raw = "|".join(str(p) for p in (doctype, docname, state, recipient, event_ref))
	return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def _recipient_still_valid(recipient):
	recipient = (recipient or "").strip()
	if not recipient or recipient in ("Administrator", "Guest"):
		return False
	return bool(frappe.db.get_value("User", recipient, "enabled"))


def _rate_limited(settings, exclude_name=None):
	"""True once `rate_limit_count` OTHER Pending-Action/Returned
	notifications have already been logged (any status) in the trailing
	`rate_limit_window_minutes` -- a circuit breaker against a resolver bug
	silently fanning out, independent of the per-event MAX_RECIPIENTS=1 cap
	already enforced upstream in resolver.py by construction.

	`exclude_name` must be the current event's own just-inserted Email Send
	Logs row: counting it would make this trip on the very first event of
	any run with rate_limit_count=1 (N allowed really meant N-1), since by
	the time this check runs that row already exists and is committed.
	"""
	count = int(settings.rate_limit_count or 0)
	window = int(settings.rate_limit_window_minutes or 0)
	if count <= 0 or window <= 0:
		return False
	since = frappe.utils.add_to_date(now_datetime(), minutes=-window)
	filters = {
		"notification_type": ["in", ["Pending Action", "Returned"]],
		# Only emails that were really queued/sent count. Skipped (dry run, rate
		# limited, disabled recipient) and Superseded rows must not use up the limit.
		"status": ["in", ["Pending", "Retrying", "Success", "Failed"]],
		"creation": [">=", since],
	}
	if exclude_name:
		filters["name"] = ["!=", exclude_name]
	recent = frappe.db.count("Email Send Logs", filters)
	return recent >= count


def _render(doc, state, old_state, remarks, settings):
	"""Generic (doctype-agnostic) HTML body -- deliberately NOT wired through
	Email Manager / Email Notification Template, since that pipeline is
	configured per-doctype/per-status by an admin and this one is a single
	fixed layout shared by every doctype. frappe.render_template does NOT
	autoescape, so every value in _TEMPLATE must carry `| e`: remarks and
	title are user-typed."""
	from rndopsapp.rndopsapp.put_back_action import _resolve_project_no

	project_no = None
	try:
		project_no = _resolve_project_no(doc.doctype, doc.name)
	except Exception:
		pass

	meta = frappe.get_meta(doc.doctype)
	title_field = meta.title_field if meta.title_field else ("title" if meta.has_field("title") else None)
	title = doc.get(title_field) if title_field else None

	link = _build_link(doc.doctype, doc.name, settings)

	return frappe.render_template(
		_TEMPLATE,
		{
			"doc": doc.as_dict(),
			"doctype": doc.doctype,
			"docname": doc.name,
			"state": state,
			"old_state": old_state,
			"project_no": project_no,
			"title": title,
			"remarks": remarks,
			"link": link,
			"frappe": frappe,
		},
	)


def _build_link(doctype, docname, settings):
	base = (settings.frontend_base_url or "").strip().rstrip("/")
	if base:
		return f"{base}/app/{_urlquote(doctype)}/{_urlquote(docname)}"
	return "https://pragati.iitg.ac.in/login"


_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<body style="margin:0;padding:0;background-color:#f3f4f6;font-family:Arial,Helvetica,sans-serif;">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background-color:#f3f4f6;padding:24px 0;">
  <tr>
    <td align="center">
      <table role="presentation" width="480" cellpadding="0" cellspacing="0" style="background-color:#ffffff;border-radius:8px;overflow:hidden;border:1px solid #e5e7eb;">
        <tr>
          <td style="background-color:#b45309;padding:16px 24px;">
            <span style="color:#ffffff;font-size:16px;font-weight:bold;letter-spacing:.3px;">Pragati</span>
            <span style="color:#ffffff;opacity:.85;font-size:12px;float:right;margin-top:3px;">Action Required</span>
          </td>
        </tr>
        <tr>
          <td style="padding:24px;">
            <p style="margin:0 0 4px;font-size:13px;color:#6b7280;font-weight:bold;">{{ doctype | e }}</p>
            <h2 style="margin:0 0 12px;font-size:18px;color:#111827;">{{ state | e }}</h2>
            <p style="margin:0 0 16px;font-size:14px;color:#374151;line-height:1.5;">
              <strong>{{ docname | e }}</strong>{% if title %} ({{ title | e }}){% endif %} is waiting for your action{% if old_state %}, having moved from <strong>{{ old_state | e }}</strong>{% endif %}.
            </p>
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="font-size:13px;color:#374151;border-collapse:collapse;margin-bottom:20px;">
              <tr>
                <td style="padding:6px 0;color:#6b7280;width:140px;">Reference No.</td>
                <td style="padding:6px 0;font-weight:bold;">{{ docname | e }}</td>
              </tr>
              {% if project_no %}
              <tr>
                <td style="padding:6px 0;color:#6b7280;">Project</td>
                <td style="padding:6px 0;">{{ project_no | e }}</td>
              </tr>
              {% endif %}
              <tr>
                <td style="padding:6px 0;color:#6b7280;">Pending Action</td>
                <td style="padding:6px 0;">{{ state | e }}</td>
              </tr>
              {% if remarks %}
              <tr>
                <td style="padding:6px 0;color:#6b7280;">Remarks</td>
                <td style="padding:6px 0;">{{ remarks | e }}</td>
              </tr>
              {% endif %}
            </table>
            <table role="presentation" cellpadding="0" cellspacing="0">
              <tr>
                <td style="border-radius:6px;background-color:#b45309;">
                  <a href="{{ link | e }}" style="display:inline-block;padding:10px 20px;font-size:13px;color:#ffffff;text-decoration:none;font-weight:bold;">
                    Open in Pragati
                  </a>
                </td>
              </tr>
            </table>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
</body>
</html>
"""


__all__ = [
	"on_workflow_state_change",
	"notify_put_back",
	"notify_state_write",
	"dispatch_pending_action_email",
]
