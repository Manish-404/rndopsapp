import frappe
import requests
import json
import re
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from frappe.utils import today, flt, getdate, get_first_day, get_last_day, add_months, cint
from datetime import datetime, timedelta
from rndopsapp.rndopsapp.transaction_dto import AccountHeadCommitDTO, AccountHeadPaymentDTO
from rndopsapp.rndopsapp.kafka_sync import publish_message, KAFKA_AVAILABLE
from rndopsapp.static_config import (
	MATTERMOST_POSTS_URL,
	ACCOUNT_PORTAL_COMMIT_PAYMENT,
	ACCOUNT_PORTAL_ACCOUNT_HEAD_PAYMENTS,
	ACCOUNT_PORTAL_ACCOUNT_HEAD_COMMIT,
)

# New Kafka producer imports - sumit
from rndopsapp.rndopsapp.kafka.producer.reimbursement import (
    publish_commit as kafka_publish_commit,
    publish_payment as kafka_publish_payment
)

_MM_URL = MATTERMOST_POSTS_URL
from rndopsapp.secrets_store import bearer, secret_matches
_MM_KAFKA_CHANNEL = "yh7piky97iycjrdytia1hqy99a"  # "kafka logs" channel
_MM_SALARY_CHANNEL = "knetjx859tfu8g3tecr1tu8mne"  # "Salary Module" channel


def _mm_notify(message: str, channel_id: str = _MM_KAFKA_CHANNEL):
    """Fire-and-forget Mattermost notification. Never blocks or raises."""
    def _post():
        try:
            requests.post(
                _MM_URL,
                json={"channel_id": channel_id, "message": message},
                headers={"Authorization": bearer("mattermost_token") or "", "Content-Type": "application/json"},
                timeout=(2, 3),
            )
        except Exception:
            pass
    threading.Thread(target=_post, daemon=True).start()


def _mm_notify_salary_json(title: str, data: dict):
    """Post the full salary payload/result as a JSON code block to the Salary Module channel."""
    body = json.dumps(data, default=str, indent=2)
    _mm_notify(f"**{title}**\n```json\n{body}\n```", channel_id=_MM_SALARY_CHANNEL)

# External API endpoints (imported from centralized config)
LEDGER_API_BASE_URL = ACCOUNT_PORTAL_COMMIT_PAYMENT
ACCOUNT_HEAD_PAYMENTS_API_URL = ACCOUNT_PORTAL_ACCOUNT_HEAD_PAYMENTS
ACCOUNT_HEAD_COMMIT_API_URL = ACCOUNT_PORTAL_ACCOUNT_HEAD_COMMIT

# Valid commit statuses
VALID_COMMIT_STATUSES = ["SETTLED", "PARTIALLY_PAID", "OVERPAYMENT", "PENDING"]
SALARY_COMMIT_STATUSES = ["COMMITTED", "PARTIALLY_PAID", "OVERPAYMENT"]
# Other ledger statuses an employee's commit can be in (e.g. an earlier tenure's commit
# that is already settled). Their amount is returned for information only — never payable.
NON_PAYABLE_COMMIT_STATUSES = ["SETTLED", "RE_COMMITTED", "PENDING"]


def _get_project_title_by_number(project_number):
    if not project_number:
        return None

    project_meta = frappe.get_meta("Project Registration")
    project_number_field = "project_number" if project_meta.has_field("project_number") else "project_no"

    return frappe.db.get_value(
        "Project Registration",
        {project_number_field: project_number},
        "project_title"
    )


def _fetch_account_head_commits_by_status(status):
    response = requests.get(
        f"{ACCOUNT_HEAD_COMMIT_API_URL}/by-status/{status}",
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    if isinstance(data, list):
        return data

    if isinstance(data, dict):
        for key in ("data", "message", "results"):
            value = data.get(key)
            if isinstance(value, list):
                return value

    return []


def _positive_transaction_commit_number(value):
    """Normalize an Accounts TID such as 1554 or 'TID 1554' to a positive int."""
    if value in (None, "", 0, "0", "None", "null", "undefined"):
        return None
    match = re.fullmatch(r"(?:TID\s*)?(\d+)", str(value).strip(), re.IGNORECASE)
    if not match:
        return None
    number = int(match.group(1))
    return number if number > 0 else None


def _resolve_project_transaction_commit_number(project_number, account_head_id, frap_app_id):
    """Resolve the ledger-assigned parent TID for this exact project/head/app.

    AccountHeadPayment's Accounts consumer requires transactionCommitNumber. The
    selected commit row normally supplies it from the frontend; when it is omitted,
    look up the exact ledger commit instead of publishing a payment with a null TID.
    Ambiguous matches fail closed so a payment cannot be attached to the wrong commit.
    """
    if not project_number or account_head_id is None or not frap_app_id:
        return None

    try:
        account_head_id = int(account_head_id)
    except (TypeError, ValueError):
        return None

    matches = {}
    with ThreadPoolExecutor(max_workers=len(SALARY_COMMIT_STATUSES)) as executor:
        future_to_status = {
            executor.submit(_fetch_account_head_commits_by_status, status): status
            for status in SALARY_COMMIT_STATUSES
        }
        for future in as_completed(future_to_status):
            status = future_to_status[future]
            try:
                records = future.result()
            except Exception:
                frappe.log_error(
                    frappe.get_traceback(),
                    f"Resolve Payment Commit TID Failed: {status}",
                )
                continue

            for row in records:
                if not isinstance(row, dict):
                    continue
                if str(row.get("frapAppId") or "").strip() != str(frap_app_id).strip():
                    continue
                if str(row.get("projectNumber") or "").strip() != str(project_number).strip():
                    continue
                try:
                    row_head_id = int(row.get("accountHeadId"))
                except (TypeError, ValueError):
                    continue
                if row_head_id != account_head_id:
                    continue

                tid = _positive_transaction_commit_number(
                    row.get("transactionCommitNumber") or row.get("transactionId")
                )
                if tid:
                    matches[tid] = row

    if len(matches) == 1:
        return next(iter(matches))
    if len(matches) > 1:
        frappe.log_error(
            f"Found multiple ledger commit TIDs {sorted(matches)} for "
            f"frapAppId={frap_app_id}, projectNumber={project_number}, accountHeadId={account_head_id}; "
            "payment was not published because the parent commit is ambiguous.",
            "Ambiguous Payment Commit TID",
        )
    return None


def _miscellaneous_commit_tid_from_payment_reference(reference_value, frap_app_id, project_number, account_head_id):
    """Honor legacy payment forms that send the selected commit TID as refDetails.

    The check is deliberately limited to an approved Miscellaneous Commit whose
    project and budget head match the payment, so an arbitrary numeric invoice
    reference cannot become a parent commit number.
    """
    tid = _positive_transaction_commit_number(reference_value)
    if not tid or not frap_app_id or not frappe.db.exists("Miscellaneous Commit", frap_app_id):
        return None

    source = frappe.db.get_value(
        "Miscellaneous Commit",
        frap_app_id,
        ["project_number", "budget_head", "workflow_state", "commit_decommit"],
        as_dict=True,
    )
    if not source or source.workflow_state != "Approved" or source.commit_decommit != "Commit":
        return None

    from rndopsapp.rndopsapp.kafka.producer.reimbursement.mapper import (
        get_project_number, resolve_budget_head_id,
    )

    source_project = get_project_number(source.project_number)
    source_head_id = resolve_budget_head_id(source.budget_head)
    try:
        account_head_id = int(account_head_id)
    except (TypeError, ValueError):
        return None

    if source_project != str(project_number).strip() or source_head_id != account_head_id:
        return None
    return tid


def _fetch_non_payable_commit_records(log_label):
    """
    Ledger commits in the non-payable statuses (SETTLED, RE_COMMITTED, ...) as a flat
    list of dicts. A status that fails to load is logged and skipped — these records
    are informational, so they must never break the salary response.
    """
    records = []
    with ThreadPoolExecutor(max_workers=len(NON_PAYABLE_COMMIT_STATUSES)) as executor:
        future_to_status = {
            executor.submit(_fetch_account_head_commits_by_status, status): status
            for status in NON_PAYABLE_COMMIT_STATUSES
        }
        for future in as_completed(future_to_status):
            status = future_to_status[future]
            try:
                records.extend(r for r in future.result() if isinstance(r, dict))
            except Exception:
                frappe.log_error(frappe.get_traceback(), f"{log_label}: non-payable commit fetch failed ({status})")
    return records


def _annotate_commit_record(record, payable):
    """
    Add the new keys only (existing keys untouched):
      commit_status          the ledger status of this commit (e.g. COMMITTED, SETTLED)
      commit_payable         True only for a commit a salary payment can still be raised against
      commit_amount_source   "ledger" for a ledger row
    A non-payable (e.g. SETTLED) commit is informational — the UI must not offer a payment on it.
    """
    record["commit_status"] = record.get("status")
    record["commit_payable"] = bool(payable)
    record["commit_amount_source"] = "ledger"
    return record


def _get_stored_application_commit(reference_doctype, reference_name, misc_commit=None):
    """
    The committed amount the application itself holds, for when the ledger returns no
    commit row for the employee. Returns (amount, status) or (None, None).

    - Miscellaneous Commit: its own commit_amount (status = workflow_state).
    - Anything else (Recruitment Adhoc Contractual): the latest positive commit staged
      in Kafka Commit Staging for that document (status = staging status).
    """
    if misc_commit is not None:
        amount = flt(misc_commit.get("commit_amount"))
        return (amount, misc_commit.get("workflow_state") or "Approved") if amount else (None, None)

    rows = frappe.get_all(
        "Kafka Commit Staging",
        filters={"reference_doctype": reference_doctype, "reference_name": reference_name},
        fields=["status", "payload"],
        order_by="creation desc",
        limit_page_length=0,
        ignore_permissions=True,
    )
    # Prefer a commit that was actually published, newest first; else any staged one.
    rows.sort(key=lambda r: 0 if r.get("status") == "PUBLISHED" else 1)
    for row in rows:
        try:
            payload = json.loads(row.get("payload") or "{}")
        except Exception:
            continue
        amount = flt(payload.get("commit_amount"))
        module_id = payload.get("moduleId")
        if amount > 0 and (module_id is None or str(module_id) == "11"):
            return amount, row.get("status")
    return None, None


def _stored_commit_record(project_no, frap_app_id, amount, status, module_id="11"):
    """Synthetic record shaped like a ledger row, flagged as not coming from the ledger."""
    return {
        "projectNumber": project_no,
        "projectTitle": _get_project_title_by_number(project_no),
        "moduleId": module_id,
        "frapAppId": frap_app_id,
        "commitAmount": amount,
        "commit_status": status,
        "commit_payable": False,
        "commit_amount_source": "application_stored",
    }


def _find_migrated_employee_commit(project_no, ps_emp_id, scr_id=None):
    """
    Fallback funding-source lookup for employees migrated from the legacy system,
    who have no Recruitment Adhoc Contractual / Selection Committee Report chain.

    Migrated employees have their Miscellaneous Commit name stored directly in
    Project Staff Details.scr_id (it isn't a real Selection Committee Report),
    so that's checked first. Failing that, looks for an Approved, project-level
    "Miscellaneous Commit" (module == "Recruitment Adhoc Contractual",
    commit_decommit == "Commit") for the same project, then re-fetches the
    corresponding ledger row by (frapAppId=<Miscellaneous Commit name>,
    projectNumber=project_no) so the caller gets back a row shaped identically
    to a normal Recruitment-sourced commit — including the ledger-assigned
    transactionCommitNumber the frontend needs to build a payment.

    Returns a single-element list (same shape salary_payment_data normally
    returns for a match) or None if nothing usable was found.
    """
    project_ref = frappe.db.get_value("Project Registration", {"project_no": project_no}, "name") or project_no

    candidates = frappe.get_all(
        "Miscellaneous Commit",
        filters={
            "project_number": project_ref,
            "module": "Recruitment Adhoc Contractual",
            "commit_decommit": "Commit",
            "workflow_state": "Approved",
        },
        fields=["name", "budget_head", "project_number", "commit_amount", "linked_application", "modified"],
        order_by="modified desc",
        ignore_permissions=True,
        limit_page_length=0,
    )
    print(f"[MIGRATED_EMPLOYEE_FALLBACK] [{ps_emp_id}] project_no={project_no} project_ref={project_ref} scr_id={scr_id} candidates={[c.name for c in candidates]}")

    if not candidates:
        _mm_notify_salary_json(
            f":x: Migrated-Employee Fallback — No Miscellaneous Commit Candidates ({ps_emp_id})",
            {
                "ps_emp_id": ps_emp_id,
                "project_no": project_no,
                "project_ref": project_ref,
                "scr_id": scr_id,
                "reason": (
                    "No Approved Miscellaneous Commit with module='Recruitment Adhoc Contractual' "
                    "and commit_decommit='Commit' exists for this project."
                ),
            },
        )
        return None

    # Prefer the Miscellaneous Commit named directly in scr_id (this is how migrated
    # employees' funding source is actually recorded); then one explicitly tagged to
    # this employee via linked_application; otherwise the most recently approved
    # project-level entry as a last resort.
    chosen = None
    pick_reason = None
    if scr_id:
        for c in candidates:
            if c.name == scr_id:
                chosen = c
                pick_reason = "scr_id direct match"
                break
    if not chosen and ps_emp_id:
        for c in candidates:
            if str(c.get("linked_application") or "").strip() == str(ps_emp_id).strip():
                chosen = c
                pick_reason = "linked_application match"
                break
    if not chosen:
        chosen = candidates[0]
        pick_reason = "most-recently-modified guess (no scr_id/linked_application match)"

    print(f"[MIGRATED_EMPLOYEE_FALLBACK] [{ps_emp_id}] chosen Miscellaneous Commit={chosen.name} ({pick_reason})")

    merged_commit_records = []
    with ThreadPoolExecutor(max_workers=len(SALARY_COMMIT_STATUSES)) as executor:
        future_to_status = {
            executor.submit(_fetch_account_head_commits_by_status, status): status
            for status in SALARY_COMMIT_STATUSES
        }
        for future in as_completed(future_to_status):
            status = future_to_status[future]
            try:
                merged_commit_records.extend(future.result())
            except Exception:
                print(f"[MIGRATED_EMPLOYEE_FALLBACK] [{ps_emp_id}] ERROR fetching Account Head Commits for status={status}")
                frappe.log_error(
                    frappe.get_traceback(),
                    f"Migrated Employee Fallback Commit API Error: {status}"
                )

    for record in merged_commit_records:
        if not isinstance(record, dict):
            continue
        if str(record.get("frapAppId")) != chosen.name or str(record.get("projectNumber") or "").strip() != str(project_no or "").strip():
            continue

        matched = dict(record)
        matched["projectTitle"] = _get_project_title_by_number(matched.get("projectNumber"))
        matched["source"] = "miscellaneous_commit"
        matched["linked_miscellaneous_commit"] = chosen.name
        _annotate_commit_record(matched, payable=True)
        print(
            f"[MIGRATED_EMPLOYEE_FALLBACK] [{ps_emp_id}] Matched ledger commit for Miscellaneous Commit "
            f"{chosen.name}: transactionCommitNumber={matched.get('transactionCommitNumber')}"
        )
        return [matched]

    # No payable ledger row. Its commit may already be SETTLED / RE_COMMITTED (e.g. an earlier
    # tenure) — return that amount for information, flagged non-payable.
    for record in _fetch_non_payable_commit_records("Migrated Employee Fallback"):
        if str(record.get("frapAppId")) != chosen.name or str(record.get("projectNumber") or "").strip() != str(project_no or "").strip():
            continue
        matched = dict(record)
        matched["projectTitle"] = _get_project_title_by_number(matched.get("projectNumber"))
        matched["source"] = "miscellaneous_commit"
        matched["linked_miscellaneous_commit"] = chosen.name
        _annotate_commit_record(matched, payable=False)
        print(
            f"[MIGRATED_EMPLOYEE_FALLBACK] [{ps_emp_id}] Matched NON-PAYABLE ledger commit for "
            f"{chosen.name}: status={matched.get('commit_status')} (informational only)"
        )
        return [matched]

    print(f"[MIGRATED_EMPLOYEE_FALLBACK] [{ps_emp_id}] Miscellaneous Commit {chosen.name} is Approved locally but not yet visible on ledger")
    _mm_notify_salary_json(
        f":x: Migrated-Employee Fallback — Chosen Commit Not On Ledger ({ps_emp_id})",
        {
            "ps_emp_id": ps_emp_id,
            "project_no": project_no,
            "project_ref": project_ref,
            "scr_id": scr_id,
            "all_candidates": [c.name for c in candidates],
            "chosen_miscellaneous_commit": chosen.name,
            "chosen_pick_reason": pick_reason,
            "chosen_commit_details": {k: chosen.get(k) for k in ("budget_head", "project_number", "commit_amount", "linked_application", "modified")},
            "ledger_records_fetched": len(merged_commit_records),
            "reason": (
                f"Chosen Miscellaneous Commit '{chosen.name}' (picked via: {pick_reason}) is Approved "
                f"locally but no matching ledger row (frapAppId + projectNumber) was found among "
                f"{len(merged_commit_records)} fetched Account Head Commit records with status in "
                f"{SALARY_COMMIT_STATUSES}."
            ),
        },
    )
    # Still return the commit amount the Miscellaneous Commit itself holds, so the field is
    # always present (flagged as not from the ledger and not payable).
    stored_amount, stored_status = _get_stored_application_commit(
        "Miscellaneous Commit", chosen.name, misc_commit=chosen
    )
    if stored_amount:
        stored = _stored_commit_record(project_no, chosen.name, stored_amount, stored_status, module_id=None)
        stored["source"] = "miscellaneous_commit"
        stored["linked_miscellaneous_commit"] = chosen.name
        return [stored]
    return None


def _json_contains_ps_emp_id(value, ps_emp_id):
    if isinstance(value, dict):
        if str(value.get("ps_emp_id")) == str(ps_emp_id):
            return True
        return any(_json_contains_ps_emp_id(item, ps_emp_id) for item in value.values())

    if isinstance(value, list):
        return any(_json_contains_ps_emp_id(item, ps_emp_id) for item in value)

    return False


def _salary_staging_has_ps_emp_id(ps_emp_id, yyyy_month=None):
    filters = {}
    if yyyy_month:
        filters["name"] = yyyy_month

    staged_records = frappe.get_all(
        "Salary Staging",
        filters=filters,
        fields=["name", "salary_record"],
        limit_page_length=0,
    )

    for staged_record in staged_records:
        salary_record = staged_record.get("salary_record")
        if not salary_record:
            continue

        for line in str(salary_record).splitlines():
            line = line.strip()
            if not line:
                continue

            try:
                payload = json.loads(line)
            except Exception:
                continue

            if _json_contains_ps_emp_id(payload, ps_emp_id):
                return True

    return False


def _get_month_range(yyyy_month):
    """
    (month_start, month_end) as date objects.

    Accepts 'YYYY-MM' (e.g. '2026-08') as well as 'YYYY_monthname'
    (e.g. '2026_august'), since callers have been observed sending
    either form.
    """
    raw = str(yyyy_month).strip()
    parts = raw.split("-") if "-" in raw else raw.split("_")
    year = int(parts[0])
    month_part = parts[1] if len(parts) > 1 else ""
    if month_part.isdigit():
        month = int(month_part)
    else:
        month = datetime.strptime(month_part.strip()[:20], "%B").month
    ref_date = f"{year:04d}-{month:02d}-01"
    return getdate(get_first_day(ref_date)), getdate(get_last_day(ref_date))


def _get_salary_gap_for_month(staff_doc, yyyy_month):
    """
    Days of `yyyy_month` that fall in the gap between one tenure's
    pstd_term_completion_date and the next tenure's pstd_joining_date
    (table_ymed), e.g. term ends 14-08-2026, next term joins 19-08-2026
    -> 15..18 Aug are an unpaid gap.

    Returns None when yyyy_month isn't given, there's fewer than two
    tenure rows, or no gap falls inside the requested month (the normal
    case for any month that sits entirely inside one continuous tenure).
    """
    if not yyyy_month:
        return None

    tenures = [
        t for t in (staff_doc.get("table_ymed") or [])
        if t.get("pstd_joining_date") and t.get("pstd_term_completion_date")
    ]
    if len(tenures) < 2:
        return None

    tenures = sorted(tenures, key=lambda t: getdate(t.get("pstd_joining_date")))
    month_start, month_end = _get_month_range(yyyy_month)
    total_days = (month_end - month_start).days + 1

    gap_days = 0
    gap_ranges = []
    for prev, nxt in zip(tenures, tenures[1:]):
        gap_start = getdate(prev.get("pstd_term_completion_date")) + timedelta(days=1)
        gap_end = getdate(nxt.get("pstd_joining_date")) - timedelta(days=1)
        if gap_end < gap_start:
            continue  # no gap between this pair of tenures

        overlap_start = max(gap_start, month_start)
        overlap_end = min(gap_end, month_end)
        if overlap_end < overlap_start:
            continue  # this gap doesn't fall inside the requested month

        days = (overlap_end - overlap_start).days + 1
        gap_days += days
        gap_ranges.append({"from": str(overlap_start), "to": str(overlap_end), "days": days})

    if gap_days == 0:
        return None

    # Every day of the month covered by any tenure is payable, both before and after
    # the gap, each at that tenure's own basic salary (latest joining wins on overlap).
    payable_ranges = []
    payable_days = 0
    prorated_salary = 0.0
    for offset in range(total_days):
        day = month_start + timedelta(days=offset)
        covering = [
            t for t in tenures
            if getdate(t.get("pstd_joining_date")) <= day <= getdate(t.get("pstd_term_completion_date"))
        ]
        if not covering:
            continue

        basic_salary = flt(covering[-1].get("pstd_basic_salary"))
        payable_days += 1
        prorated_salary += basic_salary / total_days

        last = payable_ranges[-1] if payable_ranges else None
        if last and last["basic_salary"] == basic_salary and getdate(last["to"]) == day - timedelta(days=1):
            last["to"] = str(day)
            last["days"] += 1
        else:
            payable_ranges.append({"from": str(day), "to": str(day), "days": 1, "basic_salary": basic_salary})

    return {
        "has_gap": True,
        "gap_days": gap_days,
        "gap_ranges": gap_ranges,
        "total_days_in_month": total_days,
        "payable_days": payable_days,
        "payable_ranges": payable_ranges,
        "prorated_basic_salary": round(prorated_salary, 2),
    }


def _elapsed_months_and_days(start, end):
    """Whole calendar months between start and end (both inclusive, rounded down) and
    the leftover days: 24 Jul -> 28 Oct is 3 months and 5 days."""
    limit = end + timedelta(days=1)
    months = max((end.year - start.year) * 12 + (end.month - start.month) + 1, 0)
    while months > 0 and getdate(add_months(start, months)) > limit:
        months -= 1
    return months, (limit - getdate(add_months(start, months))).days


def _compute_total_months_and_gaps(staff_doc, as_of=None):
    """
    Career totals (not scoped to any one payroll month): months actually worked
    across every Project Staff Tenure Details row, and the calendar-day gap(s)
    between consecutive tenures.

    Only elapsed time counts: each tenure runs from its joining date to
    min(term completion date, as_of); a tenure that has not started yet is
    ignored. Months are whole calendar months rounded down; the leftover days of
    every tenure are added together and converted at 30.437 days a month so that
    many short extension rows do not each lose a part month.

    Unlike project_staff_extension.compute_new_tenure (which deliberately counts
    the full planned term, for the extension caps), this is "months worked so
    far" for the Salary Module's reappointment check.
    """
    as_of = getdate(as_of or today())
    tenures = [
        t for t in (staff_doc.get("table_ymed") or [])
        if t.get("pstd_joining_date") and t.get("pstd_term_completion_date")
    ]
    if not tenures:
        return {"total_months_worked": 0, "total_gap_days": 0, "gap_ranges": []}

    tenures = sorted(tenures, key=lambda t: getdate(t.get("pstd_joining_date")))

    total_months = 0
    leftover_days = 0
    for t in tenures:
        start = getdate(t.get("pstd_joining_date"))
        if start > as_of:
            continue  # term has not begun yet
        end = min(getdate(t.get("pstd_term_completion_date")), as_of)
        if end < start:
            continue
        months, days = _elapsed_months_and_days(start, end)
        total_months += months
        leftover_days += days
    total_months += int(leftover_days / 30.437)

    gap_days = 0
    gap_ranges = []
    for prev, nxt in zip(tenures, tenures[1:]):
        if getdate(nxt.get("pstd_joining_date")) > as_of:
            continue  # the next term has not started, so there is no elapsed gap yet
        gap_start = getdate(prev.get("pstd_term_completion_date")) + timedelta(days=1)
        gap_end = getdate(nxt.get("pstd_joining_date")) - timedelta(days=1)
        if gap_end < gap_start:
            continue  # no gap between this pair of tenures
        days = (gap_end - gap_start).days + 1
        gap_days += days
        gap_ranges.append({"from": str(gap_start), "to": str(gap_end), "days": days})

    return {
        "total_months_worked": total_months,
        "total_gap_days": gap_days,
        "gap_ranges": gap_ranges,
    }


@frappe.whitelist(allow_guest=True)
def get_staff_tenure_summary(ps_emp_ids):
    """
    Bulk lookup: given a JSON list (or single string) of ps_emp_id, returns
    {ps_emp_id: {total_months_worked, total_gap_days, gap_ranges}} for each,
    computed from Project Staff Tenure Details. Used by the Salary Module to
    show cumulative months worked / gap period without an N+1 query per row.
    """
    if isinstance(ps_emp_ids, str):
        try:
            ps_emp_ids = json.loads(ps_emp_ids)
        except (ValueError, TypeError):
            ps_emp_ids = [ps_emp_ids]
    if not ps_emp_ids:
        return {}

    result = {}
    staff_records = frappe.get_all(
        "Project Staff Details",
        filters={"ps_emp_id": ["in", ps_emp_ids]},
        fields=["name", "ps_emp_id"],
    )
    for rec in staff_records:
        staff_doc = frappe.get_doc("Project Staff Details", rec.name)
        result[rec.ps_emp_id] = _compute_total_months_and_gaps(staff_doc)
    return result


# Resignations that are not live: never filed, rejected or cancelled.
_RESIGNATION_IGNORED_STATES = ("Draft", "Rejected", "Cancelled")


def _get_resignation_map(yyyy_month=None):
    """
    {ps_emp_id: info} for every Project Staff Resignation that is in process or
    completed. When yyyy_month is given, `excluded` is True only if the last
    working day falls before the 1st of that month — someone leaving on the
    15th is still paid for days 1-15 (the caller caps the working days using
    `last_working_date`).
    """
    rows = frappe.get_all(
        "Project Staff Resignation",
        filters={"docstatus": ["<", 2], "workflow_state": ["not in", _RESIGNATION_IGNORED_STATES]},
        fields=["name", "applicant_emp_id", "applicant_prj_num", "resignation_date", "workflow_state", "docstatus"],
        order_by="resignation_date asc",
    )
    month_start = _get_month_range(yyyy_month)[0] if yyyy_month else None
    result = {}
    for r in rows:
        emp_id = (r.applicant_emp_id or "").strip()
        if not emp_id:
            continue
        last_day = getdate(r.resignation_date) if r.resignation_date else None
        info = {
            "resignation": r.name,
            "project_no": r.applicant_prj_num,
            "state": r.workflow_state,
            # Date entered on the resignation form; returned in every live state.
            "resignation_date": str(last_day) if last_day else None,
            "last_working_date": str(last_day) if last_day else None,
            "completed": r.docstatus == 1 or r.workflow_state == "Approved",
            "excluded": bool(month_start and last_day and last_day < month_start),
        }
        # Keep the earliest dated resignation if an employee has more than one.
        # Undated rows sort first, so they must not hide a later dated one.
        kept = result.get(emp_id)
        if not kept or (not kept["resignation_date"] and info["resignation_date"]):
            result[emp_id] = info
    return result


def _resignation_block_message(ps_emp_id, yyyy_month, require_month=False):
    """
    Error text when ps_emp_id must not be paid for yyyy_month, else None.

    - months before the month of resignation_date: always payable
    - the resignation month: held until the resignation is approved, then payable
      (the caller caps the days at the last working date)
    - later months: blocked

    require_month: set on payment paths, so that an employee with a resignation
    cannot be paid when the month is missing or unreadable.
    """
    if not ps_emp_id or not (yyyy_month or require_month):
        return None
    try:
        info = _get_resignation_map().get(str(ps_emp_id).strip())
    except Exception:
        frappe.log_error(frappe.get_traceback(), "Resignation check failed")
        return None
    if not info or not info["resignation_date"]:
        return None

    detail = f"resignation date {info['resignation_date']}, {info['resignation']}, {info['state']}"
    try:
        month_start = _get_month_range(yyyy_month)[0]
    except Exception:
        return (
            f"Employee {ps_emp_id} has a resignation ({detail}) and the salary month "
            f"{yyyy_month!r} is missing or not recognised."
        )

    resignation_month_start = getdate(info["resignation_date"]).replace(day=1)
    if month_start < resignation_month_start:
        return None
    if month_start > resignation_month_start:
        return f"Employee {ps_emp_id} resigned ({detail}) and cannot be paid for {yyyy_month}."
    if not info["completed"]:
        return f"Salary of employee {ps_emp_id} for {yyyy_month} is on hold until the resignation is approved ({detail})."
    return None


def _salary_record_resignation_block(record, yyyy_month):
    """Resignation block for a salary payload or staged record, checking every employee id it carries."""
    backend = _parse_staged_blob(record.get("salary_backend_details"))
    user = _parse_staged_blob(record.get("salary_user_details"))
    for emp_id in (backend.get("ps_emp_id"), user.get("employee_id")):
        block = _resignation_block_message(emp_id, yyyy_month, require_month=True)
        if block:
            return block
    return None


@frappe.whitelist()
def get_resigned_or_resigning_staff(yyyy_month=None):
    """
    Employees with a resignation in process or completed, keyed by ps_emp_id.
    With yyyy_month, `excluded` marks those to drop from that month's salary
    list; the rest keep `last_working_date` for pro-rata day capping.
    """
    return _get_resignation_map(yyyy_month)


_SALARY_HISTORY_ROLES = {"System Manager", "staff, RnD"}
_SALARY_SELF_ROLE = "project staff"


def _parse_staged_blob(value):
    """salary_user_details / salary_backend_details are stored as JSON or as a Python-repr dict string."""
    if isinstance(value, dict):
        return value
    if not isinstance(value, str) or not value.strip():
        return {}
    try:
        parsed = json.loads(value)
    except Exception:
        try:
            import ast
            parsed = ast.literal_eval(value)
        except Exception:
            return {}
    return parsed if isinstance(parsed, dict) else {}


def _is_real_email(value):
    """Placeholders such as 'NA', '-' or blank are common in staff/salary email fields and must never act as a match key."""
    value = (value or "").strip()
    return "@" in value and "." in value.split("@")[-1]


def _resolve_salary_search(search):
    """
    Turn a username (User email), employee id, email or name into
    ({ps_emp_id...}, {email...}, [Project Staff Details names]).
    """
    search = (search or "").strip()
    emp_ids, emails, staff_names = set(), set(), set()
    if not search:
        return emp_ids, emails, staff_names

    emp_ids.add(search)
    user = frappe.db.get_value("User", search, ["name", "employee_id", "email"], as_dict=True) or \
        frappe.db.get_value("User", {"email": search}, ["name", "employee_id", "email"], as_dict=True)
    if user:
        emails.update({(user.name or "").lower(), (user.email or "").lower()})
        if user.employee_id:
            emp_ids.add(user.employee_id.strip())

    like = f"%{search}%"
    for r in frappe.db.sql(
        """select name, ps_emp_id, ps_email_id, erp_mail from `tabProject Staff Details`
           where ps_emp_id = %(s)s or ps_email_id = %(s)s or erp_mail = %(s)s
              or concat_ws(' ', ps_first_name, ps_middle_name, ps_last_name) like %(like)s
              or ps_emp_id in %(ids)s or ps_email_id in %(mails)s or erp_mail in %(mails)s""",
        {"s": search, "like": like, "ids": tuple(emp_ids) or ("",), "mails": tuple(emails) or ("",)},
        as_dict=True,
    ):
        staff_names.add(r.name)
        if r.ps_emp_id:
            emp_ids.add(r.ps_emp_id.strip())
        emails.update({e.strip().lower() for e in (r.ps_email_id, r.erp_mail) if _is_real_email(e)})
    emails = {e for e in emails if _is_real_email(e)}
    return emp_ids, emails, staff_names


@frappe.whitelist()
def get_salary_history(search=None):
    """
    Every salary record staged so far for one person.

    `search` may be a username (User email), employee id (ps_emp_id), email or
    name. Returns the person's Salary Staging records month by month plus their
    Project Staff Details (with the tenure table).
    """
    roles = set(frappe.get_roles())
    self_only = False
    if not (_SALARY_HISTORY_ROLES & roles):
        if _SALARY_SELF_ROLE not in roles:
            frappe.throw("Not permitted", frappe.PermissionError)
        # Project staff may only read their own salary history: the identity comes
        # from the logged-in user, never from `search`.
        self_only = True
        own_emp_id = (frappe.db.get_value("User", frappe.session.user, "employee_id") or "").strip()
        if not own_emp_id:
            frappe.throw("Your user has no Employee ID, so your salary history cannot be located.", frappe.PermissionError)
        allowed = {own_emp_id.lower(), frappe.session.user.lower()}
        if (search or "").strip() and search.strip().lower() not in allowed:
            frappe.throw("You can only view your own salary history.", frappe.PermissionError)
        search = own_emp_id

    if not (search or "").strip():
        return {"status": "error", "message": "search (username or employee id) is required"}

    if self_only:
        # Exact employee id only — no email/name matching that could pull in someone else's records.
        emp_ids = {search}
        emails = set()
        staff_names = set(frappe.get_all("Project Staff Details", filters={"ps_emp_id": search}, pluck="name"))
    else:
        emp_ids, emails, staff_names = _resolve_salary_search(search)
    name_needle = search.strip().lower()

    months = []
    for row in frappe.get_all("Salary Staging", fields=["name", "salary_record"], limit_page_length=0):
        try:
            records = json.loads(row.salary_record) if row.salary_record else []
        except Exception:
            continue
        if isinstance(records, dict):
            records = [records]

        matched = []
        for rec in records:
            if not isinstance(rec, dict):
                continue
            backend = _parse_staged_blob(rec.get("salary_backend_details"))
            user = _parse_staged_blob(rec.get("salary_user_details"))
            rec_emp = str(backend.get("ps_emp_id") or user.get("employee_id") or "").strip()
            rec_email = str(user.get("email_id") or "").strip().lower()
            if rec_emp in emp_ids:
                matched_by = "employee_id"
            elif not self_only and _is_real_email(rec_email) and rec_email in emails:
                matched_by = "email"
            elif not self_only and not emp_ids - {search.strip()} and name_needle in str(user.get("first_name") or "").lower():
                matched_by = "name"
            else:
                continue
            matched.append({
                **rec,
                "salary_backend_details": backend,
                "salary_user_details": user,
                "matched_by": matched_by,
                "staged_employee_id": rec_emp,
                # True when the record was staged under an employee id other than the ones searched.
                "staged_under_different_employee": rec_emp not in emp_ids,
            })
        if matched:
            months.append({
                "salary_year_month": row.name,
                "records": matched,
                "month_total": sum(flt(r.get("payment_amount") or r.get("commitAmount")) for r in matched),
            })

    def _month_key(m):
        try:
            return _get_month_range(m["salary_year_month"])[0]
        except Exception:
            return getdate("1900-01-01")

    months.sort(key=_month_key)

    staff = []
    for name in sorted(staff_names):
        staff.append(frappe.get_doc("Project Staff Details", name).as_dict())

    # Extension requests, matched on the employee ids of the staff records found
    # (plus whatever was searched), oldest first.
    ext_ids = {e for e in emp_ids} | {d.get("ps_emp_id") for d in staff if d.get("ps_emp_id")}
    extension_history = [
        frappe.get_doc("Project Staff Extension", n).as_dict()
        for n in frappe.get_all(
            "Project Staff Extension",
            filters={"ex_emp_id": ["in", list(ext_ids) or [""]]},
            order_by="creation asc",
            pluck="name",
        )
    ]

    return {
        "status": "success",
        "search": search,
        "matched_employee_ids": sorted(emp_ids),
        "project_staff_details": staff,
        "extension_history": extension_history,
        "salary_history": months,
        "total_months": len(months),
        "total_records": sum(len(m["records"]) for m in months),
        "total_amount": sum(m["month_total"] for m in months),
    }


def _tenure_overlap_days(joining_date, term_completion_date, current_date, month_range):
    """
    Days of overlap between a tenure and the requested month, or None if it should be skipped.

    With a month (month_range = (start, end)): the tenure is kept only if its joining and
    completion dates overlap that month; the returned value is the number of overlapping days
    (used to prefer the best-fitting tenure). A missing joining date is treated as open-ended.
    Without a month: today's behaviour — keep a tenure that has not ended yet (returns 0).
    """
    if not month_range:
        return 0 if current_date <= term_completion_date else None

    month_start, month_end = month_range
    joining = getdate(joining_date) if joining_date else month_start
    overlap = (min(term_completion_date, month_end) - max(joining, month_start)).days + 1
    return overlap if overlap >= 1 else None


@frappe.whitelist(allow_guest=True)
def salary_payment_data(ps_emp_id, yyyy_month=None):
    """
    Return active salary tenure data for a Project Staff employee.
    """
    raw_form_dict = dict(frappe.form_dict)
    print(f"[SALARY_PAYMENT_DATA] Raw data received: {raw_form_dict}")
    _mm_notify_salary_json("Salary Payment Data - Raw Request Received", raw_form_dict)

    if not ps_emp_id:
        print("[SALARY_PAYMENT_DATA] ERROR: Employee ID is required")
        _mm_notify(":x: **Salary Payment Data Error**\n**Error:** Employee ID is required", channel_id=_MM_SALARY_CHANNEL)
        return [{"status": "error", "message": "Employee ID is required"}]

    block = _resignation_block_message(ps_emp_id, yyyy_month)
    if block:
        print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] BLOCKED: {block}")
        return [{"status": "error", "message": block}]

    try:
        if yyyy_month and _salary_staging_has_ps_emp_id(ps_emp_id, yyyy_month):
            print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] Already staged for {yyyy_month} — Pending Approval in Account Portal")
            _mm_notify(
                f":information_source: **Salary Already Initiated**\n"
                f"**Employee:** {ps_emp_id}\n"
                f"**Month:** {yyyy_month}",
                channel_id=_MM_SALARY_CHANNEL,
            )
            return [{"status": "Pending Approval in Account Portal", "message": "Salary already initiated"}]

        staff_records = frappe.get_all(
            "Project Staff Details",
            filters={"ps_emp_id": ps_emp_id},
            fields=["name", "scr_id", "project_no"],
        )
        print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] Project Staff Details found: {staff_records}")

        if not staff_records:
            print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] ERROR: No Project Staff Details found")
            _mm_notify(
                f":x: **Salary Payment Data Error**\n"
                f"**Employee:** {ps_emp_id}\n"
                f"**Error:** No Project Staff Details found for the given Employee ID",
                channel_id=_MM_SALARY_CHANNEL,
            )
            return [{
                "status": "error",
                "message": "No Project Staff Details found for the given Employee ID",
            }]

        current_date = getdate(today())
        # Select the tenure by the requested month when given (an earlier tenure may already be
        # over today); without yyyy_month keep selecting by today's date.
        month_range = _get_month_range(yyyy_month) if yyyy_month else None
        valid_records = []

        for staff_record in staff_records:
            staff_doc = frappe.get_doc("Project Staff Details", staff_record.name)
            valid_tenures = []

            for tenure in staff_doc.get("table_ymed") or []:
                term_completion_date = tenure.get("pstd_term_completion_date")
                if not term_completion_date:
                    continue

                term_completion_date = getdate(term_completion_date)
                joining_date = tenure.get("pstd_joining_date")
                overlap_days = _tenure_overlap_days(joining_date, term_completion_date, current_date, month_range)
                if overlap_days is None:
                    continue

                basic_salary = flt(tenure.get("pstd_basic_salary"))
                valid_tenures.append({
                    "joining_date": joining_date,
                    "term_completion_date": term_completion_date,
                    "basic_salary": basic_salary,
                    "overlap_days": overlap_days,
                })

            # Fallback: some Project Staff Details records keep the current tenure on the
            # parent doc itself (ps_joining_date / ps_term_completion_date / ps_basic_salary)
            # instead of a table_ymed row — treat that as the tenure when table_ymed is empty.
            if not valid_tenures:
                top_level_completion = staff_doc.get("ps_term_completion_date")
                if top_level_completion:
                    top_level_completion = getdate(top_level_completion)
                    overlap_days = _tenure_overlap_days(
                        staff_doc.get("ps_joining_date"), top_level_completion, current_date, month_range
                    )
                    if overlap_days is not None:
                        valid_tenures.append({
                            "joining_date": staff_doc.get("ps_joining_date"),
                            "term_completion_date": top_level_completion,
                            "basic_salary": flt(staff_doc.get("ps_basic_salary")),
                            "overlap_days": overlap_days,
                        })

            if not valid_tenures:
                continue

            # Largest overlap with the requested month wins (all 0 without a month, so this
            # reduces to the original latest-joining-date choice); latest joining date breaks ties.
            latest_tenure = max(
                valid_tenures,
                key=lambda row: (
                    row.get("overlap_days", 0),
                    getdate(row.get("joining_date")) if row.get("joining_date") else getdate("1900-01-01"),
                    getdate(row.get("term_completion_date")),
                ),
            )

            valid_records.append({
                "staff_doc": staff_doc,
                "valid_tenures": valid_tenures,
                "latest_tenure": latest_tenure,
            })

        if not valid_records:
            print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] ERROR: No active tenure found")
            _mm_notify(
                f":x: **Salary Payment Data Error**\n"
                f"**Employee:** {ps_emp_id}\n"
                f"**Error:** No active tenure found for the given Employee ID",
                channel_id=_MM_SALARY_CHANNEL,
            )
            return [{
                "status": "error",
                "message": "No active tenure found for the given Employee ID",
            }]

        latest_record = max(
            valid_records,
            key=lambda row: (
                row["latest_tenure"].get("overlap_days", 0),
                getdate(row["latest_tenure"].get("joining_date"))
                if row["latest_tenure"].get("joining_date")
                else getdate("1900-01-01"),
                getdate(row["latest_tenure"].get("term_completion_date")),
            ),
        )

        staff_doc = latest_record["staff_doc"]
        # Staff-level values added to every record returned below.
        ta = (staff_doc.get("ps_ta") or "").strip()
        staff_salary_fields = {
            "salary_gap": _get_salary_gap_for_month(staff_doc, yyyy_month),
            "ps_ta": ta,
            "ps_ta_amount": flt(staff_doc.get("ps_ta_amount")) if ta == "Yes" else 0,
        }
        scr_id = staff_doc.get("scr_id")
        project_no = staff_doc.get("project_no")
        interview_id = None

        if scr_id and frappe.db.exists("Selection Committee Report", scr_id):
            interview_id = frappe.db.get_value("Selection Committee Report", scr_id, "interview_id")

        recruitment_doc_name = interview_id
        print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] scr_id={scr_id} project_no={project_no} recruitment_doc_name={recruitment_doc_name}")

        if not recruitment_doc_name or not frappe.db.exists("Recruitment Adhoc Contractual", recruitment_doc_name):
            print(
                f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] No matching Recruitment Adhoc Contractual "
                f"(interview_id={interview_id}) — checking Miscellaneous Commit fallback (migrated employee)"
            )

            fallback_result = _find_migrated_employee_commit(project_no, ps_emp_id, scr_id)
            if fallback_result:
                print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] Migrated-employee fallback matched — using Miscellaneous Commit funding source")
                _mm_notify(
                    f":information_source: **Salary Payment Data — Migrated Employee Fallback**\n"
                    f"**Employee:** {ps_emp_id}\n"
                    f"**Project:** {project_no}\n"
                    f"**Miscellaneous Commit:** {fallback_result[0].get('linked_miscellaneous_commit')}",
                    channel_id=_MM_SALARY_CHANNEL,
                )
                for record in fallback_result:
                    record.update(staff_salary_fields)
                return fallback_result

            print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] No matching Recruitment Adhoc Contractual and no approved Miscellaneous Commit — returning error")
            _mm_notify_salary_json(
                f":x: Salary Payment Data — No Funding Source ({ps_emp_id})",
                {
                    "ps_emp_id": ps_emp_id,
                    "project_no": project_no,
                    "scr_id": scr_id,
                    "interview_id": interview_id,
                    "recruitment_adhoc_contractual_checked": interview_id,
                    "recruitment_adhoc_contractual_exists": bool(interview_id and frappe.db.exists("Recruitment Adhoc Contractual", interview_id)),
                    "reason": (
                        f"scr_id '{scr_id}' did not resolve to a Selection Committee Report "
                        f"(or its interview_id had no Recruitment Adhoc Contractual), and the "
                        f"migrated-employee Miscellaneous Commit fallback also found nothing usable "
                        f"— see the fallback diagnostics message above/below for the specific reason."
                    ),
                },
            )
            return []

        merged_commit_records = []
        with ThreadPoolExecutor(max_workers=len(SALARY_COMMIT_STATUSES)) as executor:
            future_to_status = {
                executor.submit(_fetch_account_head_commits_by_status, status): status
                for status in SALARY_COMMIT_STATUSES
            }

            for future in as_completed(future_to_status):
                status = future_to_status[future]
                try:
                    merged_commit_records.extend(future.result())
                except Exception:
                    print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] ERROR fetching Account Head Commits for status={status}")
                    frappe.log_error(
                        frappe.get_traceback(),
                        f"Salary Account Head Commit API Error: {status}"
                    )
                    _mm_notify(
                        f":x: **Salary Payment Data - API Error**\n"
                        f"**Employee:** {ps_emp_id}\n"
                        f"**Status:** {status}\n"
                        f"**Error:** Failed to fetch Account Head Commits",
                        channel_id=_MM_SALARY_CHANNEL,
                    )

        filtered_records = []
        project_title_by_number = {}

        def _collect_matching(records, payable):
            collected = []
            for record in records:
                if not isinstance(record, dict):
                    continue

                project_number = record.get("projectNumber")
                if (
                    str(record.get("moduleId")) != "11"
                    or str(record.get("frapAppId")) != str(recruitment_doc_name)
                    or str(project_number) != str(project_no)
                ):
                    continue

                if project_number not in project_title_by_number:
                    project_title_by_number[project_number] = _get_project_title_by_number(project_number)

                filtered_record = {"projectNumber": project_number}
                filtered_record["projectTitle"] = project_title_by_number.get(project_number)
                filtered_record.update({
                    key: value
                    for key, value in record.items()
                    if key != "projectNumber"
                })
                filtered_record.update(staff_salary_fields)
                _annotate_commit_record(filtered_record, payable=payable)
                collected.append(filtered_record)
            return collected

        filtered_records = _collect_matching(merged_commit_records, payable=True)

        if not filtered_records:
            # No payable commit. An earlier tenure's commit is often already SETTLED /
            # RE_COMMITTED — return it for information (commit_payable=False, so the UI
            # must not offer another payment against it).
            filtered_records = _collect_matching(
                _fetch_non_payable_commit_records("Salary Payment Data"), payable=False
            )

        if not filtered_records:
            # Not on the ledger at all: fall back to the amount the application itself stored,
            # so commitAmount is always present.
            stored_amount, stored_status = _get_stored_application_commit(
                "Recruitment Adhoc Contractual", recruitment_doc_name
            )
            if stored_amount:
                stored = _stored_commit_record(project_no, recruitment_doc_name, stored_amount, stored_status)
                stored.update(staff_salary_fields)
                filtered_records = [stored]

        print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] Returning {len(filtered_records)} filtered record(s)")
        _mm_notify_salary_json(
            f"Salary Payment Data - Response ({ps_emp_id})",
            {"ps_emp_id": ps_emp_id, "yyyy_month": yyyy_month, "count": len(filtered_records), "data": filtered_records},
        )
        return filtered_records

    except Exception as e:
        print(f"[SALARY_PAYMENT_DATA] [{ps_emp_id}] EXCEPTION: {str(e)}")
        frappe.log_error(frappe.get_traceback(), "Salary Payment Data Error")
        _mm_notify(
            f":rotating_light: **Salary Payment Data Exception**\n"
            f"**Employee:** {ps_emp_id}\n"
            f"**Month:** {yyyy_month or '-'}\n"
            f"**Error:** {str(e)}",
            channel_id=_MM_SALARY_CHANNEL,
        )
        return [{"status": "error", "message": str(e)}]


@frappe.whitelist()
def get_staff_commit_details(ps_emp_id, project_no):
    """
    Trace a Project Staff member back to the ledger commit that funds them:

        Project Staff Details (ps_emp_id + project_no)
          -> scr_id -> Selection Committee Report (interview_id)
            -> interview_id -> Recruitment Adhoc Contractual
              -> ledger commit (frapAppId = RAC name, moduleId = "11", projectNumber = project_no)

    Returns every document in the chain plus all matching ledger commit rows
    (across all commit statuses) and their summed committed amount.
    """
    if not ps_emp_id or not project_no:
        return {"status": "error", "message": "ps_emp_id and project_no are required"}

    staff_name = frappe.db.get_value(
        "Project Staff Details",
        {"ps_emp_id": ps_emp_id, "project_no": project_no},
        "name",
    )
    if not staff_name:
        return {"status": "error", "message": "No Project Staff Details found for the given Employee ID and Project No"}

    staff_doc = frappe.get_doc("Project Staff Details", staff_name)
    scr_id = staff_doc.get("scr_id")

    result = {
        "status": "success",
        "ps_emp_id": ps_emp_id,
        "project_no": project_no,
        "project_title": _get_project_title_by_number(project_no),
        "project_staff_details": staff_doc.as_dict(),
        "selection_committee_report": None,
        "recruitment_adhoc_contractual": None,
        "ledger_commits": [],
        "total_committed_amount": 0,
        "warnings": [],
    }

    if not scr_id:
        result["warnings"].append("Project Staff Details has no scr_id")
        return result

    interview_id = None
    if frappe.db.exists("Selection Committee Report", scr_id):
        scr_doc = frappe.get_doc("Selection Committee Report", scr_id)
        result["selection_committee_report"] = scr_doc.as_dict()
        interview_id = scr_doc.get("interview_id")
    else:
        result["warnings"].append(
            f"scr_id '{scr_id}' is not a Selection Committee Report (possibly a migrated employee: "
            f"it may be a Miscellaneous Commit name)"
        )

    ledger_ref = interview_id
    ledger_module_filter = "11"

    if interview_id and frappe.db.exists("Recruitment Adhoc Contractual", interview_id):
        result["recruitment_adhoc_contractual"] = frappe.get_doc(
            "Recruitment Adhoc Contractual", interview_id
        ).as_dict()
    elif interview_id:
        result["warnings"].append(f"Recruitment Adhoc Contractual '{interview_id}' not found")

    if not ledger_ref:
        # Migrated employee: scr_id holds a Miscellaneous Commit name
        if frappe.db.exists("Miscellaneous Commit", scr_id):
            result["miscellaneous_commit"] = frappe.get_doc("Miscellaneous Commit", scr_id).as_dict()
            ledger_ref = scr_id
            ledger_module_filter = None
        else:
            return result

    statuses = list(dict.fromkeys(SALARY_COMMIT_STATUSES + VALID_COMMIT_STATUSES))
    fetched = []
    with ThreadPoolExecutor(max_workers=len(statuses)) as executor:
        future_to_status = {executor.submit(_fetch_account_head_commits_by_status, s): s for s in statuses}
        for future in as_completed(future_to_status):
            status = future_to_status[future]
            try:
                fetched.extend(future.result())
            except Exception:
                frappe.log_error(frappe.get_traceback(), f"Staff Commit Details Ledger Error: {status}")
                result["warnings"].append(f"Could not fetch ledger commits with status {status}")

    seen = set()
    for record in fetched:
        if not isinstance(record, dict):
            continue
        if str(record.get("frapAppId")) != str(ledger_ref):
            continue
        if str(record.get("projectNumber") or "").strip() != str(project_no).strip():
            continue
        if ledger_module_filter and str(record.get("moduleId")) != ledger_module_filter:
            continue
        key = json.dumps(record, sort_keys=True, default=str)
        if key in seen:
            continue
        seen.add(key)
        result["ledger_commits"].append(record)

    result["total_committed_amount"] = sum(
        flt(r.get("commitAmount") or r.get("amount") or 0) for r in result["ledger_commits"]
    )
    if not result["ledger_commits"]:
        result["warnings"].append(f"No ledger commit found for frapAppId={ledger_ref}, projectNumber={project_no}")

    result["staff_share"] = _compute_staff_share(staff_doc, result["recruitment_adhoc_contractual"], result["warnings"])
    result["salary_payments"] = _get_staff_salary_payments(ps_emp_id, project_no, result["staff_share"])
    result["ledger_payments"] = _get_staff_ledger_payments(
        ps_emp_id, project_no, result["ledger_commits"], result["warnings"]
    )
    _apply_paid_to_share(result["staff_share"], result["ledger_payments"])
    result["tenure_history"] = _get_staff_tenure_history(staff_doc, ps_emp_id, project_no)
    result["leave_details"] = _get_staff_leave_details(staff_doc, ps_emp_id)

    return result


def _apply_paid_to_share(staff_share, ledger_payments):
    """
    Deduct what the ledger has already paid from the staff share (in place).
      paid_amount     - ledger payments with a bank transaction
      pending_amount  - ledger payments raised but not yet paid (still against the commit)
      remaining_share - share - paid: what is still to be paid out of the commit
      unraised_share  - share - paid - pending: not yet raised as any payment, i.e. what a
                        resignation decommitment could release without touching live payments
    """
    if not staff_share:
        return
    share = flt(staff_share.get("share_amount"))
    paid = flt(ledger_payments.get("total_paid_amount"))
    pending = flt(ledger_payments.get("total_payment_amount")) - paid
    staff_share.update({
        "paid_amount": paid,
        "pending_amount": pending,
        "remaining_share": max(share - paid, 0),
        "unraised_share": max(share - paid - pending, 0),
    })


def _get_staff_tenure_history(staff_doc, ps_emp_id, project_no):
    """Joining date, current term and every tenure row (joining/term/salary/increment), plus
    approved-or-pending extensions, resignations and the career month/gap totals."""
    tenures = sorted(
        (
            {
                "joining_date": t.get("pstd_joining_date"),
                "term_completion_date": t.get("pstd_term_completion_date"),
                "basic_salary": t.get("pstd_basic_salary"),
                "increment": t.get("pstd_increment"),
                "hra": t.get("pstd_hra"),
                "extension_sought": t.get("pstd_extension_sought"),
                "pi_extension_sought": t.get("pstd_pi_extension_sought"),
                "staff_extension_sought": t.get("pstd_staff_extension_sought"),
                "joining_number": t.get("pstd_joining_number"),
                "scr_id": t.get("pstd_scr_id"),
            }
            for t in staff_doc.get("table_ymed") or []
        ),
        key=lambda t: str(t["joining_date"] or ""),
    )

    extensions = frappe.get_all(
        "Project Staff Extension",
        filters={"ex_emp_id": ps_emp_id, "ex_proj_no": project_no},
        fields=[
            "name", "workflow_state", "ex_doj", "ex_date_of_expiry", "ex_last_ex_date",
            "ex_no_of_mon_worked", "ex_no_of_days_worked", "ex_period", "ex_period_pi", "ex_period_staff",
            "ex_current_basic", "increment_by_pi", "increment_by_staff",
            "ex_computed_new_joining_date", "ex_computed_new_completion_date",
            "ex_final_new_joining_date", "ex_final_new_completion_date",
            "tenure_row_created", "creation",
        ],
        order_by="creation asc",
        limit_page_length=0,
    )
    resignations = frappe.get_all(
        "Project Staff Resignation",
        filters={"applicant_emp_id": ps_emp_id, "applicant_prj_num": project_no},
        fields=["name", "workflow_state", "resignation_date", "reason", "creation"],
        order_by="creation asc",
        limit_page_length=0,
    )

    return {
        "joining_date": staff_doc.get("ps_joining_date") or (tenures[0]["joining_date"] if tenures else None),
        "current_term_completion_date": staff_doc.get("ps_term_completion_date"),
        "tenures": tenures,
        "extensions": extensions,
        "resignations": resignations,
        **_compute_total_months_and_gaps(staff_doc),
    }


def _get_staff_leave_details(staff_doc, ps_emp_id):
    """
    Leave Data holds the CL/EL balance for the employee. Leave Module holds each application
    (some older ones have no employee_id, so those are matched by login email too);
    approved applications are totalled per leave type.
    """
    leave_data = frappe.db.get_value(
        "Leave Data", {"emp_id": ps_emp_id},
        ["name", "emp_username", "emp_class", "department", "el", "cl"], as_dict=True,
    )

    # Leave applications log in as <Leave Data.emp_username>@rnd.iitg.ac.in
    emails = [f"{leave_data.emp_username}@rnd.iitg.ac.in"] if leave_data and leave_data.get("emp_username") else []
    or_filters = [["employee_id", "=", ps_emp_id]]
    if emails:
        or_filters.append(["email", "in", emails])
    applications = frappe.get_all(
        "Leave Module",
        or_filters=or_filters,
        fields=[
            "name", "leave_type", "no_of_days", "from_date", "to_date", "workflow_state", "docstatus",
            "project_no", "reason_for_leave", "station_leave_permission", "sl_from_date", "sl_to_date",
            "address_on_leave", "contact_number", "additional_remarks", "employee_id", "email", "creation",
        ],
        order_by="from_date asc",
        limit_page_length=0,
    )
    for app in applications:
        if app.get("leave_type") == "CL":
            app["cl_dates"] = frappe.get_all(
                "CL Date Row", filters={"parent": app["name"], "parenttype": "Leave Module"},
                fields=["cl_date", "day_type"], order_by="cl_date asc",
            )

    taken, by_state = {}, {}
    for app in applications:
        state = app.get("workflow_state") or "(none)"
        by_state[state] = by_state.get(state, 0) + 1
        if state == "Approved":
            lt = app.get("leave_type") or "(none)"
            taken[lt] = taken.get(lt, 0) + flt(app.get("no_of_days"))

    special = []
    if frappe.db.exists("DocType", "Special Leave Balance") and emails:
        special = frappe.get_all(
            "Special Leave Balance", filters={"employee": emails[0]},
            fields=["name", "year", "total_credited", "utilized_balance", "available_balance", "last_credit_date"],
        )

    return {
        "leave_balance": leave_data,
        "approved_days_by_type": taken,
        "applications_by_state": by_state,
        "applications": applications,
        "special_leave_balance": special,
    }


def _get_staff_ledger_payments(ps_emp_id, project_no, ledger_commits, warnings):
    """
    Payments the account ledger holds against this staff member's commit(s).

    The ledger keys payments by commit (GET /account-head-payments/commit/{n}), not by
    person, so every payment under the RAC's commit comes back and is narrowed to this
    employee by "(<ps_emp_id>)" in paymentParticular (how salary payments are labelled).
    BMR is not used: one BMR covers a whole batch of employees.
    A payment counts as paid once the ledger has a bankTransactionNumber for it.
    """
    emp_tag = f"({ps_emp_id})"
    commit_numbers = sorted({c.get("transactionCommitNumber") for c in ledger_commits if c.get("transactionCommitNumber")})

    payments, seen = [], set()
    for commit_no in commit_numbers:
        try:
            response = requests.get(f"{ACCOUNT_HEAD_PAYMENTS_API_URL}/commit/{commit_no}", timeout=15)
            response.raise_for_status()
            data = response.json()
        except Exception:
            frappe.log_error(frappe.get_traceback(), f"Staff Ledger Payments Error: commit {commit_no}")
            warnings.append(f"Could not fetch ledger payments for commit {commit_no}")
            continue
        if isinstance(data, dict):
            data = data.get("data") or data.get("results") or []
        for pay in data:
            if not isinstance(pay, dict):
                continue
            if emp_tag not in str(pay.get("paymentParticular") or ""):
                continue
            if str(pay.get("projectNumber") or "").strip() != str(project_no).strip():
                continue
            if pay.get("transactionPaymentNumber") in seen:
                continue
            seen.add(pay.get("transactionPaymentNumber"))
            payments.append(pay)

    payments.sort(key=lambda x: (str(x.get("paymentDate") or ""), x.get("transactionPaymentNumber") or 0))
    paid = [x for x in payments if x.get("bankTransactionNumber")]
    by_status = {}
    for x in payments:
        by_status[x.get("paymentStatus")] = by_status.get(x.get("paymentStatus"), 0) + 1

    return {
        "payments_count": len(payments),
        "paid_count": len(paid),
        "total_payment_amount": sum(flt(x.get("paymentAmount")) for x in payments),
        "total_paid_amount": sum(flt(x.get("paymentAmount")) for x in paid),
        "count_by_status": by_status,
        "payments": payments,
    }


def _parse_salary_records(raw):
    """Salary Staging.salary_record is a JSON array, or (older docs) one JSON object per line."""
    raw = (raw or "").strip()
    if not raw:
        return []
    try:
        data = json.loads(raw)
        return data if isinstance(data, list) else [data]
    except Exception:
        pass
    records = []
    for line in raw.splitlines():
        try:
            records.append(json.loads(line.strip()))
        except Exception:
            continue
    return records


def _get_staff_salary_payments(ps_emp_id, project_no, staff_share=None):
    """
    Month-wise salary payments for one employee on one project, from Salary Staging
    (one doc per "{year}_{month}"). months_published counts records whose status is
    PUBLISHED; everything else (PENDING_APPROVAL, PENDING_PUBLISH, FAILED) is listed
    but not counted as paid.
    """
    docs = frappe.get_all(
        "Salary Staging",
        filters={"salary_record": ["like", f"%{ps_emp_id}%"]},
        fields=["name", "salary_record"],
        limit_page_length=0,
    )

    rows = []
    for doc in docs:
        for r in _parse_salary_records(doc.salary_record):
            if not isinstance(r, dict):
                continue
            ud = r.get("salary_user_details") or {}
            bd = r.get("salary_backend_details") or {}
            if str(ud.get("employee_id") or bd.get("ps_emp_id")) != str(ps_emp_id):
                continue
            if str(r.get("projectNumber") or r.get("project_no") or bd.get("project_no")).strip() != str(project_no).strip():
                continue
            rows.append({
                "year_month": doc.name,
                "status": r.get("status"),
                "payment_status": r.get("payment_status"),
                "payment_date": r.get("payment_date"),
                "payment_amount": flt(r.get("payment_amount")),
                "gross_pay": flt(ud.get("gross_pay")),
                "net_pay": flt(ud.get("net_pay")),
                "working_days": ud.get("working_days"),
                "commit_id": r.get("commit_id") or r.get("transactionCommitNumber"),
                "bmr": r.get("bmr"),
                "payment_particular": r.get("payment_particular"),
            })

    def _sort_key(row):
        yr, _, mo = row["year_month"].partition("_")
        return (int(yr) if yr.isdigit() else 0, _SALARY_MONTH_ORDER.get(mo.lower(), 0))

    rows.sort(key=_sort_key)
    published = [x for x in rows if (x.get("status") or "").upper() == "PUBLISHED"]
    total_published = sum(x["payment_amount"] for x in published)
    share = flt((staff_share or {}).get("share_amount"))

    return {
        "months_published": len(published),
        "months_total_staged": len(rows),
        "total_published_amount": total_published,
        "total_staged_amount": sum(x["payment_amount"] for x in rows),
        "share_amount": share or None,
        "balance_of_share": (share - total_published) if share else None,
        "months": rows,
    }


def _compute_staff_share(staff_doc, rac, warnings):
    """
    One staff member's share of the RAC commit: the RAC post row matching the staff's
    designation, with total monthly cost (upfa_total_amount) x duration (upfa_duration_months).
    The ledger commit covers every vacancy; this is the amount for a single one.
    """
    if not rac:
        return None

    designation = (staff_doc.get("ps_designation") or "").strip()
    posts = [p for p in rac.get("upfa_post_details") or [] if (p.get("upfa_designation") or "").strip() == designation]
    if not posts:
        warnings.append(f"No post in the Recruitment Adhoc Contractual matches designation '{designation}'")
        return None
    if len(posts) > 1:
        warnings.append(f"{len(posts)} posts match designation '{designation}'; using the first")

    post = posts[0]
    if (post.get("month_days") or "Month") != "Month":
        warnings.append(f"Post duration unit is '{post.get('month_days')}', not Month; share not computed")
        return None

    monthly = flt(post.get("upfa_total_amount"))
    months = flt(post.get("upfa_duration_months"))
    return {
        "designation": designation,
        "monthly_amount": monthly,
        "duration_months": months,
        "share_amount": monthly * months,
        "vacancies_for_post": post.get("upfa_vacancies"),
        "post_row": post.get("name"),
    }


@frappe.whitelist()
def get_project_available_amounts(project_number):
    """
    Fetch available commit and payment amounts for a project from the external ledger API.

    Returns:
        dict: {
            "projectNumber": str,
            "totalFundReceived": float,
            "totalCommitted": float,
            "totalPaid": float,
            "availableCommitAmount": float,  # This is the "Actual Balance"
            "availablePaymentAmount": float  # This is the "Commitable"
        }
    """
    if not project_number:
        return {"status": "error", "message": "Project number is required"}

    # An overhead project's money (PDF per employee, DPF per department) lives in the
    # Accounts service's overhead fund, keyed by fundType + one scope identifier, not in
    # the project ledger. Branch before anything else so every existing caller of this
    # function — the module unlock, the balance cards, the commit form — works unchanged.
    # The scope id is resolved from the project and ownership-checked there; it is never
    # taken from the caller.
    # See docs/pdf-project-implementation.md §5.2 and docs/dpf-project-implementation.md.
    from rndopsapp.rndopsapp.overhead_fund import (
        get_overhead_summary,
        resolve_overhead_scope_for_user,
    )

    overhead = resolve_overhead_scope_for_user(project_number)
    if overhead:
        fund_type, scope = overhead
        try:
            return get_overhead_summary(fund_type, scope)
        except Exception as e:
            frappe.log_error(
                frappe.get_traceback(), f"{fund_type} Fund - Available Amounts Failed"
            )
            return {"status": "error", "message": str(e)}

    def _dev_fallback():
        """
        DEV-ONLY fallback. The balance is normally served by an external ledger
        service that is often unreachable in local setups (IP-restricted 403),
        which makes every project read zero and locks all application modules.
        When developer_mode is on we fall back to the locally recorded Fund
        Received total so the flow can be tested. Never runs in production
        (developer_mode is 0) and only when the ledger call itself fails.
        """
        if not frappe.conf.get("developer_mode"):
            return None
        try:
            pr_name = frappe.db.get_value(
                "Project Registration", {"project_no": project_number}, "name"
            ) or project_number
            received = flt(frappe.db.sql(
                "SELECT IFNULL(SUM(fund_received_amt), 0) FROM `tabFund Received` WHERE prjreg_title = %s",
                (pr_name,),
            )[0][0])
            if received <= 0:
                return None
            return {
                "status": "success",
                "source": "local_dev_fallback",
                "data": {
                    "projectNumber": project_number,
                    "totalFundReceived": received,
                    "totalCommitted": 0,
                    "totalPaid": 0,
                    "availableCommitAmount": received,
                    "availablePaymentAmount": received,
                    "actualBalance": received,
                    "committable": received,
                },
            }
        except Exception:
            return None

    try:
        api_url = f"{LEDGER_API_BASE_URL}/total-available-amounts?projectNumber={project_number}"

        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return {
                "status": "success",
                "data": {
                    "projectNumber": data.get("projectNumber", project_number),
                    "totalFundReceived": flt(data.get("totalFundReceived", 0)),
                    "totalCommitted": flt(data.get("totalCommitted", 0)),
                    "totalPaid": flt(data.get("totalPaid", 0)),
                    "availableCommitAmount": flt(data.get("availableCommitAmount", 0)),
                    "availablePaymentAmount": flt(data.get("availablePaymentAmount", 0)),
                    # Formatted display values
                    "actualBalance": flt(data.get("availablePaymentAmount", 0)),
                    "committable": flt(data.get("availableCommitAmount", 0))
                }
            }
        else:
            frappe.log_error(
                f"Ledger API Error - Status: {response.status_code}, Response: {response.text}",
                "Get Project Available Amounts API Error"
            )
            return _dev_fallback() or {
                "status": "error",
                "message": f"API returned status {response.status_code}",
                "details": response.text
            }

    except requests.exceptions.Timeout:
        frappe.log_error("Ledger API timeout", "Get Project Available Amounts Timeout")
        return _dev_fallback() or {"status": "error", "message": "API request timed out"}

    except requests.exceptions.ConnectionError as e:
        frappe.log_error(str(e), "Get Project Available Amounts Connection Error")
        return _dev_fallback() or {"status": "error", "message": "Could not connect to the ledger API"}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Get Project Available Amounts Error")
        return _dev_fallback() or {"status": "error", "message": str(e)}

# Define topics for commit and payment (assuming these topics based on user request "same for payment also")
# Ideally these should be defined in kafka_sync.py constant list, but for now using string literals or importing if added.
TOPIC_COMMIT = 'account-head-commit-events'
TOPIC_PAYMENT = 'account-head-payment-events'
TOPIC_COMMIT_DLQ = 'account-head-commit-events-dlq'
TOPIC_PAYMENT_DLQ = 'account-head-payment-events-dlq'


@frappe.whitelist()
def get_payments_by_account_head(account_head_id):
    """
    Fetch payments by accountHeadId from the external ledger API.

    Args:
        account_head_id: The account head ID to fetch payments for

    Returns:
        dict: API response with payments data or error
    """
    if not account_head_id:
        return {"status": "error", "message": "Account Head ID is required"}

    try:
        api_url = f"{ACCOUNT_HEAD_PAYMENTS_API_URL}/account-head/{account_head_id}"

        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return {
                "status": "success",
                "data": data
            }
        else:
            frappe.log_error(
                f"Get Payments API Error - Status: {response.status_code}, Response: {response.text}",
                "Get Payments By Account Head API Error"
            )
            return {
                "status": "error",
                "message": f"API returned status {response.status_code}",
                "details": response.text
            }

    except requests.exceptions.Timeout:
        frappe.log_error("Get Payments API timeout", "Get Payments By Account Head Timeout")
        return {"status": "error", "message": "API request timed out"}

    except requests.exceptions.ConnectionError as e:
        frappe.log_error(str(e), "Get Payments By Account Head Connection Error")
        return {"status": "error", "message": "Could not connect to the ledger API"}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Get Payments By Account Head Error")
        return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_commits_by_status(status):
    """
    Fetch commits by status from the external ledger API.
    Valid statuses: SETTLED, PARTIALLY_PAID, OVERPAYMENT, PENDING

    Args:
        status: The status to filter commits by

    Returns:
        dict: API response with commits data or error
    """
    if not status:
        return {"status": "error", "message": "Status is required"}

    status = status.upper()
    if status not in VALID_COMMIT_STATUSES:
        return {
            "status": "error",
            "message": f"Invalid status. Must be one of: {', '.join(VALID_COMMIT_STATUSES)}"
        }

    try:
        api_url = f"{ACCOUNT_HEAD_COMMIT_API_URL}/by-status/{status}"

        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return {
                "status": "success",
                "data": data
            }
        else:
            frappe.log_error(
                f"Get Commits By Status API Error - Status: {response.status_code}, Response: {response.text}",
                "Get Commits By Status API Error"
            )
            return {
                "status": "error",
                "message": f"API returned status {response.status_code}",
                "details": response.text
            }

    except requests.exceptions.Timeout:
        frappe.log_error("Get Commits By Status API timeout", "Get Commits By Status Timeout")
        return {"status": "error", "message": "API request timed out"}

    except requests.exceptions.ConnectionError as e:
        frappe.log_error(str(e), "Get Commits By Status Connection Error")
        return {"status": "error", "message": "Could not connect to the ledger API"}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Get Commits By Status Error")
        return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_commits_by_account_head(account_head_id):
    """
    Fetch commits by accountHeadId from the external ledger API.

    Args:
        account_head_id: The account head ID to fetch commits for

    Returns:
        dict: API response with commits data or error
    """
    if not account_head_id:
        return {"status": "error", "message": "Account Head ID is required"}

    try:
        api_url = f"{ACCOUNT_HEAD_COMMIT_API_URL}/by-account-head/{account_head_id}"

        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return {
                "status": "success",
                "data": data
            }
        else:
            frappe.log_error(
                f"Get Commits By Account Head API Error - Status: {response.status_code}, Response: {response.text}",
                "Get Commits By Account Head API Error"
            )
            return {
                "status": "error",
                "message": f"API returned status {response.status_code}",
                "details": response.text
            }

    except requests.exceptions.Timeout:
        frappe.log_error("Get Commits By Account Head API timeout", "Get Commits By Account Head Timeout")
        return {"status": "error", "message": "API request timed out"}

    except requests.exceptions.ConnectionError as e:
        frappe.log_error(str(e), "Get Commits By Account Head Connection Error")
        return {"status": "error", "message": "Could not connect to the ledger API"}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Get Commits By Account Head Error")
        return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_commits_by_account_head_and_status(account_head_id, status):
    """
    Fetch commits by accountHeadId and status from the external ledger API.
    Valid statuses: SETTLED, PARTIALLY_PAID, OVERPAYMENT, PENDING

    Args:
        account_head_id: The account head ID to fetch commits for
        status: The status to filter commits by

    Returns:
        dict: API response with commits data or error
    """
    if not account_head_id:
        return {"status": "error", "message": "Account Head ID is required"}

    if not status:
        return {"status": "error", "message": "Status is required"}

    status = status.upper()
    if status not in VALID_COMMIT_STATUSES:
        return {
            "status": "error",
            "message": f"Invalid status. Must be one of: {', '.join(VALID_COMMIT_STATUSES)}"
        }

    try:
        api_url = f"{ACCOUNT_HEAD_COMMIT_API_URL}/by-account-head/{account_head_id}/status/{status}"

        response = requests.get(api_url, timeout=10)

        if response.status_code == 200:
            data = response.json()
            return {
                "status": "success",
                "data": data
            }
        else:
            frappe.log_error(
                f"Get Commits By Account Head and Status API Error - Status: {response.status_code}, Response: {response.text}",
                "Get Commits By Account Head and Status API Error"
            )
            return {
                "status": "error",
                "message": f"API returned status {response.status_code}",
                "details": response.text
            }

    except requests.exceptions.Timeout:
        frappe.log_error("Get Commits By Account Head and Status API timeout", "Get Commits By Account Head and Status Timeout")
        return {"status": "error", "message": "API request timed out"}

    except requests.exceptions.ConnectionError as e:
        frappe.log_error(str(e), "Get Commits By Account Head and Status Connection Error")
        return {"status": "error", "message": "Could not connect to the ledger API"}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Get Commits By Account Head and Status Error")
        return {"status": "error", "message": str(e)}


# ==========================================
# New Kafka Producer Implementation - sumit
# Old implementation is commented above for reference
# ==========================================

@frappe.whitelist()
def get_commit_staging_status(reference_name, statuses=None, required_payload_keys=None):
    """
    Read-only lookup used by the "Make a Commitment" widget (CommitPayment.tsx)
    to check whether a commitment has already been staged for `reference_name`.

    "Kafka Commit Staging" is intentionally locked down to System Manager-only
    read permission, so the widget can't query it directly via the REST document
    API (every non-admin role — including staff, RnD who are the ones actually
    submitting — got a 403, silently falling back to "could not verify staging
    status" and showing the submit form even to approvers like Hos, RnD who
    should only ever see what staff, RnD already committed). This whitelisted
    method bypasses that DocType-level restriction for this one safe, read-only
    lookup, filtered to the specific reference_name the caller already has
    document-level access to.
    """
    if not reference_name:
        return {"status": "error", "message": "reference_name is required"}

    filters = {"reference_name": reference_name}
    status_list = frappe.parse_json(statuses) if isinstance(statuses, str) else statuses
    if status_list:
        filters["status"] = ["in", status_list]

    records = frappe.get_all(
        "Kafka Commit Staging",
        filters=filters,
        fields=["name", "payload", "status", "reference_doctype", "reference_name", "creation"],
        order_by="creation desc",
        ignore_permissions=True,
    )

    payload_keys = (
        frappe.parse_json(required_payload_keys)
        if isinstance(required_payload_keys, str)
        else required_payload_keys
    )
    if payload_keys:
        filtered = []
        for row in records:
            try:
                payload = json.loads(row.payload or "{}")
            except Exception:
                continue
            if all(payload.get(k) not in (None, "") for k in payload_keys):
                filtered.append(row)
        records = filtered

    return {"status": "success", "data": records}


@frappe.whitelist()
def submit_commit_data(doctype, frapAppId, name, project_name, commit_amount, budget_head, bmr=None, bill_amount=None, refDetails=None, commitParticular=None, moduleId=None, trigger_state=None, commit_type=None):
    """
    Submit commit data by staging it in Kafka Commit Staging.
    Published to Kafka when workflow reaches trigger_state (default: 'Approved').

    moduleId: optional int override sent to Kafka (e.g. 14 for ICSS PO re-commit)
    trigger_state: workflow state that fires publishing (e.g. 'Pending PO Generation' for ICSS)
    commit_type: "De-Commit" stores the amount as a negative number (e.g. -30999) whatever sign the
        caller sent. A Project Staff Resignation only ever releases money, so its rows are always
        stored negative.
    """
    resolved_trigger_state = trigger_state or "Approved"
    if str(commit_type or "").strip().lower().replace("_", "-") in ("de-commit", "decommit") or doctype == "Project Staff Resignation":
        commit_amount = -abs(flt(commit_amount))
    print(f"[COMMIT_STAGING] submit_commit_data called: doctype={doctype} name={name} frapAppId={frapAppId} project_name={project_name} commit_amount={commit_amount} budget_head={budget_head} bmr={bmr} bill_amount={bill_amount} refDetails={refDetails} commitParticular={commitParticular} moduleId={moduleId} trigger_state={resolved_trigger_state}")
    try:
        # Basic validation
        # `name` may be a staging-only reference key (e.g. "2026062222001260-po") that does
        # not correspond to a real Frappe document.  Use frapAppId for the existence check
        # when it is provided, falling back to name for callers that don't supply frapAppId.
        doc_name_for_lookup = frapAppId if frapAppId else name
        if not frappe.db.exists(doctype, doc_name_for_lookup):
            print(f"[COMMIT_STAGING] ERROR: Document {doctype} {doc_name_for_lookup} not found")
            return {"status": "error", "message": f"Document {doctype} {doc_name_for_lookup} not found"}

        # Build payload — trigger_state and moduleId stored here so check_workflow_and_publish
        # can read them without requiring a separate doctype field.
        payload = {
            "commit_amount": flt(commit_amount),
            "budget_head": budget_head,
            "project_name": project_name,
            "bmr": bmr,
            "bill_amount": flt(bill_amount) if bill_amount else None,
            "frap_app_id": frapAppId,
            "ref_details": refDetails,
            "commit_particular": commitParticular,
            "trigger_state": resolved_trigger_state
        }
        if moduleId is not None:
            payload["moduleId"] = int(moduleId)
        print(f"[COMMIT_STAGING] Payload built: {payload}")

        # Match existing staging row for the same reference + trigger_state so that
        # a PO re-commit (different trigger_state) does not overwrite the initial commit.
        existing_staging = frappe.get_all("Kafka Commit Staging", filters={
            "reference_doctype": doctype,
            "reference_name": name,
            "status": "PENDING_APPROVAL"
        }, fields=["name", "payload"], limit=10)
        print(f"[COMMIT_STAGING] Existing staging docs: {existing_staging}")

        matched = None
        for row in existing_staging:
            try:
                row_payload = json.loads(row.payload or "{}")
                if row_payload.get("trigger_state", "Approved") == resolved_trigger_state:
                    matched = row
                    break
            except Exception:
                pass

        if matched:
            staging_doc = frappe.get_doc("Kafka Commit Staging", matched.name)
            staging_doc.payload = json.dumps(payload)
            staging_doc.save(ignore_permissions=True)
            print(f"[COMMIT_STAGING] Updated existing staging doc: {matched.name}")
        else:
            staging_doc = frappe.get_doc({
                "doctype": "Kafka Commit Staging",
                "reference_doctype": doctype,
                "reference_name": name,
                "payload": json.dumps(payload),
                "status": "PENDING_APPROVAL"
            })
            staging_doc.insert(ignore_permissions=True)
            print(f"[COMMIT_STAGING] Inserted new staging doc: {staging_doc.name}")

        return {"status": "success", "message": "Commit payload staged for Kafka publishing upon approval"}

    except Exception as e:
        print(f"[COMMIT_STAGING] EXCEPTION: {str(e)}")
        frappe.log_error(frappe.get_traceback(), "Submit Commit Data Error")
        return {"status": "error", "message": str(e)}


def check_workflow_and_publish(doc, method=None, staging_names=None, force=False):
    """
    Centralized workflow hook to publish staged commit data when the document reaches
    the trigger_state stored inside each Kafka Commit Staging payload.

    Previously gated by a hardcoded applicable_doctypes list.  Now fully dynamic:
    any doctype that stages a row via submit_commit_data will be published here once
    its workflow_state matches the trigger_state in that staging row's payload.
    Default trigger_state is "Approved" (backward-compatible with all existing modules).
    ICSS uses trigger_state="Pending PO Generation".

    staging_names: restrict to these Kafka Commit Staging rows (published in creation order).
    force: publish the selected rows regardless of their trigger_state / idempotency guard
    (used when the caller names the rows explicitly, e.g. Direct Purchase 'POGenerated').
    Returns the list of staging names that failed to publish.
    """
    failed = []
    current_state = doc.get("workflow_state")
    if not current_state:
        return failed

    print(f"[CHECK_WORKFLOW] doctype={doc.doctype} name={doc.name} current_state={current_state}")

    doc_before = doc.get_doc_before_save()
    prev_state = doc_before.get("workflow_state") if doc_before else None
    print(f"[CHECK_WORKFLOW] prev_state={prev_state}")

    # Look for all pending/failed staging docs for this document
    # When the caller names rows explicitly it has already validated ownership (this lets
    # legacy rows staged under "<name>-po" be published); otherwise match by reference.
    staging_filters = {"status": ["in", ["PENDING_APPROVAL", "FAILED"]]}
    if staging_names:
        staging_filters["name"] = ["in", list(staging_names)]
    else:
        staging_filters["reference_doctype"] = doc.doctype
        staging_filters["reference_name"] = doc.name
        if doc.doctype == "Direct Purchase":
            # Legacy PO-stage commits were staged under "<DP>-po".
            staging_filters["reference_name"] = ["in", [doc.name, f"{doc.name}-po"]]
    staging_docs = frappe.get_all("Kafka Commit Staging", filters=staging_filters, order_by="creation asc")
    print(f"[CHECK_WORKFLOW] Found {len(staging_docs)} staging doc(s) for {doc.doctype}/{doc.name}")

    if not staging_docs:
        return failed

    for st in staging_docs:
        staging_doc = frappe.get_doc("Kafka Commit Staging", st.name)
        print(f"[CHECK_WORKFLOW] Processing staging doc: {staging_doc.name} payload={staging_doc.payload}")
        try:
            payload = json.loads(staging_doc.payload)
            print(f"[CHECK_WORKFLOW] Parsed payload: {payload}")

            # Each staging row carries its own trigger_state (default "Approved")
            trigger_state = payload.get("trigger_state") or "Approved"

            # Legacy Direct Purchase PO commits were staged under "<DP>-po" with the default
            # "Approved" trigger, which the document had already passed by the time the PO
            # was generated, so they never fired. A "-po" row is always the PO-stage commit:
            # publish it when the Direct Purchase reaches POGenerated.
            if doc.doctype == "Direct Purchase" and str(staging_doc.reference_name or "").endswith("-po"):
                trigger_state = "POGenerated"

            if not force and current_state != trigger_state:
                print(f"[CHECK_WORKFLOW] Skipping {staging_doc.name} — state '{current_state}' != trigger '{trigger_state}'")
                continue

            # Idempotency: skip if document was already in trigger_state before this save
            if not force and doc_before and prev_state == trigger_state:
                print(f"[CHECK_WORKFLOW] Skipping {staging_doc.name} — was already '{trigger_state}' (idempotency guard)")
                continue

            # For Indent General Form, resolve project_no from the linked Project Registration
            if doc.doctype == "Indent General Form":
                igf_project_title = doc.get("igf_project_title")
                if igf_project_title:
                    project_no = frappe.db.get_value("Project Registration", igf_project_title, "project_no")
                    if project_no:
                        print(f"[CHECK_WORKFLOW] IGF: resolved project_no={project_no} from igf_project_title={igf_project_title}")
                        payload["project_name"] = project_no

            # Link a follow-up commit (e.g. Direct Purchase PO commit) to the first one:
            # the earlier PUBLISHED row for the same document, staged on a different trigger_state.
            if trigger_state != "Approved" and not payload.get("ref_details"):
                for prev in frappe.get_all("Kafka Commit Staging", filters={
                    "reference_doctype": doc.doctype,
                    "reference_name": doc.name,
                    "status": "PUBLISHED",
                }, fields=["name", "payload"], order_by="creation asc"):
                    try:
                        prev_payload = json.loads(prev.payload or "{}")
                    except Exception:
                        continue
                    if (prev_payload.get("trigger_state") or "Approved") != trigger_state:
                        payload["ref_details"] = prev_payload.get("ref_details") or prev_payload.get("frap_app_id")
                        payload["parent_staging"] = prev.name
                        staging_doc.db_set("payload", json.dumps(payload))
                        print(f"[CHECK_WORKFLOW] Linked {staging_doc.name} to first commit {prev.name}")
                        break

            # Pass moduleId override from payload so ICSS PO re-commit uses module 14
            module_id_override = payload.get("moduleId") or payload.get("module_id")

            # Direct Purchase PO-stage commit (trigger POGenerated, or legacy "<DP>-po" row)
            # goes out under the dp_po module (Module Registry idx 29), not Direct Purchase (9).
            if (
                not module_id_override
                and doc.doctype == "Direct Purchase"
                and (trigger_state == "POGenerated" or str(staging_doc.reference_name or "").endswith("-po"))
            ):
                from rndopsapp.rndopsapp.kafka.producer.reimbursement.mapper import get_module_id
                module_id_override = get_module_id("dp_po") or 29

            # Publish to Kafka
            success = kafka_publish_commit(
                doc=doc,
                commit_amount=payload.get("commit_amount"),
                budget_head=payload.get("budget_head"),
                project_name=payload.get("project_name"),
                bmr=payload.get("bmr"),
                bill_amount=payload.get("bill_amount"),
                frap_app_id=payload.get("frap_app_id"),
                ref_details=payload.get("ref_details"),
                module_id=module_id_override,
                commit_particular=payload.get("commit_particular")
            )
            print(f"[CHECK_WORKFLOW] kafka_publish_commit returned: {success}")

            if success:
                staging_doc.db_set("status", "PUBLISHED")
                print(f"[CHECK_WORKFLOW] Staging doc {staging_doc.name} marked PUBLISHED")
                _mm_notify(
                    f":white_check_mark: **Kafka Commit Published**\n"
                    f"**DocType:** {doc.doctype}\n"
                    f"**Doc:** {doc.name}\n"
                    f"**Project:** {payload.get('project_name', '-')}\n"
                    f"**Amount:** {payload.get('commit_amount', '-')}\n"
                    f"**Budget Head:** {payload.get('budget_head', '-')}\n"
                    f"**Staging:** {staging_doc.name}"
                )
            else:
                staging_doc.db_set("status", "FAILED")
                staging_doc.db_set("error_message", "kafka_publish_commit returned False")
                failed.append(staging_doc.name)
                print(f"[CHECK_WORKFLOW] Staging doc {staging_doc.name} marked FAILED (returned False)")
                _mm_notify(
                    f":x: **Kafka Commit FAILED**\n"
                    f"**DocType:** {doc.doctype}\n"
                    f"**Doc:** {doc.name}\n"
                    f"**Project:** {payload.get('project_name', '-')}\n"
                    f"**Staging:** {staging_doc.name}"
                )

        except Exception as e:
            print(f"[CHECK_WORKFLOW] EXCEPTION on staging doc {staging_doc.name}: {str(e)}")
            frappe.log_error(frappe.get_traceback(), "Process Staged Commit Error")
            staging_doc.db_set("status", "FAILED")
            staging_doc.db_set("error_message", str(e))
            failed.append(staging_doc.name)

    return failed


@frappe.whitelist()
def manually_publish_staged_commit(reference_name, reference_doctype="Recruitment Adhoc Contractual"):
    """
    Manually publish a PENDING_APPROVAL or FAILED Kafka Commit Staging doc to Kafka.
    Use when the document is already Approved but the hook did not fire.
    """
    try:
        doc = frappe.get_doc(reference_doctype, reference_name)
        print(f"[MANUAL_PUBLISH] doctype={reference_doctype} name={reference_name} workflow_state={doc.get('workflow_state')}")

        staging_docs = frappe.get_all("Kafka Commit Staging", filters={
            "reference_doctype": reference_doctype,
            "reference_name": reference_name,
            "status": ["in", ["PENDING_APPROVAL", "FAILED"]]
        })
        print(f"[MANUAL_PUBLISH] Found {len(staging_docs)} staging doc(s)")

        if not staging_docs:
            return {"status": "info", "message": "No pending staging docs found — already published or none exist."}

        results = []
        for st in staging_docs:
            staging_doc = frappe.get_doc("Kafka Commit Staging", st.name)
            payload = json.loads(staging_doc.payload)
            print(f"[MANUAL_PUBLISH] Publishing staging doc {staging_doc.name} payload={payload}")

            module_id_override = payload.get("moduleId") or payload.get("module_id")

            success = kafka_publish_commit(
                doc=doc,
                commit_amount=payload.get("commit_amount"),
                budget_head=payload.get("budget_head"),
                project_name=payload.get("project_name"),
                bmr=payload.get("bmr"),
                bill_amount=payload.get("bill_amount"),
                frap_app_id=payload.get("frap_app_id"),
                ref_details=payload.get("ref_details"),
                module_id=module_id_override,
                commit_particular=payload.get("commit_particular")
            )
            print(f"[MANUAL_PUBLISH] kafka_publish_commit returned: {success}")

            if success:
                staging_doc.db_set("status", "PUBLISHED")
                results.append({"staging": staging_doc.name, "result": "PUBLISHED"})
                _mm_notify(
                    f":white_check_mark: **Kafka Commit Published (Manual)**\n"
                    f"**DocType:** {reference_doctype}\n"
                    f"**Doc:** {reference_name}\n"
                    f"**Project:** {payload.get('project_name', '-')}\n"
                    f"**Amount:** {payload.get('commit_amount', '-')}\n"
                    f"**Staging:** {staging_doc.name}"
                )
            else:
                staging_doc.db_set("status", "FAILED")
                staging_doc.db_set("error_message", "kafka_publish_commit returned False")
                results.append({"staging": staging_doc.name, "result": "FAILED"})
                _mm_notify(
                    f":x: **Kafka Commit FAILED (Manual)**\n"
                    f"**DocType:** {reference_doctype}\n"
                    f"**Doc:** {reference_name}\n"
                    f"**Staging:** {staging_doc.name}"
                )

        frappe.db.commit()
        return {"status": "success", "results": results}

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Manual Publish Staged Commit Error")
        print(f"[MANUAL_PUBLISH] EXCEPTION: {str(e)}")
        return {"status": "error", "message": str(e)}


def _get_form_value(*keys):
    for key in keys:
        value = frappe.form_dict.get(key)
        if value not in (None, "", "None", "null", "undefined"):
            return value
    return None


def _is_recruitment_salary_payment(doctype=None, frapAppId=None, moduleName=None, moduleId=None):
    doctype = doctype or _get_form_value("doctype", "reference_doctype")
    moduleName = moduleName or _get_form_value("moduleName", "module_name")
    moduleId = moduleId or _get_form_value("moduleId", "module_id")
    frapAppId = frapAppId or _get_form_value("frapAppId", "frap_app_id")

    return (
        doctype == "Recruitment Adhoc Contractual"
        or moduleName == "Recruitment Adhoc Contractual"
        or str(moduleName) == "11"
        or str(moduleId) == "11"
        or (frapAppId and frappe.db.exists("Recruitment Adhoc Contractual", frapAppId))
    )


def _salary_payload_identity(payload):
    """Best-effort human-readable identifier for a staged salary payload, for logs/alerts."""
    backend = payload.get("salary_backend_details") or {}
    if isinstance(backend, str):
        try:
            backend = json.loads(backend)
        except Exception:
            backend = {}
    user_details = payload.get("salary_user_details") or {}
    if isinstance(user_details, str):
        try:
            user_details = json.loads(user_details)
        except Exception:
            user_details = {}

    emp_id = backend.get("ps_emp_id") or user_details.get("employee_id") or payload.get("frapAppId")
    emp_name = user_details.get("first_name")
    if emp_id and emp_name:
        return f"{emp_name} ({emp_id})"
    return str(emp_id or payload.get("commitParticular") or "unknown")


def _append_salary_staging_record(salary_year_month, payload):
    # START MKY 2026-05-29 12:32:00 IST - Fixed salary_record to store as JSON array (was JSON Lines which fails MariaDB CHECK json_valid() constraint)
    if not salary_year_month:
        return {"status": "error", "message": "salary_year_month is required"}

    identity = _salary_payload_identity(payload)

    # Concurrent submissions for the same salary_year_month race on this
    # read-modify-write (each request reads salary_record before any of the
    # others commit their append, so only the last writer's record survives).
    # A named lock serializes appends per year-month across requests/workers.
    lock_name = f"salary_staging_{salary_year_month}"
    print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Acquiring lock {lock_name!r}...")
    got_lock = frappe.db.sql("SELECT GET_LOCK(%s, 10)", lock_name)[0][0]
    if not got_lock:
        print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] FAILED to acquire lock after 10s")
        _mm_notify(
            f":x: **Salary Staging Lock Timeout**\n"
            f"**Month:** {salary_year_month}\n"
            f"**Employee:** {identity}\n"
            f"**Error:** Could not acquire `{lock_name}` within 10s — record NOT staged"
        )
        return {"status": "error", "message": "Could not acquire salary staging lock, please retry"}
    print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Lock acquired")

    try:
        created = False
        print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Attempting to stage")
        print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Payload keys: {list(payload.keys())}")

        if frappe.db.exists("Salary Staging", salary_year_month):
            print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Existing staging doc found — updating")
            staging_doc = frappe.get_doc("Salary Staging", salary_year_month)

            # Parse existing salary_record as JSON array
            existing_raw = staging_doc.get("salary_record") or "[]"
            try:
                existing_records = json.loads(existing_raw)
                if not isinstance(existing_records, list):
                    existing_records = [existing_records]
            except Exception:
                existing_records = []

            before_count = len(existing_records)
            existing_identities = [_salary_payload_identity(r) for r in existing_records]
            print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Records before append: {before_count} -> {existing_identities}")

            # Append new payload and serialize back as a valid JSON array
            existing_records.append(payload)
            staging_doc.salary_record = json.dumps(existing_records, default=str)
            staging_doc.save(ignore_permissions=True)
            print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Updated staging doc: {staging_doc.name} ({before_count} -> {len(existing_records)} records)")
        else:
            print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] No existing doc — creating new staging doc")
            # Store as a JSON array with one element so json_valid() constraint passes
            salary_record_json = json.dumps([payload], default=str)
            staging_doc = frappe.get_doc({
                "doctype": "Salary Staging",
                "name": salary_year_month,
                "salary_record": salary_record_json,
            })
            if frappe.get_meta("Salary Staging").has_field("salary_year_month"):
                staging_doc.salary_year_month = salary_year_month
            staging_doc.name = salary_year_month
            staging_doc.flags.name_set = True  # bypass DocType autoname (format:{YYYY}_{MMMM})
            staging_doc.insert(ignore_permissions=True)
            created = True
            before_count = 0
            print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Inserted new staging doc: {staging_doc.name}")

        frappe.db.commit()
        after_count = before_count + 1
        print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] db.commit() done. created={created}, total_records={after_count}")

        _mm_notify(
            f":white_check_mark: **Salary Staged**\n"
            f"**Month:** {salary_year_month}\n"
            f"**Employee:** {identity}\n"
            f"**Doc:** {staging_doc.name} ({'created' if created else 'updated'})\n"
            f"**Total records now:** {after_count}"
        )

        return {
            "status": "success",
            "message": "Salary record appended",
            "name": staging_doc.name,
            "created": created,
        }

    except Exception as e:
        print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] EXCEPTION: {str(e)}")
        frappe.log_error(frappe.get_traceback(), "Append Salary Staging Record Error")
        _mm_notify(
            f":rotating_light: **Salary Staging Exception**\n"
            f"**Month:** {salary_year_month}\n"
            f"**Employee:** {identity}\n"
            f"**Error:** {str(e)}"
        )
        return {"status": "error", "message": str(e)}
    finally:
        frappe.db.sql("SELECT RELEASE_LOCK(%s)", lock_name)
        print(f"[SALARY_STAGING] [{salary_year_month}] [{identity}] Lock released")
    # END MKY


@frappe.whitelist()
def submit_payment_data(doctype=None, name=None, project_name=None, payment_amount=None, budget_head=None, bmr=None, refDetails=None, frapAppId=None, moduleName=None, salary_year_month=None):
    """
    Create or update an AccountHeadPayment document and publish it to Kafka.

    Accepts values from explicit arguments, falling back to frappe.form_dict
    for fields not passed directly. Both snake_case and camelCase form keys
    are supported (e.g. paymentStatus == payment_status).

    Flow:
        1. Salary/recruitment payments (detected via frapAppId + moduleName):
           - Stages the payment via _append_salary_staging_record.
           - Returns immediately with the staging result; does NOT create an
             AccountHeadPayment document.
        2. All other payments:
           - Loads existing doc if `name` is provided and exists, otherwise
             inserts a new AccountHeadPayment.
           - Resolves project_ref_number: accepts the Frappe PK or project_no;
             looks up the PK when a project_no is passed.
           - Resolves budget_head: accepts the Frappe PK, budget_head label, or
             numeric id; looks up the PK when a label/id is passed.
           - Defaults payment_status to "PENDING" and payment_date to today()
             if not supplied.
           - Publishes the saved document to Kafka topic
             `account-head-payment-events`.
           - Notifies Mattermost on every outcome (success, failure, exception).

    Args:
        doctype (str): Frappe DocType name (e.g. "AccountHeadPayment").
        name (str | None): Frappe document name/ID to update. Pass None,
            "None", "null", or "" to create a new document.
        project_name (str): Project reference number or project_no value.
        payment_amount (float | str): Payment amount.
        budget_head (str): Budget Head PK, label, or numeric id.
        bmr (str): BMR number linked to the payment.
        refDetails (str): Payment reference details. For an approved Miscellaneous
            Commit, a numeric value is also accepted as the legacy-selected ledger TID
            when the transactionCommitNumber form key was omitted.
        frapAppId (str): Frap App identifier; used to detect salary payments.
        moduleName (str): Module name; used together with frapAppId to detect
            salary payments.
        salary_year_month (str): Year-month string (e.g. "2026-06") required
            for salary staging. Falls back to form_dict keys
            salary_year_month / salaryYearMonth / year_month / yearMonth.

    Returns:
        dict: Always returns a dict with at least a "status" key.
            Success  → {"status": "success", "message": str,
                        "name": str, "data": dict}
            Failure  → {"status": "error",   "message": str}
    """
    try:
        doctype = doctype or _get_form_value("doctype", "reference_doctype")
        frapAppId = frapAppId or _get_form_value("frapAppId", "frap_app_id")
        moduleName = moduleName or _get_form_value("moduleName", "module_name")
        print(
            f"[PAYMENT_DEBUG] submit_payment_data called. doctype={doctype} name={name} "
            f"project_name={project_name} payment_amount={payment_amount} budget_head={budget_head} "
            f"bmr={bmr} refDetails={refDetails} frapAppId={frapAppId} moduleName={moduleName} "
            f"salary_year_month={salary_year_month}"
        )
        print(f"[PAYMENT_DEBUG] form_dict keys received: {list(frappe.form_dict.keys())}")
        _mm_notify(
            f":inbox_tray: **submit_payment_data Called**\n"
            f"**DocType:** {doctype}\n"
            f"**Name:** {name}\n"
            f"**Project:** {project_name or '-'}\n"
            f"**Amount:** {payment_amount or '-'}\n"
            f"**Budget Head:** {budget_head or '-'}\n"
            f"**frapAppId:** {frapAppId or '-'}\n"
            f"**moduleName:** {moduleName or '-'}\n"
            f"**salary_year_month:** {salary_year_month or '-'}\n"
            f"**form_dict keys:** {list(frappe.form_dict.keys())}"
        )

        if _is_recruitment_salary_payment(doctype=doctype, frapAppId=frapAppId, moduleName=moduleName):
            # --- Step 1: persist to Salary Staging for audit record ---
            salary_year_month = salary_year_month or _get_form_value(
                "salary_year_month", "salaryYearMonth", "year_month", "yearMonth"
            )
            salary_payload = dict(frappe.form_dict)
            _salary_backend = frappe.form_dict.get("salary_backend_details") or {}
            if isinstance(_salary_backend, str):
                try:
                    import json as _json
                    _salary_backend = _json.loads(_salary_backend)
                except Exception:
                    _salary_backend = {}
            salary_payload.update({
                "doctype": doctype, "name": name,
                "project_name": project_name, "payment_amount": payment_amount,
                "budget_head": budget_head, "bmr": bmr, "refDetails": refDetails,
                "frapAppId": frapAppId, "moduleName": moduleName,
                "salary_year_month": salary_year_month,
                "status": "PENDING_PUBLISH",
                "project_no": _get_form_value("project_no") or _salary_backend.get("project_no"),
                "account_number": _get_form_value("account_number"),
            })
            salary_payload.pop("cmd", None)

            _block = _salary_record_resignation_block(salary_payload, salary_year_month)
            if _block:
                print(f"[SUBMIT_PAYMENT_DATA] BLOCKED: {_block}")
                return {"status": "error", "message": _block}

            _entry_identity = _salary_payload_identity(salary_payload)
            print(f"[SUBMIT_PAYMENT_DATA] [{salary_year_month}] [{_entry_identity}] Salary payment detected. frapAppId={frapAppId} moduleName={moduleName} doctype={doctype}")
            _mm_notify(
                f":inbox_tray: **Salary Payment Received**\n"
                f"**Month:** {salary_year_month or '-'}\n"
                f"**Employee:** {_entry_identity}\n"
                f"**frapAppId:** {frapAppId}\n"
                f"**Amount:** {payment_amount or '-'}"
            )
            _mm_notify_salary_json("Salary Payment - Before Publish", salary_payload)

            if salary_year_month:
                _append_salary_staging_record(salary_year_month, salary_payload)
            else:
                print(f"[SUBMIT_PAYMENT_DATA] [{_entry_identity}] WARNING: salary_year_month could not be resolved — record was NOT staged")
                _mm_notify(
                    f":warning: **Salary Staging Skipped**\n"
                    f"**Employee:** {_entry_identity}\n"
                    f"**frapAppId:** {frapAppId}\n"
                    f"**Error:** salary_year_month missing/unresolved from request — record NOT written to Salary Staging"
                )

            # --- Step 2: create AccountHeadPayment and publish to Kafka immediately ---
            # Prefer numeric moduleId ("11") so the mapper can cast it directly to int
            _sal_module = _get_form_value("moduleId", "module_id") or str(moduleName or "11")

            # Resolve project reference
            _sal_project = project_name or _get_form_value("project_name", "projectNumber", "project_no")
            if _sal_project and not frappe.db.exists("Project Registration", _sal_project):
                _found = frappe.db.get_value("Project Registration", {"project_no": _sal_project}, "name")
                if _found:
                    _sal_project = _found

            # Resolve budget head
            _sal_bh = budget_head or _get_form_value("budget_head", "accountHeadId", "account_head_id")
            if _sal_bh and not frappe.db.exists("Budget Head", _sal_bh):
                _found = (
                    frappe.db.get_value("Budget Head", {"budget_head": _sal_bh}, "name")
                    or frappe.db.get_value("Budget Head", {"id": _sal_bh}, "name")
                )
                if _found:
                    _sal_bh = _found

            print(f"[PAYMENT_DEBUG] [{salary_year_month}] [{_entry_identity}] Resolved _sal_project={_sal_project!r} _sal_bh={_sal_bh!r}")

            if not _sal_project:
                print(f"[PAYMENT_DEBUG] [{salary_year_month}] [{_entry_identity}] ERROR: project_ref_number could not be resolved")
                _mm_notify(f":x: **Salary Payment Error**\n**frapAppId:** {frapAppId}\n**Error:** project_ref_number is required")
                return {"status": "error", "message": "project_ref_number is required for salary payment"}
            if not _sal_bh:
                print(f"[PAYMENT_DEBUG] [{salary_year_month}] [{_entry_identity}] ERROR: budget_head could not be resolved")
                _mm_notify(f":x: **Salary Payment Error**\n**frapAppId:** {frapAppId}\n**Error:** budget_head is required")
                return {"status": "error", "message": "budget_head is required for salary payment"}

            # A commit being COMMITTED on the ledger doesn't mean the project has
            # actually received the money yet — paying out against an unfunded
            # commit is exactly what caused the "not yet covered by received
            # funds" DLQ rejections (2026-08-29, projects 2627C-0031/0042-
            # CIEN0793LABO). Block here, before the doc even exists, instead of
            # finding out days later from a Kafka DLQ message. Fails open if the
            # ledger check itself errors — same posture as
            # get_active_loan_for_project elsewhere, so a ledger outage doesn't
            # block every salary payment in the system.
            _sal_requested_amount = flt(payment_amount or _get_form_value("payment_amount") or 0)
            _sal_project_no = frappe.db.get_value("Project Registration", _sal_project, "project_no") or _sal_project
            _sal_funds = get_project_available_amounts(_sal_project_no)
            if _sal_funds.get("status") == "success":
                _sal_available = flt(_sal_funds["data"].get("availablePaymentAmount"))
                if _sal_available < _sal_requested_amount:
                    print(f"[PAYMENT_DEBUG] [{salary_year_month}] [{_entry_identity}] BLOCKED: available={_sal_available} < requested={_sal_requested_amount}")
                    _mm_notify(
                        f":no_entry: **Salary Payment Blocked — Insufficient Funds**\n"
                        f"**frapAppId:** {frapAppId}\n"
                        f"**Project:** {_sal_project_no}\n"
                        f"**Requested:** {_sal_requested_amount}\n"
                        f"**Available:** {_sal_available}"
                    )
                    return {
                        "status": "error",
                        "message": (
                            f"Cannot pay {_sal_requested_amount}: project {_sal_project_no} only has "
                            f"{_sal_available} available for payment (funds received vs. already "
                            f"committed). Record the missing Fund Received before retrying."
                        ),
                    }

            _sal_commit_id = _positive_transaction_commit_number(_get_form_value(
                "transactionCommitNumber", "transaction_commit_number", "commitId", "commit_id", "tid", "TID"
            ))
            _sal_commit_app_id = frapAppId or _get_form_value("frapAppId", "frap_app_id")
            if not _sal_commit_id:
                from rndopsapp.rndopsapp.kafka.producer.reimbursement.mapper import resolve_budget_head_id

                _sal_commit_id = _miscellaneous_commit_tid_from_payment_reference(
                    refDetails or _get_form_value("refDetails", "ref_details"),
                    _sal_commit_app_id,
                    _sal_project_no,
                    resolve_budget_head_id(_sal_bh),
                )
            if not _sal_commit_id:
                from rndopsapp.rndopsapp.kafka.producer.reimbursement.mapper import resolve_budget_head_id

                _sal_commit_id = _resolve_project_transaction_commit_number(
                    _sal_project_no,
                    resolve_budget_head_id(_sal_bh),
                    _sal_commit_app_id,
                )
            if not _sal_commit_id:
                msg = (
                    "Could not resolve a unique transactionCommitNumber for this salary payment. "
                    "The payment was not published; refresh the pending commit and retry."
                )
                frappe.log_error(
                    f"frapAppId={frapAppId}; projectNumber={_sal_project_no}; budget_head={_sal_bh}",
                    "Salary Payment Missing Commit TID",
                )
                _mm_notify(f":x: **Salary Payment Not Published**\n**frapAppId:** {frapAppId}\n**Error:** {msg}")
                return {"status": "error", "message": msg}

            _sal_doc = frappe.new_doc("AccountHeadPayment")
            _sal_doc.project_ref_number = _sal_project
            _sal_doc.budget_head        = _sal_bh
            _sal_doc.payment_amount     = flt(payment_amount or _get_form_value("payment_amount") or 0)
            _sal_doc.payment_bmr        = bmr or _get_form_value("bmr")
            _sal_doc.payment_particular = (
                _get_form_value("payment_particular", "paymentParticular", "commitParticular")
                or f"Salary payment - {frapAppId}"
            )
            _sal_doc.payment_date   = _get_form_value("payment_date", "commitDate") or today()
            _sal_doc.payment_status = _get_form_value("payment_status", "paymentStatus") or "PENDING"
            _sal_doc.commit_id = _sal_commit_id

            _sal_doc.flags.ignore_permissions = True
            _sal_doc.insert()
            print(f"[PAYMENT_DEBUG] Salary AccountHeadPayment inserted: {_sal_doc.name}")

            _sal_success = kafka_publish_payment(
                doc=_sal_doc,
                project_name=None,
                payment_amount=None,
                budget_head=None,
                bmr=None,
                ref_details=refDetails,
                frap_app_id=frapAppId,
                module_name=_sal_module,
            )
            print(f"[PAYMENT_DEBUG] Salary kafka_publish_payment returned: {_sal_success}")

            _dto_result = _sal_doc.as_dict()
            _dto_result["kafka_publish_success"] = _sal_success

            if _sal_success:
                _mm_notify(
                    f":white_check_mark: **Salary Kafka Published**\n"
                    f"**frapAppId:** {frapAppId}\n"
                    f"**Doc:** {_sal_doc.name}\n"
                    f"**Project:** {_sal_doc.project_ref_number or '-'}\n"
                    f"**Amount:** {_sal_doc.payment_amount or '-'}\n"
                    f"**Budget Head:** {_sal_doc.budget_head or '-'}"
                )
                _mm_notify_salary_json("Salary Payment - After DTO Publish", _dto_result)
                return {
                    "status": "success",
                    "message": "Salary payment published to Kafka",
                    "name": _sal_doc.name,
                    "data": _sal_doc.as_dict(),
                }
            else:
                _mm_notify(
                    f":x: **Salary Kafka FAILED**\n"
                    f"**frapAppId:** {frapAppId}\n"
                    f"**Doc:** {_sal_doc.name}\n"
                    f"**Project:** {_sal_doc.project_ref_number or '-'}"
                )
                _mm_notify_salary_json("Salary Payment - After DTO Publish (FAILED)", _dto_result)
                return {"status": "error", "message": "Failed to publish salary payment to Kafka"}

        # Normalize name: treat "None", "null", empty string as actual None
        if not name or name in ("None", "null", "undefined", ""):
            name = None

        doc = None
        if name:
            try:
                doc = frappe.get_doc(doctype, name)
            except frappe.DoesNotExistError:
                pass

        # If doc doesn't exist (not saved yet), initialize new one
        is_new = False
        if not doc:
            is_new = True
            doc = frappe.new_doc(doctype)

        # --- Populate Document Fields ---
        # Helper to prefer explicit arg, then form field, then existing doc value
        def get_val(arg_val, fieldname, default=None):
            if arg_val is not None:
                return arg_val
            if fieldname in frappe.form_dict:
                return frappe.form_dict[fieldname]
            return getattr(doc, fieldname, default)

        raw_project_ref = get_val(project_name, 'project_ref_number')
        resolved_project_ref = raw_project_ref

        if raw_project_ref and not frappe.db.exists("Project Registration", raw_project_ref):
            found_proj = frappe.db.get_value("Project Registration", {"project_no": raw_project_ref}, "name")
            if found_proj:
                resolved_project_ref = found_proj

        doc.project_ref_number = resolved_project_ref
        doc.payment_amount = flt(get_val(payment_amount, 'payment_amount', 0))

        # Resolve Budget Head to valid Link Name (PK)
        raw_budget_head = get_val(budget_head, 'budget_head')
        resolved_budget_head = raw_budget_head

        # If value exists and is not already a valid PK, try to find the PK
        if raw_budget_head and not frappe.db.exists("Budget Head", raw_budget_head):
            # Try by 'budget_head' field (e.g. "Equipments")
            found_name = frappe.db.get_value("Budget Head", {"budget_head": raw_budget_head}, "name")
            if not found_name:
                # Try by 'id' field (if integer passed)
                found_name = frappe.db.get_value("Budget Head", {"id": raw_budget_head}, "name")

            if found_name:
                resolved_budget_head = found_name

        doc.budget_head = resolved_budget_head
        doc.payment_bmr = get_val(bmr, 'payment_bmr')

        # Populate other fields from form_dict if present, supporting camelCase alternatives
        field_map = {
            'payment_particular': ['paymentParticular'],
            'payment_reference_details': ['paymentRefDetails'],
            'payment_status': ['paymentStatus'],
            'bank_transaction_number': ['bankTransactionNumber'],
            'bank_transaction_date': ['bankTransactionDate'],
            'commit_id': ['commitId', 'transactionCommitNumber', 'transaction_commit_number', 'tid', 'TID']
        }

        for field in ['payment_date', 'payment_particular', 'payment_reference_details',
                      'payment_status', 'bank_transaction_number', 'bank_transaction_date', 'commit_id']:
            val = None
            if field in frappe.form_dict:
                val = frappe.form_dict[field]
            elif field in field_map:
                for alt_key in field_map[field]:
                    if alt_key in frappe.form_dict:
                        val = frappe.form_dict[alt_key]
                        break

            if val is not None:
                doc.set(field, val)

        # Default status if not set
        if not doc.payment_status:
            doc.payment_status = "PENDING"

        # Default dates if not set
        if not doc.payment_date:
            doc.payment_date = today()

        # Validate required fields for naming and integrity
        if is_new:
            if not doc.project_ref_number:
                _mm_notify(
                    f":x: **Payment Validation Error**\n"
                    f"**DocType:** {doctype}\n"
                    f"**Name:** {name}\n"
                    f"**Error:** Project Reference Number is required to create a Payment"
                )
                return {"status": "error", "message": "Project Reference Number is required to create a Payment"}
            if not doc.budget_head:
                _mm_notify(
                    f":x: **Payment Validation Error**\n"
                    f"**DocType:** {doctype}\n"
                    f"**Name:** {name}\n"
                    f"**Error:** Budget Head is required to create a Payment"
                )
                return {"status": "error", "message": "Budget Head is required to create a Payment"}

        # Check required ledger identifiers before inserting/updating the payment.
        # Accounts rejects project-payment events without the parent's transaction TID.
        from rndopsapp.rndopsapp.kafka.producer.reimbursement.mapper import (
            resolve_budget_head_id, get_project_number
        )
        _pre_project = get_project_number(doc.project_ref_number)
        _pre_bh_id = resolve_budget_head_id(doc.budget_head)
        print(f"[PAYMENT_DEBUG] pre-flight projectNumber={_pre_project!r} accountHeadId={_pre_bh_id!r}")

        if not _pre_project:
            msg = f"Cannot publish: project_ref_number '{doc.project_ref_number}' did not resolve to a project number"
            _mm_notify(f":x: **Kafka Payment Pre-flight Failed**\n**Doc:** {doc.name or '-'}\n**Error:** {msg}")
            return {"status": "error", "message": msg}

        if _pre_bh_id is None:
            msg = f"Cannot publish: budget_head '{doc.budget_head}' has no integer id/idx — update the Budget Head record"
            _mm_notify(f":x: **Kafka Payment Pre-flight Failed**\n**Doc:** {doc.name or '-'}\n**Error:** {msg}")
            return {"status": "error", "message": msg}

        from rndopsapp.rndopsapp.kafka.producer.overhead import is_overhead_project

        explicit_commit_id = _positive_transaction_commit_number(doc.commit_id) or _positive_transaction_commit_number(
            _get_form_value(
                "transactionCommitNumber", "transaction_commit_number", "commitId", "commit_id", "tid", "TID"
            )
        )
        payment_frap_app_id = frapAppId or _get_form_value("frapAppId", "frap_app_id")
        if not explicit_commit_id:
            explicit_commit_id = _miscellaneous_commit_tid_from_payment_reference(
                refDetails or _get_form_value("refDetails", "ref_details"),
                payment_frap_app_id,
                _pre_project,
                _pre_bh_id,
            )
        if explicit_commit_id:
            doc.commit_id = explicit_commit_id
        elif not is_overhead_project(doc.project_ref_number):
            resolved_commit_id = _resolve_project_transaction_commit_number(
                _pre_project, _pre_bh_id, payment_frap_app_id
            )
            if not resolved_commit_id:
                msg = (
                    "Could not resolve a unique transactionCommitNumber for this payment. "
                    "The payment was not published; refresh the pending commit and retry."
                )
                frappe.log_error(
                    f"frapAppId={payment_frap_app_id}; projectNumber={_pre_project}; "
                    f"accountHeadId={_pre_bh_id}; payment_doc={doc.name or '(new)'}",
                    "Account Head Payment Missing Commit TID",
                )
                _mm_notify(f":x: **Kafka Payment Not Published**\n**Doc:** {doc.name or '-'}\n**Error:** {msg}")
                return {"status": "error", "message": msg}
            doc.commit_id = resolved_commit_id
            print(f"[PAYMENT_DEBUG] resolved transactionCommitNumber={resolved_commit_id} for frapAppId={payment_frap_app_id}")

        # Save document to generate name/ID
        doc.flags.ignore_permissions = True
        print(f"[PAYMENT_DEBUG] Before save. is_new={is_new} doc.name={doc.name}")
        if is_new:
            doc.insert()
        else:
            doc.save()

        print(f"[PAYMENT_DEBUG] After save. doc.name={doc.name}")

        # Using the saved document for Kafka publishing
        # We pass explicit args as None to let the mapper use the doc's values we just saved
        print(f"[PAYMENT_DEBUG] Calling kafka_publish_payment for {doc.name}")
        success = kafka_publish_payment(
            doc=doc,
            project_name=None,
            payment_amount=None,
            budget_head=None,
            bmr=None,
            ref_details=refDetails,
            frap_app_id=frapAppId,
            module_name=moduleName
        )
        print(f"[PAYMENT_DEBUG] kafka_publish_payment returned: {success}")

        if success:
            _mm_notify(
                f":white_check_mark: **Kafka Payment Published**\n"
                f"**DocType:** {doctype}\n"
                f"**Doc:** {doc.name}\n"
                f"**Project:** {doc.project_ref_number or '-'}\n"
                f"**Amount:** {doc.payment_amount or '-'}\n"
                f"**Budget Head:** {doc.budget_head or '-'}"
            )
            return {
                "status": "success",
                "message": "Payment published to Kafka",
                "name": doc.name,
                "data": doc.as_dict()
            }
        else:
            _mm_notify(
                f":x: **Kafka Payment FAILED**\n"
                f"**DocType:** {doctype}\n"
                f"**Doc:** {doc.name}\n"
                f"**Project:** {doc.project_ref_number or '-'}"
            )
            return {"status": "error", "message": "Failed to publish payment"}

    except Exception as e:
        print(f"[PAYMENT_DEBUG] Exception in submit_payment_data: {str(e)}")
        frappe.log_error(frappe.get_traceback(), "Submit Payment Data Error")
        _mm_notify(
            f":rotating_light: **submit_payment_data Exception**\n"
            f"**DocType:** {doctype}\n"
            f"**Name:** {name}\n"
            f"**Error:** {str(e)}"
        )
        return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_account_head_payment_dlq_errors(project_number=None, budget_head=None, reference_name=None):
    """
    Widget-facing counterpart to kafka/dlq_control_api.list_payment_dlq_logs
    (the admin-only, unfiltered view) — this is what the frontend that
    actually submitted a payment polls, scoped to just that payment/project,
    so a submitter sees "why did my payment fail" without needing access to
    the admin DLQ control page.

    Referenced by name in kafka/consumer/payment_dlq/consumer.py and mapper.py
    since that DLQ handler was built, but never implemented until now.

    Pass reference_name for a single payment, or project_number (+ optionally
    budget_head, resolved the same way submit_payment_data resolves it) to see
    every DLQ rejection recorded against that project/account head.
    """
    filters = {}
    if reference_name:
        filters["reference_name"] = reference_name
    if project_number:
        filters["project_number"] = project_number
    if budget_head:
        account_head_id = (
            frappe.db.get_value("Budget Head", budget_head, "id")
            or frappe.db.get_value("Budget Head", {"budget_head": budget_head}, "id")
        )
        if account_head_id is not None:
            filters["account_head_id"] = account_head_id

    if not filters:
        return {"status": "error", "message": "reference_name or project_number is required"}

    rows = frappe.get_all(
        "Kafka Payment DLQ Log",
        filters=filters,
        fields=[
            "name", "error_type", "error_message", "project_number", "account_head_id",
            "reference_doctype", "reference_name", "failed_at", "creation",
        ],
        order_by="creation desc",
        ignore_permissions=True,
    )
    for row in rows:
        row["why"] = row.get("error_message") or (
            "Ledger service rejected this payment but sent no error message with it "
            f"(error_type={row.get('error_type') or 'unknown'})."
        )
    return {"status": "success", "data": rows}


def _staged_employee_id(record):
    """ps_emp_id a staged salary record belongs to ("" when it cannot be told)."""
    backend = _parse_staged_blob(record.get("salary_backend_details"))
    user = _parse_staged_blob(record.get("salary_user_details"))
    return str(backend.get("ps_emp_id") or user.get("employee_id") or "").strip()


def _existing_salary_payment(project, particular, amount):
    """Name of an AccountHeadPayment that already carries this salary payment, if any."""
    if not (project and particular):
        return None
    if project and not frappe.db.exists("Project Registration", project):
        project = frappe.db.get_value("Project Registration", {"project_no": project}, "name") or project
    return frappe.db.get_value(
        "AccountHeadPayment",
        {"project_ref_number": project, "payment_particular": particular, "payment_amount": flt(amount)},
        "name",
    )


@frappe.whitelist()
def publish_salary_staging(salary_year_month, ps_emp_id=None, dry_run=0, force=0):
    """
    Publish staged salary records for the given year-month to Kafka.

    ps_emp_id: publish only this employee's record(s) of the month. When it is given the
        call also refuses to re-publish a payment that already exists as an
        AccountHeadPayment (same project, particulars and amount) — the normal salary
        page publishes immediately and never marks the staging row, so such rows still
        look pending. Pass force=1 to publish anyway.
    dry_run: 1 = only report what would be published (and any duplicates); nothing is
        created, published or saved.
    Without ps_emp_id the behaviour is unchanged (whole month, no duplicate check).

    Reads the Salary Staging document keyed by salary_year_month, iterates
    every record in the salary_record JSON array, creates an AccountHeadPayment
    document for each, and publishes it to Kafka via kafka_publish_payment.

    Each record's status inside the JSON array is updated to "PUBLISHED" or
    "FAILED" after the attempt. The staging document is saved once at the end.

    Args:
        salary_year_month (str): Primary key of the Salary Staging document
            (e.g. "2026_june" or "2026-06").

    Returns:
        dict: {
            "status": "success" | "error",
            "published": int,    # count of records successfully published
            "failed": int,       # count of records that failed
            "skipped": int,      # count of records already published
            "total": int,
            "message": str
        }
    """
    if not salary_year_month:
        return {"status": "error", "message": "salary_year_month is required"}

    if not frappe.db.exists("Salary Staging", salary_year_month):
        return {"status": "error", "message": f"Salary Staging '{salary_year_month}' not found"}

    try:
        staging_doc = frappe.get_doc("Salary Staging", salary_year_month)
        raw = staging_doc.get("salary_record") or "[]"
        try:
            records = json.loads(raw)
            if not isinstance(records, list):
                records = [records]
        except Exception:
            return {"status": "error", "message": "salary_record is not valid JSON"}

        published = failed = skipped = 0
        emp_filter = (ps_emp_id or "").strip()
        dry_run = bool(cint(dry_run))
        force = bool(cint(force))
        matched = 0
        would_publish = []
        duplicates = []
        blocked = []

        for idx, record in enumerate(records):
            if emp_filter:
                if _staged_employee_id(record) != emp_filter:
                    continue
                matched += 1

            if record.get("status") == "PUBLISHED":
                skipped += 1
                continue

            if emp_filter and not force:
                dup = _existing_salary_payment(
                    record.get("project_name") or record.get("projectNumber"),
                    record.get("payment_particular") or record.get("commitParticular"),
                    record.get("payment_amount") or record.get("commitAmount"),
                )
                if dup:
                    duplicates.append({"index": idx, "payment_doc": dup,
                                       "particular": record.get("payment_particular") or record.get("commitParticular")})
                    continue

            # Not overridable with force. The row's status is left untouched so it
            # can be published once the resignation is approved.
            block = _salary_record_resignation_block(record, salary_year_month)
            if block:
                blocked.append({"index": idx, "employee": _staged_employee_id(record), "message": block})
                continue

            if dry_run:
                would_publish.append({
                    "index": idx,
                    "particular": record.get("payment_particular") or record.get("commitParticular"),
                    "amount": record.get("payment_amount") or record.get("commitAmount"),
                    "project": record.get("project_name") or record.get("projectNumber"),
                })
                continue

            # Pull all fields from the staged record
            rec_name       = record.get("name") or None
            rec_project    = record.get("project_name") or record.get("projectNumber")
            rec_amount     = record.get("payment_amount") or record.get("commitAmount")
            rec_bhead      = record.get("budget_head")
            rec_bmr        = record.get("bmr")
            rec_ref        = record.get("refDetails")
            rec_app_id     = record.get("frapAppId")
            # Use moduleId (already an int/digit string) so the mapper can cast it directly
            rec_module_id  = str(record.get("moduleId") or "11")
            rec_particular = record.get("payment_particular") or record.get("commitParticular")
            rec_pay_date   = record.get("payment_date") or record.get("commitDate")
            rec_pay_status = record.get("payment_status") or "PENDING"
            rec_commit_id  = record.get("transactionCommitNumber") or None

            print(f"[SALARY_PUBLISH] Processing record {idx}: frapAppId={rec_app_id} project={rec_project} amount={rec_amount} moduleId={rec_module_id}")

            try:
                # Normalize name — always create a fresh AccountHeadPayment
                if not rec_name or rec_name in ("None", "null", "undefined", ""):
                    rec_name = None

                doc = None
                if rec_name:
                    try:
                        doc = frappe.get_doc("AccountHeadPayment", rec_name)
                    except frappe.DoesNotExistError:
                        pass

                is_new = not doc
                if is_new:
                    doc = frappe.new_doc("AccountHeadPayment")

                # Resolve project_ref_number: accept project_no or Frappe PK
                raw_proj = rec_project
                if raw_proj and not frappe.db.exists("Project Registration", raw_proj):
                    found = frappe.db.get_value("Project Registration", {"project_no": raw_proj}, "name")
                    if found:
                        raw_proj = found
                doc.project_ref_number = raw_proj

                # Resolve budget head: accept name, label, or numeric id string
                raw_bh = rec_bhead
                if raw_bh and not frappe.db.exists("Budget Head", raw_bh):
                    found = (
                        frappe.db.get_value("Budget Head", {"budget_head": raw_bh}, "name")
                        or frappe.db.get_value("Budget Head", {"id": raw_bh}, "name")
                    )
                    if found:
                        raw_bh = found
                doc.budget_head    = raw_bh
                doc.payment_amount = flt(rec_amount or 0)
                doc.payment_bmr    = rec_bmr
                doc.payment_status = rec_pay_status
                doc.payment_date   = rec_pay_date or today()
                if rec_particular:
                    doc.payment_particular = rec_particular
                if rec_commit_id:
                    doc.commit_id = rec_commit_id

                if is_new and not doc.project_ref_number:
                    raise ValueError("project_ref_number is required")
                if is_new and not doc.budget_head:
                    raise ValueError("budget_head is required")

                doc.flags.ignore_permissions = True
                if is_new:
                    doc.insert()
                else:
                    doc.save()

                print(f"[SALARY_PUBLISH] Saved AccountHeadPayment: {doc.name}")

                success = kafka_publish_payment(
                    doc=doc,
                    project_name=None,
                    payment_amount=None,
                    budget_head=None,
                    bmr=None,
                    ref_details=rec_ref,
                    frap_app_id=rec_app_id,
                    module_name=rec_module_id,  # digit string "11" → mapper casts to int 11
                )
                print(f"[SALARY_PUBLISH] kafka_publish_payment returned: {success}")

                if success:
                    records[idx]["status"] = "PUBLISHED"
                    records[idx]["payment_doc"] = doc.name
                    published += 1
                    _mm_notify(
                        f":white_check_mark: **Salary Kafka Published**\n"
                        f"**Staging:** {salary_year_month}\n"
                        f"**Doc:** {doc.name}\n"
                        f"**Project:** {doc.project_ref_number or '-'}\n"
                        f"**Amount:** {doc.payment_amount or '-'}\n"
                        f"**Budget Head:** {doc.budget_head or '-'}"
                    )
                else:
                    records[idx]["status"] = "FAILED"
                    failed += 1
                    _mm_notify(
                        f":x: **Salary Kafka FAILED**\n"
                        f"**Staging:** {salary_year_month}\n"
                        f"**Doc:** {doc.name}\n"
                        f"**Project:** {doc.project_ref_number or '-'}"
                    )

            except Exception as rec_err:
                print(f"[SALARY_PUBLISH] Exception on record {idx}: {str(rec_err)}")
                frappe.log_error(frappe.get_traceback(), f"Salary Publish Record Error [{salary_year_month}][{idx}]")
                records[idx]["status"] = "FAILED"
                records[idx]["error"] = str(rec_err)
                failed += 1
                _mm_notify(
                    f":rotating_light: **Salary Publish Exception**\n"
                    f"**Staging:** {salary_year_month}\n"
                    f"**Record index:** {idx}\n"
                    f"**Error:** {str(rec_err)}"
                )

        if emp_filter and not matched:
            return {"status": "error", "message": f"No staged record for {emp_filter} in {salary_year_month}"}

        if dry_run:
            return {
                "status": "success", "dry_run": True, "employee": emp_filter or None,
                "matched": matched, "would_publish": would_publish, "duplicates": duplicates,
                "blocked": blocked,
                "already_published": skipped,
                "message": f"dry run: {len(would_publish)} would publish, {len(duplicates)} already exist as AccountHeadPayment, {skipped} already PUBLISHED",
            }

        # Persist updated statuses back to the staging doc
        staging_doc.salary_record = json.dumps(records, default=str)
        staging_doc.save(ignore_permissions=True)
        frappe.db.commit()

        total = len(records)
        summary = f"total={total} published={published} failed={failed} skipped={skipped} blocked={len(blocked)}"
        if emp_filter:
            summary = f"employee={emp_filter} matched={matched} published={published} failed={failed} skipped={skipped} duplicates={len(duplicates)} blocked={len(blocked)}"
        print(f"[SALARY_PUBLISH] Done: {summary}")

        result = {
            "status": "success" if failed == 0 and not blocked else "partial",
            "published": published,
            "failed": failed,
            "skipped": skipped,
            "blocked": blocked,
            "total": total,
            "message": summary,
        }
        if emp_filter:
            result.update({"employee": emp_filter, "matched": matched, "duplicates": duplicates})
        return result

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Publish Salary Staging Error")
        _mm_notify(
            f":rotating_light: **publish_salary_staging Exception**\n"
            f"**Staging:** {salary_year_month}\n"
            f"**Error:** {str(e)}"
        )
        return {"status": "error", "message": str(e)}


# START OJS 2026-04-23 12:45:00 IST - Added endpoints to fetch workflow states securely
@frappe.whitelist()
def get_workflow_states(doctype):
    try:
        # Union of states from every workflow on this doctype (active or not)
        # plus any workflow_state values already present on documents, so legacy
        # or renamed states are selectable too.
        workflows = frappe.get_all("Workflow", filters={"document_type": doctype}, pluck="name")
        states = set()
        if workflows:
            states.update(frappe.get_all("Workflow Document State", filters={"parent": ["in", workflows]}, pluck="state"))
        if frappe.get_meta(doctype).has_field("workflow_state"):
            states.update(frappe.db.get_all(doctype, pluck="workflow_state", distinct=True))
        states.discard(None)
        states.discard("")
        if not states:
            return {"status": "error", "message": "No workflow found"}
        return {"status": "success", "data": sorted(states)}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@frappe.whitelist()
def get_document_state(doctype, docname):
    try:
        if not frappe.db.exists(doctype, docname):
            return {"status": "error", "message": "Document not found"}
        state = frappe.db.get_value(doctype, docname, "workflow_state")
        return {"status": "success", "state": state or "Draft / Not Set"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

def _get_client_ip():
    try:
        env = frappe.local.request.environ
        forwarded = env.get("HTTP_X_FORWARDED_FOR", "").split(",")[0].strip()
        return forwarded or env.get("REMOTE_ADDR", "Unknown")
    except Exception:
        return "Unknown"




@frappe.whitelist()
def set_workflow_state(
    doctype,
    docname,
    state,
    comment=None,
    override_password=None,
    verify_username=None,
    verify_password=None,
):
    try:
        from rndopsapp.external_auth import verify_external_user

        user = frappe.session.user
        ip = _get_client_ip()

        if secret_matches(override_password, "workflow_verify_bypass_password"):
            # Bypass password typed at the admin gate skips identity verification entirely.
            verified_user = user
        elif not secret_matches(override_password, "admin_action_password"):
            return {"status": "error", "message": "Incorrect password. State not changed."}
        elif not verify_username or not verify_password:
            return {"status": "error", "message": "Identity verification required. State not changed."}
        elif not verify_external_user(verify_username, verify_password):
            frappe.logger().warning(
                f"[Workflow Override] Failed identity verification for '{verify_username}' "
                f"(admin session: {user}) | IP: {ip}"
            )
            return {"status": "error", "message": "Incorrect user verification. State not changed."}
        else:
            verified_user = verify_username

        if not frappe.db.exists(doctype, docname):
            return {"status": "error", "message": "Document not found"}

        prev_state = frappe.db.get_value(doctype, docname, "workflow_state") or "Unknown"
        comment = (comment or "").strip()

        frappe.db.set_value(doctype, docname, "workflow_state", state, update_modified=False)
        # Raw set_value skips doc hooks, so mirror fields (e.g. Fund Sanction's
        # visible "Workflow Status") must be kept in sync here by hand.
        if frappe.get_meta(doctype).has_field("sanction_workflow_status"):
            frappe.db.set_value(
                doctype, docname,
                {"sanction_workflow_status": state, "workflow_status": state},
                update_modified=False,
            )

        reason_text = f" | Reason: {comment}" if comment else ""
        override_comment = frappe.get_doc({
            "doctype": "Comment",
            "comment_type": "Workflow",
            "reference_doctype": doctype,
            "reference_name": docname,
            "content": (
                f"[Manual Override] Workflow state changed by {user} "
                f"(verified identity: {verified_user}) "
                f"via Admin Panel: {prev_state} → {state}{reason_text} | IP: {ip}"
            ),
        }).insert(ignore_permissions=True)

        frappe.db.commit()

        # Pending Action Email: this write skips doc_events entirely (raw
        # db.set_value, same as Put Back), so the pipeline has to be told
        # explicitly. Never raises — a notifier failure must not turn this
        # admin override's success into an error response.
        try:
            from rndopsapp.rndopsapp.email.pending_action.notifier import notify_state_write

            notify_state_write(
                doctype,
                docname,
                new_state=state,
                trigger_source="Admin Override",
                old_state=prev_state,
                audit_ref=override_comment.name,
            )
        except Exception:
            frappe.log_error(frappe.get_traceback(), "Pending Action Email: notify_state_write call failed")

        return {
            "status": "success",
            "message": f"{docname} → {state}",
            "from_state": prev_state,
            "to_state": state,
            "changed_by": user,
            "verified_user": verified_user,
            "comment": comment or None,
            "ip": ip,
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "set_workflow_state failed")
        return {"status": "error", "message": str(e)}


@frappe.whitelist()
def get_workflow_state_history(doctype, docname, limit=30):
    """
    Returns the manual workflow override history for a document,
    parsed from Workflow-type Comments, including the recorded IP address.
    """
    import re

    try:
        comments = frappe.get_all(
            "Comment",
            filters={
                "comment_type": "Workflow",
                "reference_doctype": doctype,
                "reference_name": docname,
            },
            fields=["name", "content", "creation", "owner"],
            order_by="creation desc",
            limit=int(limit),
        )

        history = []
        for c in comments:
            if "[Manual Override]" not in c.content:
                continue

            entry = {
                "creation": str(c.creation),
                "owner": c.owner,
                "from_state": None,
                "to_state": None,
                "ip": None,
                "reason": None,
            }

            # from_state → to_state  (after "Admin Panel: ")
            m = re.search(r"Admin Panel:\s*(.+?)\s*→\s*(.+?)(?:\s*\||$)", c.content)
            if m:
                entry["from_state"] = m.group(1).strip()
                entry["to_state"] = m.group(2).strip()

            # IP address
            m = re.search(r"\|\s*IP:\s*([^\s|]+)", c.content)
            if m:
                entry["ip"] = m.group(1).strip()

            # Reason
            m = re.search(r"\|\s*Reason:\s*(.+?)(?:\s*\|IP:|\s*\|\s*IP:|$)", c.content)
            if m:
                entry["reason"] = m.group(1).strip()

            history.append(entry)

        return {"status": "success", "history": history}
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "get_workflow_state_history failed")
        return {"status": "error", "message": str(e)}


# ============================================================
# SALARY STAGING SEARCH ENDPOINT (Salary View page)
# ============================================================

_SALARY_MONTH_ORDER = {
    "january": 1, "february": 2, "march": 3, "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9, "october": 10, "november": 11, "december": 12,
}


@frappe.whitelist(allow_guest=True)
def search_salary_records(query=None, year=None, month=None, status=None, page=1, page_size=20):
    """
    Flatten and search Salary Staging records (one row per employee per month).

    Each `Salary Staging` doc is named "{year}_{month}" (e.g. "2026_june") and
    stores its `salary_record` field as a JSON array of commit payloads, each
    carrying a `salary_user_details` block with the employee's pay breakup.
    This flattens all such docs into rows and supports free-text search plus
    year/month/status filters, paginated.

    Args:
        query     (str): Free-form search — matches employee id/name/email,
                          department, designation, project number, year_month.
        year      (str): Optional exact year filter, e.g. "2026".
        month     (str): Optional exact month filter, e.g. "june".
        status    (str): Optional exact status filter, e.g. "PENDING_PUBLISH".
        page      (int): 1-based page number (default 1).
        page_size (int): Results per page (default 20, capped at 200).

    Returns:
        {
            "status": "success",
            "total": <int>,
            "page": <int>,
            "page_size": <int>,
            "results": [ {year_month, year, month, employee_id, employee_name,
                          email, department, designation, basic_salary, hra,
                          working_days, gross_pay, id_card_charge,
                          total_deduction, net_pay,
                          status, project_number, commit_date}, ... ],
            "available_year_months": [<all Salary Staging doc names>],
            "available_statuses": [<distinct status values found>],
        }
    """
    try:
        page = max(1, int(page or 1))
        page_size = min(200, max(1, int(page_size or 20)))
        
        name_filters = {}
        if year and month:
            name_filters["name"] = f"{str(year).strip()}_{str(month).strip().lower()}"
        elif year:
            name_filters["name"] = ["like", f"{str(year).strip()}_%"]
        elif month:
            name_filters["name"] = ["like", f"%_{str(month).strip().lower()}"]

        staging_docs = frappe.get_all(
            "Salary Staging",
            filters=name_filters,
            fields=["name", "salary_record"],
            limit_page_length=0,
        )

        dept_cache = {}

        def resolve_dept(dept_id):
            if not dept_id:
                return "—"
            if dept_id not in dept_cache:
                dept_cache[dept_id] = frappe.db.get_value("Department_prornd", dept_id, "dept_name") or dept_id
            return dept_cache[dept_id]

        rows = []
        statuses_seen = set()

        for doc in staging_docs:
            year_month = doc.name
            if "_" in year_month:
                yr, mo = year_month.split("_", 1)
            else:
                yr, mo = year_month, ""

            try:
                records = json.loads(doc.salary_record or "[]")
                if not isinstance(records, list):
                    records = [records]
            except Exception:
                records = []

            for r in records:
                ud = r.get("salary_user_details") or {}
                bd = r.get("salary_backend_details") or {}
                rec_status = r.get("status")
                if rec_status:
                    statuses_seen.add(rec_status)

                rows.append({
                    "year_month": year_month,
                    "year": yr,
                    "month": mo,
                    "employee_id": ud.get("employee_id") or bd.get("ps_emp_id"),
                    "employee_name": ud.get("first_name"),
                    "email": ud.get("email_id"),
                    "department": resolve_dept(ud.get("department")),
                    "designation": ud.get("designation"),
                    "basic_salary": ud.get("basic_salary"),
                    "hra": ud.get("hra"),
                    "working_days": ud.get("working_days"),
                    "gross_pay": ud.get("gross_pay"),
                    "id_card_charge": ud.get("id_card_charge"),
                    "total_deduction": ud.get("total_deduction"),
                    "net_pay": ud.get("net_pay"),
                    "status": rec_status,
                    "project_number": r.get("projectNumber") or bd.get("project_no"),
                    "commit_date": r.get("commitDate"),
                })

        if status:
            rows = [r for r in rows if (r.get("status") or "").lower() == str(status).lower()]

        if query:
            q = str(query).strip().lower()

            def matches(r):
                haystack = [
                    r.get("employee_id"), r.get("employee_name"), r.get("email"),
                    r.get("department"), r.get("designation"), r.get("project_number"),
                    r.get("year_month"),
                ]
                return any(q in str(f).lower() for f in haystack if f)

            rows = [r for r in rows if matches(r)]

        rows.sort(key=lambda r: (
            -(int(r["year"]) if str(r["year"]).isdigit() else 0),
            -_SALARY_MONTH_ORDER.get((r.get("month") or "").lower(), 0),
            (r.get("employee_name") or "").lower(),
        ))

        total = len(rows)
        offset = (page - 1) * page_size
        page_rows = rows[offset: offset + page_size]

        all_year_months = (
            [d.name for d in staging_docs] if not (year or month)
            else [d.name for d in frappe.get_all("Salary Staging", fields=["name"], limit_page_length=0)]
        )

        return {
            "status": "success",
            "total": total,
            "page": page,
            "page_size": page_size,
            "results": page_rows,
            "available_year_months": sorted(all_year_months, reverse=True),
            "available_statuses": sorted(statuses_seen) or ["PENDING_APPROVAL", "PENDING_PUBLISH", "PUBLISHED", "FAILED"],
        }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "search_salary_records error")
        return {"status": "error", "message": str(e)}
# END OJS


@frappe.whitelist()
def delete_salary_record(year_month=None, employee_id=None, project_number=None, commit_date=None, override_password=None):
    """
    Remove a single employee's entry from a Salary Staging doc's `salary_record`
    JSON array (one Salary Staging doc holds all employees' records for a month,
    so this is a read-modify-write, not a doc-level delete). If the array becomes
    empty, the Salary Staging doc itself is deleted. Password-gated like the other
    Danger Zone actions (set_workflow_state, delete_project_registrations).
    """

    if not secret_matches(override_password, "admin_action_password"):
        return {"status": "error", "message": "Incorrect password. Record not deleted."}

    if not year_month or not employee_id:
        return {"status": "error", "message": "year_month and employee_id are required"}

    if not frappe.db.exists("Salary Staging", year_month):
        return {"status": "error", "message": "Salary Staging record not found"}

    lock_name = f"salary_staging_{year_month}"
    got_lock = frappe.db.sql("SELECT GET_LOCK(%s, 10)", lock_name)[0][0]
    if not got_lock:
        return {"status": "error", "message": "Could not acquire salary staging lock, please retry"}

    try:
        staging_doc = frappe.get_doc("Salary Staging", year_month)
        try:
            records = json.loads(staging_doc.salary_record or "[]")
            if not isinstance(records, list):
                records = [records]
        except Exception:
            records = []

        def matches(r):
            ud = r.get("salary_user_details") or {}
            bd = r.get("salary_backend_details") or {}
            rec_emp_id = ud.get("employee_id") or bd.get("ps_emp_id")
            if str(rec_emp_id) != str(employee_id):
                return False
            if project_number and str(r.get("projectNumber") or bd.get("project_no")) != str(project_number):
                return False
            if commit_date and str(r.get("commitDate")) != str(commit_date):
                return False
            return True

        before_count = len(records)
        remaining = [r for r in records if not matches(r)]
        removed_count = before_count - len(remaining)

        if removed_count == 0:
            return {"status": "error", "message": "No matching record found to delete"}

        user = frappe.session.user
        ip = _get_client_ip()

        if remaining:
            staging_doc.salary_record = json.dumps(remaining, default=str)
            staging_doc.save(ignore_permissions=True)
        else:
            frappe.delete_doc("Salary Staging", year_month, ignore_permissions=True)

        frappe.db.commit()

        _mm_notify(
            f":wastebasket: **Salary Record Deleted**\n"
            f"**Month:** {year_month}\n"
            f"**Employee:** {employee_id}\n"
            f"**Deleted by:** {user}\n"
            f"**IP:** {ip}\n"
            f"**Remaining records in month:** {len(remaining)}"
        )

        return {
            "status": "success",
            "message": f"Deleted {removed_count} record(s) for {employee_id} in {year_month}",
            "removed_count": removed_count,
            "remaining_count": len(remaining),
        }
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "delete_salary_record failed")
        return {"status": "error", "message": str(e)}
    finally:
        frappe.db.sql("SELECT RELEASE_LOCK(%s)", lock_name)


@frappe.whitelist(methods=["POST"])
def save_salary_draft(yyyy_month=None, draft_data=None, category=None):
    """
    Save the in-progress salary register of one month (one "Salary Draft" per month).
    category is "research" or "consultancy"; each is stored in its own field.
    Merges by employee ID: only the employees sent are replaced, everyone else's saved
    data is kept, so callers should send only the employees they edited.
    Only stores the draft: no payments, commits or Salary Staging.
    Read it back with GET /api/resource/Salary Draft/<yyyy_month>.
    """
    frappe.only_for(("staff, RnD", "System Manager"))

    yyyy_month = str(yyyy_month or "")
    year, separator, month = yyyy_month.partition("-")
    valid_months = {f"{m:02d}" for m in range(1, 13)}
    if not (separator and len(year) == 4 and year.isdecimal() and month in valid_months):
        frappe.throw("yyyy_month must be in YYYY-MM format, for example 2026-11")

    category = str(category or "").strip().lower()
    if category not in ("research", "consultancy"):
        frappe.throw("category must be research or consultancy")
    fieldname = f"{category}_draft_data"

    try:
        data = frappe.parse_json(draft_data)
    except ValueError:
        data = None
    if not isinstance(data, dict):
        frappe.throw("draft_data must be a JSON object keyed by employee ID")

    if not frappe.db.exists("Salary Draft", yyyy_month):
        try:
            frappe.get_doc({"doctype": "Salary Draft", "salary_year_month": yyyy_month}).insert()
        except frappe.DuplicateEntryError:
            # someone else created this month's draft at the same moment; merge into theirs
            frappe.db.rollback()
            frappe.clear_messages()

    # lock the row so two saves at the same moment can't overwrite each other
    doc = frappe.get_doc("Salary Draft", yyyy_month, for_update=True)
    saved = frappe.parse_json(doc.get(fieldname) or "{}")
    saved.update(data)
    doc.set(fieldname, json.dumps(saved, ensure_ascii=False))
    doc.save()

    return {
        "status": "success",
        "name": doc.name,
        "category": category,
        "modified": str(doc.modified),
        "modified_by": doc.modified_by,
    }
