# Copyright (c) 2026, rndops and contributors
# Kafka Data API - read-only endpoints for displaying Kafka traffic in the frontend.
#
# Kafka messages are not read live from the broker here. Every message this
# app publishes or consumes is already recorded in two log doctypes, so the
# frontend reads those (fast, filterable, paginated, no broker connection):
#
#   - Kafka Publish Data Log   -> messages we PRODUCED
#   - Kafka Consumer Data Log  -> messages we CONSUMED (incl. DLQ hits)
#
# Endpoints (all GET-able; System Manager or 'staff, RnD' role):
#   get_kafka_data_summary()                 -> counts per direction/status/topic
#   list_kafka_messages(direction, ...)      -> paginated list, payload omitted
#   get_kafka_message(direction, name)       -> one row incl. parsed payload
#
# For per-project end-to-end tracing use trace_api.get_kafka_trace; for DLQ
# management use dlq_control_api.

import json

import frappe

DOCTYPES = {
    "consumer": "Kafka Consumer Data Log",
    "publish": "Kafka Publish Data Log",
}

LIST_FIELDS = {
    "consumer": [
        "name", "project_number", "topic", "event_type", "status", "reference_name",
        "handler", "is_dlq", "partition", "offset", "duration_ms",
        "error_type", "failure_reason", "creation",
    ],
    "publish": [
        "name", "project_number", "topic", "event_type", "status", "reference_name",
        "kafka_key", "source", "attempts", "partition", "offset",
        "sent_to_dlq", "error_message", "creation",
    ],
}

MAX_PAGE_SIZE = 200
MAX_PAGE_SIZE_WITH_PAYLOAD = 50  # payloads are large; keep responses bounded


# Roles allowed to view Kafka messages. The log doctypes themselves only grant
# read to System Manager, so after this check the queries below run with
# ignore_permissions=True (read-only endpoints; payloads hold project data).
ALLOWED_ROLES = {"System Manager", "staff, RnD"}


def _require_access():
    if not ALLOWED_ROLES.intersection(frappe.get_roles(frappe.session.user)):
        frappe.throw("You are not permitted to view Kafka messages.", frappe.PermissionError)


def _doctype(direction):
    direction = (direction or "").strip().lower()
    if direction not in DOCTYPES:
        frappe.throw("direction must be 'consumer' or 'publish'.", frappe.ValidationError)
    return direction, DOCTYPES[direction]


def _parse_payload(text):
    if not text:
        return None
    try:
        return json.loads(text)
    except (TypeError, ValueError):
        return text  # not JSON - hand it back verbatim rather than hiding it


@frappe.whitelist()
def list_kafka_messages(
    direction="consumer",
    topic=None,
    status=None,
    project_number=None,
    event_type=None,
    reference_name=None,
    search=None,
    from_date=None,
    to_date=None,
    page=1,
    page_size=50,
    include_payload=0,
):
    """Paginated Kafka message log, newest first.

    include_payload=1 adds the parsed JSON `payload` to every row (page_size is then
    capped at 50). Without it the payload is left out; fetch one with get_kafka_message.
    """
    _require_access()
    direction, doctype = _doctype(direction)

    page = max(int(page or 1), 1)
    include_payload = str(include_payload).lower() in ("1", "true", "yes")
    max_size = MAX_PAGE_SIZE_WITH_PAYLOAD if include_payload else MAX_PAGE_SIZE
    page_size = min(max(int(page_size or 50), 1), max_size)

    filters = []
    for field, value in (
        ("topic", topic),
        ("status", status),
        ("project_number", project_number),
        ("event_type", event_type),
        ("reference_name", reference_name),
    ):
        if value:
            filters.append([doctype, field, "=", value])
    if from_date:
        filters.append([doctype, "creation", ">=", from_date])
    if to_date:
        # inclusive of the whole end day when a bare date is passed
        end = f"{to_date} 23:59:59" if len(str(to_date)) <= 10 else to_date
        filters.append([doctype, "creation", "<=", end])

    or_filters = None
    if search:
        like = f"%{search}%"
        or_filters = [
            [doctype, "project_number", "like", like],
            [doctype, "reference_name", "like", like],
            [doctype, "event_type", "like", like],
            [doctype, "topic", "like", like],
        ]

    total = frappe.get_all(
        doctype, filters=filters, or_filters=or_filters, fields=["count(name) as count"], ignore_permissions=True
    )[0]["count"]
    rows = frappe.get_all(
        doctype,
        filters=filters,
        or_filters=or_filters,
        fields=LIST_FIELDS[direction] + (["payload"] if include_payload else []),
        order_by="creation desc",
        ignore_permissions=True,
        start=(page - 1) * page_size,
        page_length=page_size,
    )
    if include_payload:
        for row in rows:
            row["payload"] = _parse_payload(row.get("payload"))
    return {
        "status": "success",
        "direction": direction,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": (total + page_size - 1) // page_size,
        "data": rows,
    }


@frappe.whitelist()
def get_kafka_message(direction, name):
    """Single log row including the payload (parsed to JSON when possible)."""
    _require_access()
    direction, doctype = _doctype(direction)

    if not frappe.db.exists(doctype, name):
        frappe.throw(f"{doctype} {name} not found.", frappe.DoesNotExistError)

    row = frappe.get_doc(doctype, name).as_dict()  # permission already checked above
    row["payload"] = _parse_payload(row.get("payload"))
    return {"status": "success", "direction": direction, "data": row}


@frappe.whitelist()
def get_kafka_data_summary(from_date=None):
    """Counts per direction, status and topic for dashboard cards/charts."""
    _require_access()

    out = {"status": "success"}
    for direction, doctype in DOCTYPES.items():
        filters = [[doctype, "creation", ">=", from_date]] if from_date else []
        by_status = frappe.get_all(
            doctype, filters=filters, fields=["status", "count(name) as count"],
            group_by="status", order_by="count desc", ignore_permissions=True,
        )
        by_topic = frappe.get_all(
            doctype, filters=filters, fields=["topic", "count(name) as count"],
            group_by="topic", order_by="count desc", ignore_permissions=True,
        )
        latest = frappe.get_all(
            doctype, filters=filters, fields=["creation"], order_by="creation desc", page_length=1, ignore_permissions=True,
        )
        out[direction] = {
            "total": sum(r["count"] for r in by_status),
            "by_status": by_status,
            "by_topic": by_topic,
            "last_message_at": latest[0]["creation"] if latest else None,
        }
    return out
