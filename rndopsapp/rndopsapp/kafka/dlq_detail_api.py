# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

"""Read-only lookup of a commit DLQ event and the logs tied to its Frappe app ID."""

import frappe
from frappe import _
from frappe.utils import cint


COMMIT_DLQ_TOPIC = "account-head-commit-events-dlq"
MAX_ROWS = 100


def _require_source_document_access(staging):
	"""Allow admins or users who can read a source document represented by staging."""
	if "System Manager" in frappe.get_roles(frappe.session.user):
		return
	for row in staging:
		if row.reference_doctype and row.reference_name and frappe.has_permission(
			row.reference_doctype, "read", doc=row.reference_name
		):
			return
	frappe.throw(
		_("You do not have permission to view this document's DLQ details."),
		frappe.PermissionError,
	)


def _rows(query, values):
	return frappe.db.sql(query, values, as_dict=True)


def _payload_dict(value):
	if isinstance(value, dict):
		return value
	try:
		return frappe.parse_json(value or "{}")
	except (TypeError, ValueError):
		return {}


def _dlq_reason(raw_payload, consumer_logs, error_logs):
	"""Extract an explicit rejection reason if one was actually persisted."""
	payload = _payload_dict(raw_payload)
	for data in (payload, payload.get("data") if isinstance(payload.get("data"), dict) else {}):
		for key in ("error", "errorMessage", "error_message", "failureReason", "failure_reason", "reason"):
			value = data.get(key)
			if isinstance(value, str) and value.strip():
				return value.strip()
	for row in consumer_logs:
		for value in (row.failure_reason, row.error_type):
			if value and str(value).strip():
				return str(value).strip()
	for row in error_logs:
		text = row.error or ""
		for line in text.splitlines():
			if "commitAmount" in line or "commit amount" in line.lower():
				return line.strip()[:500]
	return None


def _source_document(staging):
	"""Return the current source document status for the matched staging row."""
	if not staging:
		return None
	row = staging[0]
	doctype, name = row.reference_doctype, row.reference_name
	if not doctype or not name or not frappe.db.exists("DocType", doctype) or not frappe.db.exists(doctype, name):
		return None
	fields = [field for field in ("docstatus", "workflow_state", "modified") if field == "docstatus" or frappe.db.has_column(doctype, field)]
	values = frappe.db.get_value(doctype, name, fields, as_dict=True) or {}
	return {
		"doctype": doctype,
		"name": name,
		"docstatus": values.get("docstatus"),
		"workflow_state": values.get("workflow_state"),
		"modified": str(values.get("modified")) if values.get("modified") else None,
		"status": "Committed" if values.get("docstatus") == 1 else (values.get("workflow_state") or "Not submitted"),
	}


def _payment_dlq_logs(frap_app_id, staging, include_payload):
	"""Find payment-consumer DLQ logs linked by source app ID or project/account head."""
	conditions = ["reference_name = %s"]
	values = [frap_app_id]
	for row in staging:
		payload = _payload_dict(row.payload)
		project = payload.get("project_name") or payload.get("projectNumber")
		account_head_id = payload.get("account_head_id") or payload.get("accountHeadId")
		budget_head = payload.get("budget_head") or payload.get("budgetHead")
		if account_head_id in (None, "") and budget_head:
			account_head_id = frappe.db.get_value("Budget Head", budget_head, "id")
			if account_head_id in (None, ""):
				account_head_id = frappe.db.get_value("Budget Head", budget_head, "idx")
		if not project and row.reference_doctype and row.reference_name and frappe.db.has_column(row.reference_doctype, "project_number"):
			project = frappe.db.get_value(row.reference_doctype, row.reference_name, "project_number")
		if project:
			project = (
				frappe.db.get_value("Project Registration", {"project_no": project}, "project_no")
				or frappe.db.get_value("Project Registration", project, "project_no")
				or project
			)
		try:
			account_head_id = int(account_head_id) if account_head_id not in (None, "") else None
		except (TypeError, ValueError):
			account_head_id = None
		if project and account_head_id is not None:
			conditions.append("(project_number = %s AND account_head_id = %s)")
			values.extend((str(project), account_head_id))
	if not conditions:
		return []
	raw_projection = "raw_payload" if include_payload else "NULL AS raw_payload"
	return frappe.db.sql(
		f"""SELECT name, creation, project_number, account_head_id, error_type,
		error_message, reference_doctype, reference_name, consumer_name, original_topic,
		dlq_topic, identifier_raw, failed_at, {raw_projection}
		FROM `tabKafka Payment DLQ Log`
		WHERE {' OR '.join(f'({condition})' for condition in conditions)}
		ORDER BY creation DESC LIMIT %s""",
		(*values, MAX_ROWS),
		as_dict=True,
	)


def _journey(staging, publish_logs, dlq_messages, consumer_logs, error_logs, source_document):
	"""Build the event sequence and label inferred steps as such."""
	steps = []
	for row in reversed(staging):
		payload = _payload_dict(row.payload)
		steps.append({
			"step": "commit_staged",
			"label": "Commit staged",
			"time": str(row.creation) if row.creation else None,
			"message": f"{row.name} · {payload.get('trigger_state') or 'trigger state not recorded'}",
			"evidence_id": row.name,
			"status": row.status,
			"trigger_state": payload.get("trigger_state"),
		})
	for row in reversed(publish_logs):
		steps.append({
			"step": "published",
			"label": "Approved and published",
			"time": str(row.creation) if row.creation else None,
			"message": f"{row.topic} · partition {row.partition} · offset {row.offset}",
			"evidence_id": row.name,
			"status": row.status,
		})
	if dlq_messages:
		latest_dlq = dlq_messages[0]
		steps.append({
			"step": "received_by_accounts",
			"label": "Received by Accounts",
			"time": None,
			"message": "The later DLQ response confirms Accounts consumed the original commit; a separate receipt time is not stored here.",
			"evidence_id": latest_dlq.name,
			"inferred": True,
		})
		for row in reversed(dlq_messages):
			steps.append({
				"step": "rejected_by_ledger",
				"label": "Rejected by ledger",
				"time": str(row.creation) if row.creation else (str(row.failed_at) if getattr(row, "failed_at", None) else None),
				"message": _dlq_reason(row.raw_payload, consumer_logs, error_logs) or "The DLQ record does not include a rejection reason; see the returned error logs.",
				"evidence_id": row.name,
			})
	if source_document and source_document["status"] == "Committed":
		steps.append({
			"step": "source_document_committed",
			"label": "Committed",
			"time": source_document["modified"],
			"message": "The Frappe source document remains submitted; this does not mean Accounts accepted the ledger commit.",
			"evidence_id": source_document["name"],
		})
	return steps


@frappe.whitelist()
def get_dlq_message_details(frap_app_id, include_payload=1):
	"""Return staged message, commit DLQ entries, and related persisted error logs.

	Call with ``frap_app_id`` (the app/form ID, e.g. ``20261214MiSCoM008052``).
	System Manager or a user with read access to the staged source document can
	access the endpoint. This endpoint is read-only and does not contact Kafka or
	the external Accounts service.
	"""
	frap_app_id = str(frap_app_id or "").strip()
	if not frap_app_id:
		frappe.throw(_("frap_app_id is required."))

	include_payload = cint(include_payload)
	payload_projection = "payload" if include_payload else "NULL AS payload"
	raw_projection = "raw_payload" if include_payload else "NULL AS raw_payload"

	# Commit staging stores the app ID in snake_case; the incoming DLQ and
	# consumer log payloads store it in data.frapAppId.
	staging = _rows(
		f"""SELECT name, creation, modified, reference_doctype, reference_name,
		status, error_message, {payload_projection}
		FROM `tabKafka Commit Staging`
		WHERE CASE WHEN JSON_VALID(payload) THEN JSON_UNQUOTE(JSON_EXTRACT(payload, '$.frap_app_id')) END = %s
		   OR CASE WHEN JSON_VALID(payload) THEN JSON_UNQUOTE(JSON_EXTRACT(payload, '$.frapAppId')) END = %s
		ORDER BY creation DESC LIMIT %s""",
		(frap_app_id, frap_app_id, MAX_ROWS),
	)
	_require_source_document_access(staging)

	dlq_messages = _rows(
		f"""SELECT name, creation, source_topic, event_type, reference_doctype,
		reference_name, project_number, previous_workflow_state, reverted, {raw_projection}
		FROM `tabKafka Event DLQ Log`
		WHERE source_topic = %s
		  AND (CASE WHEN JSON_VALID(raw_payload) THEN JSON_UNQUOTE(JSON_EXTRACT(raw_payload, '$.data.frapAppId')) END = %s
		       OR CASE WHEN JSON_VALID(raw_payload) THEN JSON_UNQUOTE(JSON_EXTRACT(raw_payload, '$.frapAppId')) END = %s)
		ORDER BY creation DESC LIMIT %s""",
		(COMMIT_DLQ_TOPIC, frap_app_id, frap_app_id, MAX_ROWS),
	)

	consumer_logs = _rows(
		f"""SELECT name, creation, topic, event_type, status, reference_name,
		handler, error_type, failure_reason, processing_log, {payload_projection}
		FROM `tabKafka Consumer Data Log`
		WHERE (topic = %s OR topic = %s)
		  AND (reference_name = %s
		       OR CASE WHEN JSON_VALID(payload) THEN JSON_UNQUOTE(JSON_EXTRACT(payload, '$.data.frapAppId')) END = %s
		       OR CASE WHEN JSON_VALID(payload) THEN JSON_UNQUOTE(JSON_EXTRACT(payload, '$.frapAppId')) END = %s)
	ORDER BY creation DESC LIMIT %s""",
		(COMMIT_DLQ_TOPIC, "account-head-commit-events", frap_app_id, frap_app_id, frap_app_id, MAX_ROWS),
	)

	publish_logs = _rows(
		f"""SELECT name, creation, topic, event_type, status, reference_name,
		`partition`, `offset`, sent_to_dlq, error_message, {payload_projection}
		FROM `tabKafka Publish Data Log`
		WHERE (JSON_VALID(payload) AND
		       (JSON_UNQUOTE(JSON_EXTRACT(payload, '$.frap_app_id')) = %s
		        OR JSON_UNQUOTE(JSON_EXTRACT(payload, '$.data.frapAppId')) = %s
		        OR JSON_UNQUOTE(JSON_EXTRACT(payload, '$.frapAppId')) = %s))
		   OR reference_name = %s
		ORDER BY creation DESC LIMIT %s""",
		(frap_app_id, frap_app_id, frap_app_id, frap_app_id, MAX_ROWS),
	)

	# Include the staged document name too, because some Error Log entries name
	# the source record rather than the Frappe app ID.
	identifiers = {frap_app_id}
	identifiers.update(row.reference_name for row in staging if row.reference_name)
	error_terms = []
	error_values = []
	for identifier in sorted(identifiers):
		error_terms.append("method LIKE %s OR error LIKE %s")
		pattern = f"%{identifier}%"
		error_values.extend((pattern, pattern))
	error_logs = []
	if error_terms:
		error_logs = _rows(
			f"""SELECT name, creation, method, error
			FROM `tabError Log`
			WHERE ({' OR '.join(f'({term})' for term in error_terms)})
			ORDER BY creation DESC LIMIT %s""",
			(*error_values, MAX_ROWS),
		)
		if not include_payload:
			# The query above intentionally returns full text by default. When callers
			# ask for metadata only, preserve the row identity but omit stack traces.
			for row in error_logs:
				row.error = None

	source_document = _source_document(staging)
	payment_dlq_logs = _payment_dlq_logs(frap_app_id, staging, include_payload)
	journey = _journey(staging, publish_logs, dlq_messages, consumer_logs, error_logs, source_document)
	payment_journey = [
		{
			"step": "payment_rejected_by_accounts",
			"label": "AccountHeadPayment rejected by Accounts",
			"time": str(row.failed_at or row.creation) if (row.failed_at or row.creation) else None,
			"message": row.error_message or row.error_type or "Accounts rejected the payment; no reason was recorded.",
			"evidence_id": row.name,
			"topic": row.original_topic,
			"dlq_topic": row.dlq_topic,
			"error_type": row.error_type,
			"project_number": row.project_number,
			"account_head_id": row.account_head_id,
		}
		for row in reversed(payment_dlq_logs)
	]

	return {
		"frap_app_id": frap_app_id,
		"found": bool(staging or publish_logs or dlq_messages or consumer_logs or error_logs or payment_dlq_logs),
		"staging": staging,
		"publish_logs": publish_logs,
		"dlq_messages": dlq_messages,
		"consumer_logs": consumer_logs,
		"error_logs": error_logs,
		"payment_dlq_logs": payment_dlq_logs,
		"source_document": source_document,
		"journey": journey,
		"payment_journey": payment_journey,
		"not_available": ["External Accounts service logs are not stored in this Frappe site; the payment consumer's persisted DLQ error is returned when available."],
	}
