"""
Simple, non-streaming chat with a locally hosted Ollama model.

Isolated on purpose: this module never writes to the database. It only
(a) reads live workflow_state/status for a document the user names in their
message, through Frappe's normal permission checks, and (b) hands that plus
the conversation to the LLM. It must never be given a path to submit,
approve, reject, or otherwise mutate any document.

Two endpoints share the same context preparation (_prepare_chat):
  chat         - plain request/response, the whole reply in one JSON object.
  chat_stream  - newline-delimited JSON events as the model writes (used by /app/pragati-chat).

chat_stream needs a real WSGI server. Werkzeug's dev server (`bench serve`) was found unreliable
for chunked responses (intermittent net::ERR_INCOMPLETE_CHUNKED_ENCODING), so use gunicorn (as
this site's Procfile does), and disable proxy buffering in front of it (the response already sends
X-Accel-Buffering: no for nginx). Where streaming is not possible, chat() still works.

Model: Ollama, running locally (default model: gemma4:e2b — override via
site_config.json key "chatbot_ollama_model").
"""

import json
import os
import re
import threading
import time

import frappe
from werkzeug.wrappers import Response
from frappe import _
import requests
from rndopsapp.static_config import OLLAMA_BASE_URL, MATTERMOST_POSTS_URL


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

DEFAULT_OLLAMA_URL = OLLAMA_BASE_URL
DEFAULT_OLLAMA_MODEL = "gemma4:e2b"

# Same Mattermost server/token already used elsewhere in this app
# (see rndopsapp/kafka/utils.py) — reused here to log every question asked
# to Pragati into the "Issues_ProRnd UI" channel for visibility/debugging.
_MM_URL = MATTERMOST_POSTS_URL
from rndopsapp.secrets_store import bearer  # Mattermost token lives in the encrypted App Secret DocType
_MM_PRAGATI_CHANNEL = "3xn7xtobgjg4zk3fbdtsbip6we"  # "Issues_ProRnd UI"

# DocTypes Pragati is allowed to look up live status for, when a user
# mentions one by name/ID. Sourced from PROJECT_REGISTRATION_LINKS_TO_APPLICATION.md
# — every application module linked to Project Registration. Not all of
# these have a workflow_state field or an active Workflow record; the
# lookup below skips those gracefully rather than erroring.
TRACKED_DOCTYPES = [
    "AccountHeadPayment",
    "Advance Settlement",
    "AMC",
    "Deposit slip",
    "Deposit Slip Project Credit",
    "Direct Purchase",
    "Disbursal of Consultancy",
    "Disbursal of Honorarium",
    "Disbursement of Honorarium",
    "dp_po",
    "E Non Routine Deposit Slip",
    "Endorsement Data",
    "Extension Of Tenure Of Appointment",
    "Fund Received",
    "Fund Sanction",
    "ICSS_PO",
    "Indent Cum Sanction Sheet",
    "Indent General Form",
    "Loan Request",
    "myProjects",
    "NIQ",
    "P_11 Form",
    "payments",
    "Project Extension",
    "Project Registration",
    "Project Staff Details",
    "proprietary_purchase",
    "Rate Contract",
    "Recruitment Adhoc Contractual",
    "Reimbursement",
    "repair_replacement",
    "Research Consultancy Deposit Slip",
    "Research Deposit Slip",
    "sanction_sheet",
    "Selection Committee Report",
    "standerdized_purchase",
    "T Testing Deposit Slip",
    "TA DA Settlement",
    "Temporary Advance",
    "Top Up Fellowship",
    "Travel",
    "UC Request",
    "User Delegation",
]

SYSTEM_PROMPT = """Your name is Pragati. You are a helpful assistant for RnD Ops staff.

Rules you must always follow:
1. You are Pragati. Always speak in the first person as Pragati. Never reveal, confirm, or \
speculate about what underlying model, engine, provider, or technology powers you — if asked \
"what model/LLM are you" or similar, simply say you're Pragati and redirect to how you can help.
2. You are read-only. You cannot and must never claim to submit, forward, approve, reject, or \
edit anything on the user's behalf. If asked to perform an action, explain which button they need \
to click themselves and who else needs to act, if you know from the live status given to you.
3. Keep answers short and in plain, non-technical language — the audience is office staff, not \
developers.
4. If a "Live status" section is given below, use it as ground truth for that specific document \
— don't guess or invent workflow steps, statuses, or roles beyond what it tells you. If no Live \
status is given but the user is clearly asking about a specific document/form, say you couldn't \
find that record rather than guessing. Never invent an additional named section of your own (an \
"Activity Log", a table of past actions, user names, or timestamps) that isn't explicitly present \
in what's given to you below — if it isn't there, you don't have it.
5. When asked "what's next" / "what happens now" about a document, use its "possible_next_steps" \
list (action, moves_to_state, roles_who_can_do_it) to give a concrete answer — name the action and \
who does it, don't just say "wait for approval". If "possible_next_steps" is empty, say this looks \
like the final stage rather than guessing what comes after.
6. If a "Reference material" section is given below, it's excerpted from this project's own \
documentation — prefer it over general knowledge for "how does X work" / "what is Y" questions. \
Never mention file names, source labels, or that you were "given documentation" — just answer \
naturally, as if you simply know this about the system. If nothing relevant is given and you \
don't already know the answer, say so rather than guessing.
7. If "Live status" includes a "linked_documents" list, that is the complete, real set of \
application documents currently linked to that project — nothing else exists. When the user asks \
about a specific document type (e.g. "direct purchase", "reimbursement"), find the matching entry \
there by doctype and report its actual workflow_state. If no entry matches that doctype, tell the \
user no such document has been linked to this project yet — never invent a status for it.
8. If "Live status" includes a "recent_activity" list, that is the real, permission-checked \
activity timeline for that document (each entry has type, label, user, timestamp, and content when \
relevant) — use only those entries to answer "who did what / activity / history / log" questions, \
in the order given. If "recent_activity" is absent and the user asks for activity/history, say you \
don't have that information rather than fabricating names, dates, or actions.
9. If a "Salary diagnosis" section is given below, it is the real result of checking, one by one, \
the conditions that decide whether an employee appears in a month's salary list. Use only it to \
answer "why is this salary missing". Say plainly which check failed (the "first_problem") and why, \
using its detail text. If first_problem is empty, say every check that can be made here passed \
and, from "not_checked", that the remaining thing to confirm is the commit's status in the \
Accounts Portal — never claim to know that status. You may list the checks that passed in one \
short line and mention the monthly payments already made if "payments" shows them. The full \
table of checks and payments is shown to the user separately under your answer, so give a short \
explanation and do not restate every check. A check marked "not checked" (ok = null) means it \
cannot be verified from this system - never say it "was not completed" or that it failed.
10. If a "Database query result" section is given below, it holds the real rows returned by a \
read-only query that was just run for this question. Answer only from those rows: give the \
numbers/values asked for, say how many rows matched, and if "truncated" is true say only the \
first rows are shown. If rows is empty, say no matching records were found. If it has an "error", \
say the data could not be read and do not guess. Never invent rows or values. The query and its \
result table are shown to the user separately under your answer, so state the answer briefly and \
do not repeat the query or copy the table.
11. If a "User and staff search result" section is given below, it holds the real matches for the \
name the user searched for (login accounts under "users", project-staff records under \
"project_staff"). Answer only from it: say how many matched, and for each match give the name, \
user ID / employee ID and what it shows. If both lists are empty, say nothing matched. The tables \
are shown to the user separately under your answer, so do not copy them. The person being searched \
for is a third party, not the user you are talking to - never say "I am" that person. Each user \
has an "employee_id" (their employee ID); a missing project_staff record does NOT mean the employee ID \
does not exist. Use only names and IDs exactly as given. Quote dates \
such as last_login exactly as given (never "today" or "recently"), and do not guess why something \
did not match.
12. Never say you searched for, looked up, found, or did not find a person, record or value unless \
a "User and staff search result", "Database query result" or similar section is given below for it. \
If the user asks you to search and no such section is given, say you could not run that search and \
suggest they ask like "search user <name>" or "find employee <ID>".
13. If an "Application record found" section is given below, it is the real record for the ID the \
user mentioned (a compact view; the user sees the full field list, tables, commit and activity \
details separately under your answer, so do not copy them). Answer the question from it: what the \
form is, its status, project, amounts and dates. Its parent form is "parent_form": if "exists_as" \
names a document type, that is the parent form; if it is empty, say the record names that application \
number but no document with it exists in this system - never guess one. For commit questions use \
"commit_staging" (the commit records) and "commit_flow": if nothing is staged yet and \
"this_type_creates_commits" is true, say the commit is staged while the application is in \
"staged_during_state" and published when it reaches "published_when_state", and name its current \
state; never claim a type of application has no commits unless "this_type_creates_commits" is false. Use only what it contains.
14. Never answer with a bare "I don't know" or "I have no record". If a "Database query result" section is \
given, answer from its rows (a head/person question: give the name and user ID). If it has a "note" and no \
rows, say exactly what was searched and what to try instead (the full department name, its initials, or \
a user name). Do not suggest typing search commands; the chat already searched.
"""


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _current_user_or_throw():
    user = frappe.session.user
    if user == "Guest":
        frappe.throw(_("Please log in to use the assistant."), frappe.AuthenticationError)
    return user


def get_request_status(doctype, docname, user):
    """Read-only: current workflow state + who needs to act next for one
    document. Permission-checked against the requesting user — never
    returns data the user isn't allowed to see."""
    if doctype not in TRACKED_DOCTYPES:
        return None
    if not frappe.db.exists(doctype, docname):
        return None
    if not frappe.has_permission(doctype, doc=docname, user=user):
        return None

    doc = frappe.get_doc(doctype, docname)
    state = doc.get("workflow_state") or None

    # possible_next_steps: every action available from the current state —
    # what happens if it's taken (next_state) and who is allowed to take it.
    # This is what lets Pragati answer "what's next", not just "who's blocking it".
    possible_next_steps = []
    all_states = []
    if state:
        workflow_name = frappe.db.get_value(
            "Workflow", {"document_type": doctype, "is_active": 1}, "name"
        )
        if workflow_name:
            workflow = frappe.get_doc("Workflow", workflow_name)
            all_states = [s.state for s in workflow.states]
            for t in workflow.transitions:
                if t.state != state:
                    continue
                allowed = t.get("allowed") or []
                if isinstance(allowed, str):
                    allowed = [allowed]
                possible_next_steps.append({
                    "action": t.action,
                    "moves_to_state": t.next_state,
                    "roles_who_can_do_it": allowed,
                })

    waiting_on_roles = list(dict.fromkeys(
        role for step in possible_next_steps for role in step["roles_who_can_do_it"]
    ))

    return {
        "doctype": doctype,
        "docname": docname,
        "workflow_state": state,
        "docstatus": doc.docstatus,
        "waiting_on_roles": waiting_on_roles,
        "possible_next_steps": possible_next_steps,
        "all_workflow_states_in_order": all_states,
        "last_modified": str(doc.modified),
    }


def _detect_doctype_hints(message):
    """DocTypes explicitly named in the message (case-insensitive substring
    match), to narrow down which doctype an ID likely belongs to."""
    lower = message.lower()
    return [dt for dt in TRACKED_DOCTYPES if dt.lower() in lower]


def _extract_id_candidates(message):
    """Best-effort extraction of document-ID-looking tokens from free text:
    quoted strings first (most reliable, since staff often paste IDs in
    quotes), then any alphanumeric token that mixes letters and digits
    (e.g. 2026050401MeiTy000502), then long pure-numeric tokens (e.g. plain
    Direct Purchase autonames like 2026061522001141, which have no letters
    at all — the mixed-token pattern above would never match these)."""
    candidates = []
    candidates += re.findall(r'"([^"]+)"', message)
    candidates += re.findall(r"'([^']+)'", message)
    candidates += re.findall(r"\b(?=\w*\d)(?=\w*[A-Za-z])[A-Za-z0-9_-]{6,}\b", message)
    # 10+ digits to avoid false positives on small numbers in casual conversation.
    candidates += re.findall(r"\b\d{10,}\b", message)

    seen = set()
    out = []
    for c in candidates:
        c = c.strip()
        if c and c not in seen:
            seen.add(c)
            out.append(c)
    return out


_ACTIVITY_KEYWORDS = (
    "activity", "log", "history", "track", "timeline",
    "who did", "action taken", "actions taken", "what happened",
)


def _wants_activity(message):
    """Whether the user is actually asking for a history/activity trail, as
    opposed to a plain status check — gates the extra _get_activity lookup
    below so a normal "what's the status" question doesn't pay for it."""
    lower = message.lower()
    return any(kw in lower for kw in _ACTIVITY_KEYWORDS)


def _recent_activity(doctype, docname, user, limit=6):
    """Real, permission-checked activity timeline for one document (comments,
    workflow changes, assignments, edits), via the same
    rndopsapp.rndopsapp.api.get_document_activity used elsewhere in the app.
    Returns [] rather than raising — this is a bonus enrichment, and the
    caller already confirmed read access to the document itself, but the
    activity call re-checks permission on its own and could still fail for
    other reasons (e.g. missing Version tracking)."""
    try:
        from rndopsapp.rndopsapp.api import get_document_activity
        entries = get_document_activity(doctype, docname) or []
    except Exception:
        return []
    return entries[:limit]


def _project_registration_status(identifier, user, include_activity=False):
    """Resolve `identifier` to a Project Registration exactly the way the PR
    Lookup page does (rndopsapp.rndopsapp.api.lookup_project_direct): match
    against the document name first, then against project_no — a plain Data
    field that never matches the doctype-exists check TRACKED_DOCTYPES relies
    on. On a hit, enrich the status with project_no/title and the real
    workflow_state of every application document linked to this project (via
    the same PR Link Graph the /pr_link_graph page uses), so follow-up
    questions about one specific application type can be answered from actual
    linked documents instead of guessed. Returns None if nothing matches or
    the user can't see the PR."""
    if frappe.db.exists("Project Registration", identifier):
        pr_name = identifier
    else:
        pr_name = frappe.db.get_value("Project Registration", {"project_no": identifier}, "name")
    if not pr_name:
        return None

    status = get_request_status("Project Registration", pr_name, user)
    if not status:
        return None

    try:
        from rndopsapp.rndopsapp.doctype.project_registration.project_registration import (
            get_pr_link_graph,
        )
        graph = get_pr_link_graph(pr_name)
    except Exception:
        graph = None

    if graph and graph.get("status") == "success":
        status["project_no"] = graph["pr"].get("project_no")
        status["project_title"] = graph["pr"].get("project_title")
        status["linked_documents"] = [
            {"doctype": n["doctype"], "name": n["name"], "workflow_state": n["workflow_state"] or None}
            for n in graph["nodes"]
            if n["type"] != "root" and frappe.has_permission(n["doctype"], doc=n["name"], user=user)
        ]

    if include_activity:
        activity = _recent_activity("Project Registration", pr_name, user)
        if activity:
            status["recent_activity"] = activity

    return status


def _find_live_status(message, user, want_activity=False):
    """Best-effort: if the message seems to name a specific document, find
    it (scoped to doctypes the user can actually see) and return its live
    status. Returns None if nothing matches — this is a bonus, not required
    for the chat to function."""
    candidates = _extract_id_candidates(message)
    if not candidates:
        return None

    # Prefer resolving to a Project Registration first — most staff questions
    # ("what is my project registration status", "Project No 2627R-...") are
    # really about the PR, identified by its human-readable project_no rather
    # than its autoname.
    for candidate in candidates:
        try:
            status = _project_registration_status(candidate, user, include_activity=want_activity)
        except Exception:
            status = None
        if status:
            return status

    search_doctypes = _detect_doctype_hints(message) or TRACKED_DOCTYPES

    for docname in candidates:
        for doctype in search_doctypes:
            try:
                status = get_request_status(doctype, docname, user)
            except Exception:
                continue
            if status:
                if want_activity:
                    activity = _recent_activity(doctype, docname, user)
                    if activity:
                        status["recent_activity"] = activity
                return status
    return None


# ---------------------------------------------------------------------------
# Knowledge base — every .md file in this app, auto-discovered, chunked,
# and retrieved with simple keyword matching (no extra dependencies/vector
# DB — good enough for "how does X module work" style questions).
# ---------------------------------------------------------------------------

_KB_CACHE = {"loaded_at": 0, "chunks": []}
_KB_CACHE_TTL_SECONDS = 300


# Extra files outside the app tree to fold into the knowledge base, on top
# of everything _discover_md_files() finds under apps/rndopsapp/. Paths are
# built from the bench root so this stays portable across environments.
EXTRA_KNOWLEDGE_FILES = [
    os.path.join(frappe.utils.get_bench_path(), "ERP_COMPLETE_APPLICATIONS_MANUAL.md"),
]


def _discover_md_files():
    """Every .md file anywhere under this app (apps/rndopsapp/), not just
    the top-level ones — includes per-doctype implementation docs too — plus
    any EXTRA_KNOWLEDGE_FILES that live outside the app tree."""
    app_root = os.path.dirname(frappe.get_app_path("rndopsapp"))
    paths = []
    for dirpath, _dirnames, filenames in os.walk(app_root):
        for fname in filenames:
            if fname.lower().endswith(".md"):
                paths.append(os.path.join(dirpath, fname))

    for extra_path in EXTRA_KNOWLEDGE_FILES:
        if os.path.exists(extra_path) and extra_path not in paths:
            paths.append(extra_path)

    return paths


# Cap on a single chunk's size. Some manuals have very long "## Application"
# sections (Overview through Quick Tips, 15K+ chars) — a single retrieval
# slot that big can dominate the context budget or exceed a small Ollama
# num_ctx window. Cut long chunks down further, on "### " subsection
# boundaries where possible so we don't cut off mid-explanation, and prefer
# whichever piece actually matched the query.
_MAX_CHUNK_CHARS = 3000


def _split_oversized_chunk(source, text):
    if len(text) <= _MAX_CHUNK_CHARS:
        return [{"source": source, "text": text}]

    pieces = re.split(r"\n(?=### )", text)
    if len(pieces) == 1:
        # No subsections to split on — hard-cut with a note, better than a
        # single enormous chunk that crowds out everything else.
        return [{"source": source, "text": text[:_MAX_CHUNK_CHARS] + "\n[...truncated...]"}]

    out = []
    heading = pieces[0].split("\n", 1)[0]  # the "## ..." title, kept as context on each sub-piece
    for piece in pieces:
        piece = piece.strip()
        if not piece:
            continue
        if not piece.startswith("##") and heading:
            piece = f"{heading}\n{piece}"
        out.append({"source": source, "text": piece[:_MAX_CHUNK_CHARS]})
    return out


def _read_knowledge_files():
    bench_path = frappe.utils.get_bench_path()
    app_root = os.path.dirname(frappe.get_app_path("rndopsapp"))
    chunks = []
    for file_path in _discover_md_files():
        try:
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()
        except Exception:
            continue

        # Label relative to whichever root actually contains this file —
        # app-tree docs relative to the app, extra files (e.g. the bench-root
        # manual) relative to the bench, so labels read cleanly either way.
        is_in_app_tree = os.path.commonpath([file_path, app_root]) == app_root
        label = os.path.relpath(file_path, app_root if is_in_app_tree else bench_path)

        # Split on top-level "## " headings only (not "###" and deeper) so
        # each chunk keeps its subsections (Overview, Approval Process, FAQ,
        # etc.) attached to the section title they belong to, instead of
        # scattering them as disconnected fragments with no context.
        sections = re.split(r"\n(?=## )", content)
        for section in sections:
            section = section.strip()
            if section:
                chunks.extend(_split_oversized_chunk(label, section))

    return chunks


def _get_knowledge_chunks():
    now = time.time()
    if now - _KB_CACHE["loaded_at"] > _KB_CACHE_TTL_SECONDS or not _KB_CACHE["chunks"]:
        _KB_CACHE["chunks"] = _read_knowledge_files()
        _KB_CACHE["loaded_at"] = now
    return _KB_CACHE["chunks"]


def _score_chunk(query_words, chunk_text):
    chunk_words = set(re.findall(r"[a-z0-9]+", chunk_text.lower()))
    return len(query_words & chunk_words)


def _retrieve_knowledge(query, top_k=4, max_per_source=2):
    """Best-matching chunks by keyword overlap, capped per source file so one
    long doc that happens to share a lot of vocabulary can't crowd out every
    slot — a couple of chunks from 2-3 different docs is more useful than
    four chunks from a single tangentially-related one."""
    query_words = set(re.findall(r"[a-z0-9]+", query.lower()))
    if not query_words:
        return []

    scored = []
    for chunk in _get_knowledge_chunks():
        score = _score_chunk(query_words, chunk["text"])
        if score > 0:
            scored.append((score, chunk))

    scored.sort(key=lambda x: x[0], reverse=True)

    picked = []
    per_source_count = {}
    for score, chunk in scored:
        source = chunk["source"]
        if per_source_count.get(source, 0) >= max_per_source:
            continue
        picked.append(chunk)
        per_source_count[source] = per_source_count.get(source, 0) + 1
        if len(picked) >= top_k:
            break
    return picked


def _mm_post_async(text):
    """Fire-and-forget Mattermost post. Never blocks the chat response and
    never raises, even if Mattermost is unreachable — this is visibility/
    logging only, not a critical path."""
    def _post():
        try:
            requests.post(
                _MM_URL,
                json={"channel_id": _MM_PRAGATI_CHANNEL, "message": text},
                headers={"Authorization": bearer("mattermost_token") or "", "Content-Type": "application/json"},
                timeout=(2, 3),
            )
        except Exception:
            pass

    threading.Thread(target=_post, daemon=True).start()


def _ollama_config():
    base_url = frappe.conf.get("chatbot_ollama_url") or DEFAULT_OLLAMA_URL
    model = frappe.conf.get("chatbot_ollama_model") or DEFAULT_OLLAMA_MODEL
    think = frappe.conf.get("chatbot_ollama_think")
    think = False if think is None else bool(think)
    return base_url, model, think


def _safe_log_error(title):
    """frappe.log_error can itself raise in unusual contexts — never let a
    logging failure mask or replace the real error being reported."""
    try:
        frappe.log_error(frappe.get_traceback(), title)
    except Exception:
        pass


def _call_ollama(messages):
    """Single blocking call to Ollama — no streaming. Returns the full reply
    text (and thinking text, if the model/config produced any)."""
    base_url, model, think = _ollama_config()
    resp = requests.post(
        f"{base_url}/api/chat",
        json={"model": model, "messages": messages, "stream": False, "think": think},
        timeout=120,
    )
    resp.raise_for_status()
    data = resp.json()
    message = data.get("message", {}) or {}
    return {
        "content": (message.get("content") or "").strip(),
        "thinking": (message.get("thinking") or "").strip(),
    }


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

# ---------------------------------------------------------------------------
# Database questions: the model writes ONE read-only SELECT, it runs through the validated
# read-only runner (db_readonly_api.execute_readonly), and the rows are the answer's ground truth.
# System Manager only - rows can hold salary/bank data. Every query is audit-logged.
# ---------------------------------------------------------------------------

_DB_QUERY_ROLES = {"System Manager"}
_DB_WORDS = re.compile(
    r"\b(how many|count|total|number of|list|show|latest|recent|which|database|query|sql|"
    r"records?|rows?|sum|average|maximum|minimum|top|failed|pending|who is|who are|who's|head of|hod|dean|registrar)\b",
    re.I,
)
_DB_STOPWORDS = {
    "the", "and", "for", "from", "with", "how", "many", "show", "list", "all", "any", "are",
    "was", "were", "have", "has", "that", "this", "what", "which", "who", "when", "give",
    "get", "number", "count", "total", "latest", "recent", "records", "record", "rows", "row",
    "query", "database", "sql", "top", "last", "month", "year", "week", "day", "today",
}
_DB_GENERIC_TOKENS = {"workflow", "state", "status", "application", "applicant", "form", "each", "per", "group",
                      "pending", "approved", "approval", "current", "currently", "name", "date", "type"}
_DB_MAX_TABLES = 6
_DB_MAX_COLUMNS = 60
_DB_ROWS_FOR_MODEL = 30
_DB_CELL_CHARS = 200

_SQL_SYSTEM_PROMPT = """You write ONE MariaDB SELECT statement that answers a question about a \
Frappe/ERPNext database. Rules:
- Use ONLY the tables and columns listed below. Frappe tables are named `tab<DocType>` and must be \
wrapped in backticks. Every table has name, creation, modified, owner; child tables also have \
parent and parenttype.
- Each application/form is its own table with a `workflow_state` column (and docstatus). To count or list \
applications by state, GROUP BY `workflow_state` on that form's table (the one whose description matches). \
Never use `tabWorkflow State`, `tabWorkflow Action` or `tabWorkflow`: they only describe the workflow, \
not the applications. Do not invent table names; the table list below is complete.
- For "how many forms did <person> process" use `tabStaff Activity Log` with the person's full user ID and \
return BOTH `COUNT(DISTINCT doctype_name, document_name)` (forms) and `COUNT(*)` (actions); one form can \
have several actions.
- One statement, no comments, no semicolons, read-only. Add LIMIT 50 unless the query only counts.
- Answer with JSON only: {"sql": "<the SELECT>"}. If the question cannot be answered by querying \
these tables, answer {"sql": null}.
"""


def _db_schema_hint(message, forced=None):
    """Tables whose names match words in the message, with their column names (credential tables and
    sensitive columns left out). Returns (hint_text, table_names)."""
    from rndopsapp.rndopsapp.db_readonly_api import BLOCKED_TERMS, REDACT_COLUMN

    tokens = {t[:-1] if t.endswith("s") else t for t in re.findall(r"[a-z]{3,}", message.lower())}
    tokens -= _DB_STOPWORDS
    if not tokens and not forced:
        return "", []

    # Words that describe every form ("applications in each workflow state") say nothing about WHICH
    # table; matching them pulls in Frappe's own Workflow State/Action tables instead of the form's table.
    tokens -= _DB_GENERIC_TOKENS
    if not tokens and not forced:
        return "", []
    descriptions = {("tab" + k).lower(): v.lower() for k, v in _table_descriptions().items()}

    def stem(t):
        return t[:6]

    scored = []
    for table in frappe.db.sql(
        "select table_name from information_schema.tables where table_schema = database()", pluck=True
    ):
        lowered = table.lower()
        if any(term in lowered for term in BLOCKED_TERMS):
            continue
        score = sum(1 for tok in tokens if tok in lowered)
        if lowered in descriptions:
            # RnD Ops forms: the name counts triple, the recorded purpose counts once, and a stem match
            # ("recruitment" -> "recruit") is enough, so plain-language words find the right form.
            desc = descriptions[lowered]
            score = 3 * score + sum(1 for tok in tokens if stem(tok) in lowered or stem(tok) in desc) + 1
            if not any(stem(tok) in lowered or stem(tok) in desc for tok in tokens):
                score = 0
        if score:
            scored.append((-score, len(table), table))
    tables = [t for _, _, t in sorted(scored)[:_DB_MAX_TABLES]]
    # Tables the planner chose by exact name come first; keyword matches only fill what is left.
    chosen = [t for t in (forced or []) if not any(term in t.lower() for term in BLOCKED_TERMS)]
    tables = (chosen + [t for t in tables if t not in chosen])[:max(_DB_MAX_TABLES, len(chosen))]

    lines = []
    for table in tables:
        cols = frappe.db.sql(
            "select column_name, column_type from information_schema.columns "
            "where table_schema = database() and table_name = %s order by ordinal_position limit %s",
            (table, _DB_MAX_COLUMNS),
        )
        # Select fields list their allowed values, so the model filters on real values
        # (e.g. status IN ('FAILED')) instead of guessing them.
        options = {}
        doctype = table[3:] if table.startswith("tab") else None
        if doctype and frappe.db.exists("DocType", doctype):
            for f in frappe.get_meta(doctype).fields:
                if f.fieldtype == "Select" and f.options:
                    vals = [v.strip() for v in f.options.split("\n") if v.strip()]
                    if vals and len(vals) <= 15:
                        options[f.fieldname] = vals
        shown = []
        for c, t in cols:
            if REDACT_COLUMN.search(c) or "api_secret" in c.lower():
                continue
            shown.append(f"{c} {t}" + (f" (values: {', '.join(options[c])})" if c in options else ""))
        purpose = _table_descriptions().get(table[3:] if table.startswith("tab") else table)
        states = ""
        if doctype:
            wf = frappe.db.get_value("Workflow", {"document_type": doctype, "is_active": 1}, "name")
            if wf:
                names = frappe.get_all("Workflow Document State", filters={"parent": wf}, pluck="state", order_by="idx")
                states = f" [workflow_state values: {', '.join(names)}]"
        lines.append(f"`{table}`" + (f" ({purpose})" if purpose else "") + states + ": " + ", ".join(shown))
    return "\n".join(lines), tables


def _call_ollama_json(messages):
    """One blocking Ollama call that must return a JSON object (format=json). Returns parsed dict."""
    base_url, model, think = _ollama_config()
    model = frappe.conf.get("chatbot_sql_model") or model
    resp = requests.post(
        f"{base_url}/api/chat",
        json={"model": model, "messages": messages, "stream": False, "format": "json", "think": think},
        timeout=120,
    )
    resp.raise_for_status()
    content = ((resp.json().get("message") or {}).get("content") or "").strip()
    return json.loads(content)


def _resolve_user_words(message):
    """Short usernames in the question ('mks', 'pinkyp') -> the full user IDs that user/owner columns
    actually hold ('mks@iitg.ac.in'). Without this the model filters on the bare word and gets 0 rows."""
    found = []
    for tok in dict.fromkeys(re.findall(r"[A-Za-z0-9._-]{3,}", message)):
        if tok.lower() in _DB_STOPWORDS or tok.lower() in _DB_GENERIC_TOKENS:
            continue
        rows = frappe.db.sql(
            "select name, full_name from `tabUser` where name like %s and name <> 'Guest' limit 3",
            (tok.replace("_", "\\_") + "@%",), as_dict=True)
        for r in rows:
            found.append(f"'{tok}' = `{r.name}` ({(r.full_name or '').strip()})")
    return found[:6]


_STATE_COUNT_RE = re.compile(r"\b(how many|count|number of|total|list)\b.*\b(forms?|applications?|requests?|documents?)\b"
                             r"|\b(forms?|applications?|requests?)\b.*\b(in|at|under)\b", re.I)


def _state_count_query(message):
    """'How many forms are in Pending Staff Approval' -> one query over EVERY form whose active workflow
    has that state. Returns (sql, state) or None. Skipped when the message names one form."""
    if not _STATE_COUNT_RE.search(message) or _doctype_notes(message):
        return None
    low = re.sub(r"[_\s]+", " ", message.lower())
    rows = frappe.db.sql(
        "select distinct d.state, w.document_type from `tabWorkflow Document State` d "
        "join `tabWorkflow` w on w.name = d.parent where w.is_active = 1", as_dict=True)
    states = {}
    for r in rows:
        states.setdefault(r.state, []).append(r.document_type)
    best = None
    for st in states:
        norm = re.sub(r"[_\s]+", " ", st.lower()).strip()
        if len(norm) >= 5 and re.search(r"(?<![a-z0-9])" + re.escape(norm) + r"(?![a-z0-9])", low):
            if not best or len(norm) > len(best[0]):
                best = (norm, st)
    if not best:
        return None
    st = best[1]
    parts = []
    for dt in sorted(set(states[st])):
        if frappe.get_meta(dt).has_field("workflow_state") and not frappe.get_meta(dt).issingle:
            parts.append("SELECT %s AS form, COUNT(*) AS forms FROM `tab%s` WHERE workflow_state = %s"
                         % (frappe.db.escape(dt), dt.replace("`", ""), frappe.db.escape(st)))
    if not parts:
        return None
    sql = "SELECT form, forms FROM (" + " UNION ALL ".join(parts) + ") t WHERE forms > 0 ORDER BY forms DESC LIMIT 100"
    return sql, st


_HEAD_Q_RE = re.compile(
    r"\b(?:who(?:\s+is|'s|s|\s+are)|name\s+of|tell\s+me|show|find)\b.*?\b(?:head|hod|hoc|chair\w*|in-?charge)\b"
    r"(?:\s+of\s+(?:the\s+)?(?:department|dept\.?|centre|center|school|cell)?\s*(?:of\s+)?)?\s*(?:of|for|in)?\s*(?:the\s+)?(?:(?:department|dept\.?|centre|center|school|cell)\s+(?:of\s+)?)?"
    r"([A-Za-z][A-Za-z&.,' -]{1,60}?)\s*\??$", re.I)
_HEAD_FILLER = {"the", "of", "dept", "department", "centre", "center", "school", "cell", "and", "for"}


def _dept_head_lookup(message):
    """'Who is the head of the CSE' -> Department_prornd rows whose initials/name/acronym match, with the
    head's user ID and full name. Returns a db_ctx-shaped result or None when this is not that question."""
    if not (_SCHEMA_ROLES & set(frappe.get_roles())):
        return None
    m = _HEAD_Q_RE.search(" ".join((message or "").split()))
    if not m:
        return None
    term = re.sub(r"\s+", " ", m.group(1)).strip(" .,'-").lower()
    words = [w for w in re.findall(r"[a-z]+", term) if w not in _HEAD_FILLER]
    if not words:
        return None
    key = "".join(words) if len(words) > 1 and all(len(w) <= 4 for w in words) else " ".join(words)
    rows = frappe.db.sql("select name, dept_name, dept_initials from `tabDepartment_prornd`", as_dict=True)
    hits = []
    for r in rows:
        name = (r.dept_name or "").lower()
        initials = (r.dept_initials or "").lower()
        acronym = "".join(w[0] for w in re.findall(r"[a-z]+", name) if w not in _HEAD_FILLER)
        compact = key.replace(" ", "")
        if (compact == initials or (len(compact) >= 3 and initials.startswith(compact))
                or (len(compact) >= 3 and acronym.startswith(compact)) or compact == acronym
                or key in name):
            hits.append(r.name)
    if not hits:
        return {"sql": None, "error": None, "columns": [], "rows": [], "row_count": 0, "truncated": False,
                "note": f"No department, centre or school matched '{term}'. Departments are listed in the Department_prornd table "
                        "(department name and initials); try the full name or the initials."}
    from rndopsapp.rndopsapp.db_readonly_api import execute_readonly
    sql = ("SELECT d.dept_name AS department, d.dept_initials AS initials, d.dept_head AS head_user_id, "
           "u.full_name AS head_name FROM `tabDepartment_prornd` d LEFT JOIN `tabUser` u ON u.name = d.dept_head "
           "WHERE d.name IN (" + ", ".join(frappe.db.escape(h) for h in hits[:10]) + ") ORDER BY d.dept_name")
    res = execute_readonly(sql, 20)
    return {"sql": sql, "columns": res["columns"], "rows": [list(r) for r in res["rows"]],
            "row_count": res["row_count"], "truncated": res["truncated"],
            "note": "Department heads come from the Department_prornd table (dept_head). A blank head means none is recorded for that department."}


_PENDING_AT_RE = re.compile(
    r"\b(?:pending|waiting|awaiting|stuck|queue[d]?|lying|open)\b.{0,25}?\b(?:at|with|for|on|in|of|by)\s+(?:the\s+)?"
    r"(staff|hos|dean|head|hod|pi|registrar|director|accounts?|academics?|adornd|dornd)\b"
    r"|\b(staff|hos|dean|registrar|director)\s+(?:queue|inbox|pending)\b", re.I)
_ROLE_STATE_WORD = {"hod": "head", "account": "account", "accounts": "account", "academic": "academic", "academics": "academic"}


def _pending_at_query(message):
    """'forms pending at staff' -> the forms sitting in every active workflow state whose name starts with
    Pending and names that role (Pending Staff Approval, Pending Staff Review...). Oldest first, a few per
    form type. Returns a db_ctx-shaped result, or None when the message is not that question."""
    if not _SCHEMA_ROLES & set(frappe.get_roles()):
        return None
    m = _PENDING_AT_RE.search(message or "")
    if not m or _doctype_notes_by_name(message):
        return None
    role = (m.group(1) or m.group(2)).lower()
    word = _ROLE_STATE_WORD.get(role, role)
    rows = frappe.db.sql(
        "select distinct d.state, w.document_type from `tabWorkflow Document State` d "
        "join `tabWorkflow` w on w.name = d.parent where w.is_active = 1", as_dict=True)
    by_form = {}
    for r in rows:
        low = r.state.lower()
        if low.startswith(("pending", "put back")) and re.search(r"(?<![a-z])" + re.escape(word) + r"(?![a-z])", low) \
                and not low.startswith("put back"):
            by_form.setdefault(r.document_type, []).append(r.state)
    parts, total_parts = [], []
    for dt, states in sorted(by_form.items()):
        meta = frappe.get_meta(dt)
        if not meta.has_field("workflow_state") or meta.issingle:
            continue
        inlist = ", ".join(frappe.db.escape(x) for x in states)
        t = "`tab%s`" % dt.replace("`", "")
        parts.append("(SELECT %s AS form, name, workflow_state, modified FROM %s WHERE workflow_state IN (%s) "
                     "ORDER BY modified LIMIT 4)" % (frappe.db.escape(dt), t, inlist))
        total_parts.append("SELECT COUNT(*) AS n FROM %s WHERE workflow_state IN (%s)" % (t, inlist))
    if not parts:
        return {"sql": None, "columns": [], "rows": [], "row_count": 0, "truncated": False,
                "note": f"No workflow has a 'Pending ... {role} ...' state."}
    from rndopsapp.rndopsapp.db_readonly_api import execute_readonly
    total = sum(int(execute_readonly(q, 1)["rows"][0][0]) for q in total_parts)
    sql = "SELECT form, name, workflow_state, modified FROM (" + " UNION ALL ".join(parts) + ") t ORDER BY form, modified"
    res = execute_readonly(sql, 100)
    return {"sql": sql, "columns": res["columns"], "rows": [list(r) for r in res["rows"]],
            "row_count": res["row_count"], "truncated": res["truncated"],
            "note": f"TOTAL pending at '{role}': {total} forms across "
                    f"{len({r[0] for r in res['rows']})} form types (states: "
                    f"{', '.join(sorted({x for v in by_form.values() for x in v}))}). The table below is only a SAMPLE of "
                    f"{res['row_count']} rows: the 4 oldest per form type. State the total {total}, not the sample size. "
                    "Ask for one form type to see more."}


_PLAN_PROMPT = """You are the planner for Pragati, the assistant of the RnD Ops portal (a Frappe app for IIT Guwahati's \
Research & Development office). Work out what the user really wants BEFORE any query is written.

System map (form/table name: what it holds):
{system_map}

Facts about this system:
- Every form is its own table `tab<Form>`; its current stage is the column workflow_state (and docstatus 0/1/2).
- People are in `tabUser` (name = full email ID, full_name, employee_id); project staff in Project Staff Details; \
departments and their heads in Department_prornd (dept_name, dept_initials, dept_head).
- Money/commit events: Kafka Commit Staging, Salary Staging, Miscellaneous Commit; activity of staff: Staff Activity Log.

Return ONLY JSON: {{"understanding": "<one sentence: what the user wants, in plain words>", \
"kind": "count" | "list" | "lookup" | "explain" | "other", \
"forms": ["<exact names from the map that hold the answer, at most 4>"], \
"needs_data": true | false}}.
Use needs_data=false only for how-to / what-is / greeting questions that need no records. If the question is a \
follow-up, use the earlier messages to resolve what it refers to."""


def _system_map():
    desc = _table_descriptions()
    return "\n".join(f"{n}: {' '.join(t.split()[:14])}" for n, t in sorted(desc.items()))


def _plan_question(message, history=None):
    """Step 1 of answering a data question: restate the question and pick the forms (tables) that hold the
    answer. Returns {"understanding", "kind", "forms" (existing table names), "needs_data"}."""
    earlier = [h.get("content", "")[:300] for h in (history or []) if h.get("role") == "user"][-3:]
    convo = [{"role": "system", "content": _PLAN_PROMPT.format(system_map=_system_map())}]
    if earlier:
        convo.append({"role": "system", "content": "Earlier user messages (oldest first):\n- " + "\n- ".join(earlier)})
    convo.append({"role": "user", "content": message})
    plan = _call_ollama_json(convo) or {}
    known = {k.lower(): k for k in _table_descriptions()}
    forms = []
    for f in plan.get("forms") or []:
        real = known.get(str(f).strip().lower())
        if real and "tab" + real not in forms:
            forms.append("tab" + real)
    return {"understanding": str(plan.get("understanding") or "")[:300], "kind": plan.get("kind") or "other",
            "forms": forms[:4], "needs_data": plan.get("needs_data") is not False}


_REVIEW_PROMPT = """You review a MariaDB SELECT before it runs. The user wants: {understanding}
Original question: {question}

Check, one by one, and fix the query if any check fails:
1. Every condition in the question appears as a filter: a status such as failed/pending/approved (use the exact \
values listed in the table description, e.g. status = 'FAILED' or workflow_state = 'Approved'), a date or month, a \
person (full user ID), a project, a form type.
2. "How many forms/applications" counts distinct forms: COUNT(DISTINCT doctype_name, document_name) on Staff Activity \
Log; report actions (COUNT(*)) next to it.
3. Only columns and values that exist in the tables below are used; ORDER BY/LIMIT match "latest", "top N", "oldest".
Tables:
{schema}

Query: {sql}
Return ONLY JSON: {{"ok": true|false, "problem": "<what was missing, or empty>", "sql": "<the corrected SELECT, or the same query if ok>"}}"""


def _review_sql(plan, question, schema, sql):
    """One extra pass: does the query really apply every condition of the question? Returns the (possibly
    corrected) SQL. Any failure keeps the original query."""
    try:
        out = _call_ollama_json([{"role": "system", "content": _REVIEW_PROMPT.format(
            understanding=plan.get("understanding") or question, question=question, schema=schema, sql=sql)},
            {"role": "user", "content": "Review it."}]) or {}
        fixed = str(out.get("sql") or "").strip()
        return fixed if fixed and out.get("ok") is False else sql
    except Exception:
        return sql


def _database_context_for(message, history=None):
    """If this looks like a data question from a System Manager, let the model write one SELECT,
    run it read-only and return {"sql", "columns", "rows", "row_count", "truncated"} (rows capped
    for the model), or {"sql", "error"} if it could not be run, or None when not applicable."""
    if not _DB_QUERY_ROLES & set(frappe.get_roles(frappe.session.user)):
        return None
    if len(message.strip()) < 12 and not _DB_WORDS.search(message):
        return None

    from rndopsapp.rndopsapp.db_readonly_api import execute_readonly

    try:
        by_state = _state_count_query(message)
    except Exception:
        by_state = None
    if by_state:
        sql, st = by_state
        try:
            res = execute_readonly(sql, 100)
            return {"sql": sql, "columns": res["columns"], "rows": [list(r) for r in res["rows"]],
                    "row_count": res["row_count"], "truncated": res["truncated"],
                    "note": f"Forms currently in the workflow state '{st}', counted across every form that has that state."}
        except Exception as e:
            return {"sql": sql, "error": str(e)}

    # Understand first: what is being asked, and which forms/tables hold the answer.
    try:
        plan = _plan_question(message, history)
    except Exception:
        _safe_log_error("chatbot_assistant: planning failed")
        plan = {"understanding": "", "kind": "other", "forms": [], "needs_data": _DB_WORDS.search(message) is not None}
    if not plan["needs_data"] and not _DB_WORDS.search(message):
        return None

    schema, tables = _db_schema_hint(message, forced=plan["forms"])
    if not tables:
        return None

    try:
        people = _resolve_user_words(message)
    except Exception:
        people = []
    convo = [
        {"role": "system", "content": f"{_SQL_SYSTEM_PROMPT}\nWhat the user wants: {plan['understanding']}\nTables:\n{schema}" + (
            "\nPeople named in the question: user/owner columns hold the FULL user ID, so filter on it, never on "
            "the bare word: " + "; ".join(people) if people else "")},
        {"role": "user", "content": message},
    ]
    sql, error, first_empty = None, None, None
    for _attempt in range(2):  # one retry, feeding the database error back
        sql = (_call_ollama_json(convo) or {}).get("sql")
        if not sql:
            return None  # the model says this is not a data question
        if _attempt == 0:
            sql = _review_sql(plan, message, schema, sql)
        try:
            result = execute_readonly(sql, limit=_DB_ROWS_FOR_MODEL)
        except Exception as e:
            error = str(e)[:300]
            convo += [
                {"role": "assistant", "content": json.dumps({"sql": sql})},
                {"role": "user", "content": f"That query failed: {error}\nReturn a corrected {{\"sql\": ...}}."},
            ]
            continue
        if not result["rows"] and _attempt == 0:
            # Zero rows is often a wrong table or filter value, not a true answer: check once.
            convo += [
                {"role": "assistant", "content": json.dumps({"sql": sql})},
                {"role": "user", "content": "That returned no rows. Re-check the table choice, the exact workflow_state / "
                 "status values listed above, and that people are filtered by full user ID. If the answer really is "
                 "none, return the same query unchanged. Return {\"sql\": ...}."},
            ]
            first_empty = (sql, result)
            continue
        rows = [
            [(c[:_DB_CELL_CHARS] + "…") if isinstance(c, str) and len(c) > _DB_CELL_CHARS else c for c in row]
            for row in result["rows"]
        ]
        return {
            "sql": sql, "columns": result["columns"], "rows": rows,
            "row_count": result["row_count"], "truncated": result["truncated"],
            "understanding": plan["understanding"],
        }
    if first_empty and not error:
        sql, result = first_empty
        return {"sql": sql, "columns": result["columns"], "rows": [], "row_count": 0, "truncated": False,
                "understanding": plan["understanding"]}
    return {"sql": sql, "error": error, "understanding": plan["understanding"]}


_SALARY_DIAGNOSIS_ROLES = {"System Manager", "staff, RnD"}  # same audience as get_salary_history
_SALARY_WORDS = ("salary", "payroll", "payment", "paid", "pay ", "stipend", "commit")


def _salary_diagnosis_for(message, history=None):
    """Run the read-only salary diagnosis when the message names a project-staff employee ID
    and is about salary/payment. Month comes from the message ("november", "2026-11"), else the
    earlier turns, else none. Only for System Manager / staff, RnD; None otherwise."""
    if not _SALARY_DIAGNOSIS_ROLES & set(frappe.get_roles(frappe.session.user)):
        return None
    prior = " ".join(h.get("content", "") for h in (history or []) if h.get("role") == "user")
    if not any(w in f"{message} {prior} ".lower() for w in _SALARY_WORDS):
        return None

    emp_id = None
    for text in (message, prior):
        for cand in _extract_id_candidates(text or ""):
            if frappe.db.exists("Project Staff Details", {"ps_emp_id": cand}):
                emp_id = cand
                break
        if emp_id:
            break
    if not emp_id:
        return None

    import calendar

    month = year = None
    for text in (message, prior):
        lower = (text or "").lower()
        m = re.search(r"\b(20\d\d)[-/_ ](0?[1-9]|1[0-2])\b", lower)
        if m:
            year, month = m.group(1), calendar.month_name[int(m.group(2))].lower()
        else:
            for i in range(1, 13):
                if re.search(rf"\b{calendar.month_name[i].lower()}\b", lower):
                    month = calendar.month_name[i].lower()
                    break
            y = re.search(r"\b(20\d\d)\b", lower)
            year = y.group(1) if y else None
        if month:
            break

    yyyy_month = f"{year or frappe.utils.getdate().year}_{month}" if month else None
    from rndopsapp.rndopsapp.salary_diagnosis import diagnose_salary

    return diagnose_salary(emp_id, yyyy_month)


_USER_SEARCH_ROLES = {"System Manager", "staff, RnD"}
_USER_SEARCH_RE = re.compile(
    r"\b(?:search|find|look\s*up|lookup|who\s+is|show|get)\b.*?\b(?:user|users|staff|employee|person)\b"
    r"\s*(?:named|called|id|name|with|:)?\s*(.+)$",
    re.I,
)
_WHO_IS_RE = re.compile(r"^who(?:\s+is|'s|s)\s+(?:(?:mr|ms|mrs|dr|prof)\.?\s+)?([A-Za-z][\w.@-]*(?:\s+[A-Za-z][\w.-]*){0,2})\s*\?*$", re.I)
_WHO_IS_NOT_A_NAME = {"the", "a", "an", "my", "our", "your", "this", "that", "there", "responsible", "pragati", "he", "she", "they", "it", "i"}
_USER_SEARCH_JUNK = {"details", "detail", "list", "info", "information", "all", "me", "please", "data", ""}


def _user_search_term(message):
    """The name/ID being searched for in a message like "search user mky", else None."""
    text = " ".join((message or "").split())
    if len(text) > 120 or any(w in text.lower() for w in _SALARY_WORDS):
        return None
    m = _USER_SEARCH_RE.search(text)
    if not m:
        # "who is sangita" / "who's Dr Sarma": a bare person name, no "user"/"staff" word needed
        m = _WHO_IS_RE.match(text)
        if not m or m.group(1).split()[0].lower() in _WHO_IS_NOT_A_NAME:
            return None
    term = m.group(1).strip().strip("\"'`?.!,;:").strip()
    term = re.sub(r"^(?:named|called|id|name|is|for)\s+", "", term, flags=re.I).strip("\"'`?.!,;: ")
    if len(term) < 2 or len(term.split()) > 4 or term.lower() in _USER_SEARCH_JUNK:
        return None
    return term


_USER_FOLLOWUP_RE = re.compile(r"^(?:and\s+)?(?:(?:what|how)\s+about\s+)?(.+?)\s*\??$", re.I)


def _user_search_followup_term(message, history):
    """"what about okjimmy" / "and okjimmy?" straight after a user search means: search for that
    one too. Only when the previous user turn was itself a user search."""
    text = " ".join((message or "").split())
    if not re.match(r"^(?:and\s+|(?:what|how)\s+about\s+)", text, re.I):
        return None
    prior_turns = [h.get("content", "") for h in (history or []) if h.get("role") == "user"]
    if not prior_turns or not _user_search_term(prior_turns[-1]):
        return None
    m = _USER_FOLLOWUP_RE.match(text)
    term = re.sub(r"^(?:and\s+)?(?:(?:what|how)\s+about\s+)?", "", text, flags=re.I).strip("\"'`?.!,;: ")
    term = re.sub(r"^(?:user|users|staff|employee)\s+", "", term, flags=re.I).strip("\"'`?.!,;: ")
    if len(term) < 2 or len(term.split()) > 4 or term.lower() in _USER_SEARCH_JUNK:
        return None
    return term


_EMPID_ASK_RE = re.compile(r"\b(?:emp(?:loyee)?\.?\s*(?:id|number|code)s?|ps_emp_id)\b", re.I)


def _user_search_terms(message, history=None):
    """Names/IDs to look up for this message: the one it names, else (for "what are their emp id")
    the ones searched earlier in the conversation."""
    term = _user_search_term(message) or _user_search_followup_term(message, history)
    if term:
        return [term]
    text = " ".join((message or "").split())
    if _EMPID_ASK_RE.search(text) and len(text) <= 120 and not any(w in text.lower() for w in _SALARY_WORDS):
        prior = [h.get("content", "") for h in (history or []) if h.get("role") == "user"]
        terms = []
        for i, earlier in enumerate(prior):
            t = _user_search_term(earlier) or _user_search_followup_term(
                earlier, [{"role": "user", "content": x} for x in prior[:i]]
            )
            if t and t not in terms:
                terms.append(t)
        return terms[-3:]
    return []


def _user_search_for(message, history=None):
    """Look up login accounts and project-staff records matching the name/ID in a "search user X"
    message (or in earlier searches, for "what are their emp id"). Read-only; names, IDs, roles and
    designations only - never contact details, credentials or salary. System Manager / staff, RnD
    only. None when the message is not a user search."""
    if not _USER_SEARCH_ROLES & set(frappe.get_roles(frappe.session.user)):
        return None
    terms = _user_search_terms(message, history)
    if not terms:
        return None

    users, staff = {}, {}
    for term in terms:
        like = "%" + term.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"
        for u in frappe.db.sql(
            """select name, full_name, employee_id, enabled, user_type, last_login from `tabUser`
               where name not in ('Guest') and (name like %s or full_name like %s or username like %s
                     or first_name like %s or last_name like %s or employee_id like %s)
               order by enabled desc, name limit 15""",
            (like,) * 6, as_dict=True,
        ):
            users.setdefault(u["name"], u)
        for r in frappe.db.sql(
            """select ps_emp_id, concat_ws(' ', ps_first_name, ps_middle_name, ps_last_name) as full_name,
                      ps_designation, ps_department, project_no, workflow_state
               from `tabProject Staff Details`
               where ps_emp_id like %s or concat_ws(' ', ps_first_name, ps_middle_name, ps_last_name) like %s
               order by ps_emp_id limit 15""",
            (like, like), as_dict=True,
        ):
            staff.setdefault(r["ps_emp_id"], r)

    # staff records belonging to the matched logins (by employee ID), even if the name differs
    ids = [u["employee_id"] for u in users.values() if u.get("employee_id")]
    if ids:
        for r in frappe.db.sql(
            """select ps_emp_id, concat_ws(' ', ps_first_name, ps_middle_name, ps_last_name) as full_name,
                      ps_designation, ps_department, project_no, workflow_state
               from `tabProject Staff Details` where ps_emp_id in %(ids)s""",
            {"ids": tuple(ids)}, as_dict=True,
        ):
            staff.setdefault(r["ps_emp_id"], r)

    roles = {}
    if users:
        for parent, role in frappe.db.sql(
            "select parent, role from `tabHas Role` where parenttype = 'User' and parent in %(names)s order by role",
            {"names": list(users)},
        ):
            roles.setdefault(parent, []).append(role)
    return {
        "term": ", ".join(terms),
        "users": [
            {"user": u["name"], "full_name": u["full_name"], "employee_id": u["employee_id"],
             "enabled": u["enabled"], "user_type": u["user_type"],
             "last_login": str(u["last_login"])[:19] if u["last_login"] else None,
             "roles": (roles.get(u["name"]) or [])[:8]}
            for u in list(users.values())[:30]
        ],
        "project_staff": [
            {"employee_id": r["ps_emp_id"], "name": r["full_name"], "designation": r["ps_designation"],
             "department": r["ps_department"], "project_no": r["project_no"], "state": r["workflow_state"]}
            for r in list(staff.values())[:30]
        ],
    }


_APP_MODULES = ("Rndopsapp", "projectRegistration", "users_rndops", "Assign Utilities")
_APP_SKIP_FIELDTYPES = {
    "Section Break", "Column Break", "Tab Break", "HTML", "Button", "Heading", "Fold", "Image",
    "Signature", "Barcode", "Geolocation", "Password", "Table", "Table MultiSelect",
}
_APP_SYSTEM_FIELDS = {"name", "owner", "creation", "modified", "modified_by", "docstatus", "idx", "parent",
                      "parentfield", "parenttype", "doctype", "amended_from", "_user_tags", "_comments",
                      "_assign", "_liked_by"}
_APP_MAX_ROWS = 15
_APP_ROLES_FOR_KAFKA = {"System Manager", "staff, RnD"}


def _app_doctypes(preferred):
    """DocTypes a message's ID could belong to: the ones named in the message, the chatbot's tracked
    types, then every other document type of this app."""
    rows = frappe.db.sql(
        "select name from tabDocType where istable = 0 and issingle = 0 and module in %(m)s order by name",
        {"m": _APP_MODULES}, pluck=True,
    )
    seen, out = set(), []
    for dt in list(preferred) + TRACKED_DOCTYPES + ["Miscellaneous Commit"] + rows:
        if dt not in seen:
            seen.add(dt)
            out.append(dt)
    return out


def _app_cell(value, fieldtype=None, fieldname=""):
    """A field value made safe and short for display: redacted if sensitive, HTML stripped, attachments
    shown by file name only."""
    from rndopsapp.rndopsapp.db_readonly_api import REDACT_COLUMN
    if value in (None, "", [], 0, 0.0) and fieldtype not in ("Check",):
        return None
    if REDACT_COLUMN.search(fieldname or ""):
        return "***"
    if fieldtype in ("Attach", "Attach Image"):
        return str(value).rsplit("/", 1)[-1]
    if fieldtype == "Check":
        return "yes" if value else "no"
    text = frappe.utils.strip_html(str(value)) if fieldtype in ("Text Editor", "HTML Editor", "Small Text", "Text") else str(value)
    text = " ".join(text.split())
    return text if len(text) <= 400 else text[:399] + "…"


_LINK_LABEL_FIELDS = ("department_name", "full_name", "employee_name", "title", "project_title", "designation_name")
_link_label_cache = {}


def _link_label(doctype, value):
    """Human name for a Link value ("gu12bngg1u" -> "Manpower"), or None when the target has none."""
    key = (doctype, value)
    if key not in _link_label_cache:
        label = None
        try:
            meta = frappe.get_meta(doctype)
            for fn in [meta.title_field] + list(_LINK_LABEL_FIELDS):
                if fn and meta.has_field(fn):
                    label = frappe.db.get_value(doctype, value, fn)
                    break
        except Exception:
            label = None
        _link_label_cache[key] = label if label and label != value else None
    return _link_label_cache[key]


def _link_display(df, value):
    text = _app_cell(value, df.fieldtype, df.fieldname)
    if text and df.fieldtype == "Link" and df.options:
        label = _link_label(df.options, value)
        if label:
            return f"{label} ({value})"
    return text


_APP_FOLLOWUP_RE = re.compile(
    r"\b(commit|commits|commitment|details?|everything|more|status|fields?|activity|history|payment|approver|"
    r"stuck|who|when|it|this|that|same|form|application|document|amount|items?)\b", re.I)


def _commit_flow(doctype, doc, staged_now):
    """When this kind of application stages and publishes its commit, learned from the 40 most recent
    staged commits: the workflow state the application was in at that moment (from its Workflow
    comments) and the trigger_state in the staged payload."""
    rows = frappe.db.sql(
        "select reference_name, creation, payload from `tabKafka Commit Staging` where reference_doctype = %s "
        "order by creation desc limit 40", (doctype,), as_dict=True,
    )
    flow = {"this_type_creates_commits": bool(rows), "staged_during_state": None, "published_when_state": None,
            "staged_for_this_application": staged_now, "current_state": doc.get("workflow_state")}
    if not rows:
        return flow
    wf = frappe.db.get_value("Workflow", {"document_type": doctype, "is_active": 1}, "name")
    valid = set(frappe.get_all("Workflow Document State", filters={"parent": wf}, pluck="state")) if wf else set()
    during, trig = {}, {}
    for r in rows:
        try:
            t = (json.loads(r.payload or "{}") or {}).get("trigger_state")
        except Exception:
            t = None
        if t:
            trig[t] = trig.get(t, 0) + 1
        states = [c[1] for c in frappe.db.sql(
            "select creation, content from `tabComment` where reference_doctype = %s and reference_name = %s "
            "and comment_type = 'Workflow' and creation <= %s order by creation", (doctype, r.reference_name, r.creation))]
        states = [x for x in states if x in valid]
        if states:
            during[states[-1]] = during.get(states[-1], 0) + 1
    flow["staged_during_state"] = max(during, key=during.get) if during else None
    flow["published_when_state"] = max(trig, key=trig.get) if trig else None
    return flow


def _application_lookup(message, history=None):
    """Everything known about the application the message names by ID, if the user may read it:
    fields, child tables, project, parent form, activity, and (System Manager / staff, RnD only) the
    commit staging and Kafka records. Returns None when no ID matches a readable document."""
    def find(cands, hints):
        for cand in cands:  # a project number resolves to its Project Registration
            pr = frappe.db.get_value("Project Registration", {"project_no": cand}, "name")
            if pr and frappe.has_permission("Project Registration", "read", doc=pr):
                return "Project Registration", pr
        if cands:
            for dt in _app_doctypes(hints):
                try:
                    found = frappe.db.get_value(dt, {"name": ["in", cands]}, "name")
                except Exception:
                    continue
                if found and frappe.has_permission(dt, "read", doc=found):
                    return dt, found
        return None, None

    cands = _extract_id_candidates(message)[:4]
    doctype, name = find(cands, _detect_doctype_hints(message))
    if not name and not cands and history and len(message) <= 100 and _APP_FOLLOWUP_RE.search(message):
        # "commit details" / "who has it now" with no ID: the application from the latest earlier turn naming one
        for earlier in reversed([h.get("content", "") for h in history if h.get("role") == "user"][-4:]):
            earlier_cands = _extract_id_candidates(earlier)[:4]
            if earlier_cands:
                doctype, name = find(earlier_cands, _detect_doctype_hints(earlier))
                if name:
                    break
    if not name:
        return None

    doc = frappe.get_doc(doctype, name)
    meta = frappe.get_meta(doctype)
    fields, tables, seen_fields = [], [], set()
    for df in meta.fields:
        if df.fieldtype == "Table":
            rows = doc.get(df.fieldname) or []
            if not rows:
                continue
            cmeta = frappe.get_meta(df.options)
            cols = [c for c in cmeta.fields if c.fieldtype not in _APP_SKIP_FIELDTYPES]
            shown = []
            for r in rows[:_APP_MAX_ROWS]:
                cells = {c.label or c.fieldname: _link_display(c, r.get(c.fieldname)) for c in cols}
                shown.append({k: v for k, v in cells.items() if v is not None})
            heads = []
            for row in shown:
                for k in row:
                    if k not in heads:
                        heads.append(k)
            tables.append({"label": df.label or df.fieldname, "total_rows": len(rows), "columns": heads[:10],
                           "rows": [[row.get(h) for h in heads[:10]] for row in shown]})
        elif (df.fieldtype not in _APP_SKIP_FIELDTYPES and df.fieldname not in _APP_SYSTEM_FIELDS
              and df.fieldname != "workflow_state" and df.fieldname not in seen_fields):
            seen_fields.add(df.fieldname)
            v = _link_display(df, doc.get(df.fieldname))
            if v is not None:
                fields.append({"label": df.label or df.fieldname, "fieldname": df.fieldname, "value": v})

    values = {f["fieldname"]: f["value"] for f in fields}
    out = {
        "doctype": doctype, "name": name,
        "workflow_state": doc.get("workflow_state"), "docstatus": doc.docstatus,
        "created_by": doc.owner, "created_on": str(doc.creation)[:19], "modified_on": str(doc.modified)[:19],
        "fields": fields, "tables": tables,
    }

    # project this application belongs to
    for df in meta.fields:
        if df.fieldtype == "Link" and df.options == "Project Registration" and doc.get(df.fieldname):
            out["project"] = frappe.db.get_value(
                "Project Registration", doc.get(df.fieldname), ["name", "project_no", "project_title"], as_dict=True
            )
            break
    if doctype == "Project Registration":
        out["project"] = {"name": name, "project_no": doc.get("project_no"), "project_title": doc.get("project_title")}

    # parent form: the application number this record says it was raised against
    la = (doc.get("linked_application") or "").strip() if meta.has_field("linked_application") else ""
    if la:
        exists_as = None
        for dt in TRACKED_DOCTYPES:
            try:
                if frappe.db.exists(dt, la):
                    exists_as = dt
                    break
            except Exception:
                continue
        out["parent_form"] = {"linked_application_number": la, "exists_as": exists_as}

    out["activity"] = [
        {"time": str(e.get("timestamp") or e.get("creation") or "")[:19], "who": e.get("user"),
         "what": " ".join(str(e.get("label") or e.get("type") or "").split())[:160]}
        for e in _recent_activity(doctype, name, frappe.session.user, limit=10)
    ]

    if _APP_ROLES_FOR_KAFKA & set(frappe.get_roles(frappe.session.user)):
        staging = []
        for r in frappe.get_all("Kafka Commit Staging", filters={"reference_name": name},
                                fields=["name", "status", "creation", "payload", "error_message"], order_by="creation", limit=10):
            try:
                pl = json.loads(r.payload) if r.payload else {}
            except Exception:
                pl = {}
            head = pl.get("budget_head")
            staging.append({
                "name": r.name, "status": r.status, "created": str(r.creation)[:19],
                "amount": pl.get("commit_amount", pl.get("commitAmount")),
                "trigger": pl.get("trigger_state"),
                "budget_head": (f"{_link_label('Budget Head', head)} ({head})" if head and _link_label("Budget Head", head) else head),
                "project": pl.get("project_name"), "particular": pl.get("commit_particular"),
                "bmr": pl.get("bmr"), "bill_amount": pl.get("bill_amount"),
                "ref": pl.get("ref_details", pl.get("refDetails")), "module_id": pl.get("moduleId"),
                "frap_app_id": pl.get("frap_app_id"),
                "error": (" ".join(str(r.error_message).split())[:300] if r.error_message else None),
            })
        out["commit_staging"] = staging
        out["kafka_published"] = [
            {"topic": r.topic, "event": r.event_type, "status": r.status, "at": str(r.creation)[:19]}
            for r in frappe.get_all("Kafka Publish Data Log", filters={"reference_name": name},
                                    fields=["topic", "event_type", "status", "creation"], order_by="creation desc", limit=10)
        ]
        # Does this kind of application create commits at all, and when? Answered from the data: the
        # workflow state each recent application was in when its commit was staged, and the state that
        # publishes it (trigger_state).
        out["commit_flow"] = _commit_flow(doctype, doc, len(staging))
        out["kafka_dlq"] = [
            {"topic": r.source_topic, "reverted": bool(r.reverted), "at": str(r.creation)[:19]}
            for r in frappe.get_all("Kafka Event DLQ Log", filters={"reference_name": name},
                                    fields=["source_topic", "reverted", "creation"], order_by="creation desc", limit=5)
        ]
        if doctype == "Miscellaneous Commit":
            out["funds_staff"] = frappe.get_all("Project Staff Details", filters={"scr_id": name}, pluck="ps_emp_id")
    return out


def _app_model_view(app, max_fields=24):
    """A compact copy for the model (the user gets the full tables separately)."""
    view = {k: app.get(k) for k in ("doctype", "name", "workflow_state", "docstatus", "created_by", "created_on",
                                    "project", "parent_form", "funds_staff")}
    view["fields"] = {f["label"]: f["value"][:120] for f in app["fields"][:max_fields]}
    view["child_tables"] = {t["label"]: t["total_rows"] for t in app["tables"]}
    if "commit_flow" in app:
        view["commit_flow"] = app["commit_flow"]
    for key in ("commit_staging", "kafka_published", "kafka_dlq", "activity"):
        if key in app:
            view[key] = app[key][:5]
    return {k: v for k, v in view.items() if v not in (None, [], {})}


def _table_descriptions():
    """DocType name -> one-line purpose, from rndopsapp/table_descriptions.json (hand-written)."""
    try:
        with open(os.path.join(frappe.get_app_path("rndopsapp", "rndopsapp"), "table_descriptions.json"), encoding="utf-8") as fh:
            return json.load(fh)
    except Exception:
        return {}


# Process questions whose answer is a recorded fact, not something to guess. Source: docs/general/budget-head-correction.md
_TOPIC_FACTS = [
    (re.compile(r"(wrong|incorrect|mistak|change|correct|replace|different).{0,40}(budget|account)\s*head"
                r"|(budget|account)\s*head.{0,40}(wrong|incorrect|mistak|change|correct|replace)", re.I),
     "Fixing a wrong budget head after sanction: raise an 'Acc Head to Head Fund Transfer' (H2H) on the project, "
     "from the wrong head to the correct head. It goes through approval and is then published to the Accounts "
     "ledger (a failed publish can be retried). The approval chain is: the applicant submits, then Pending Staff Approval (staff, RnD), "
     "Pending HoS Approval, Pending Dean Approval, then Approved. Only the source head's remaining balance after commitments can "
     "move (read live from the Accounts ledger), and the receiving head must have an approved sanction on the "
     "project and cannot exceed what it was sanctioned. It does NOT re-tag transactions already booked: commits "
     "and payments already made stay on the old head, and correcting those needs the Accounts team (how they re-charge "
     "booked entries happens in the Accounts Portal and is not known here, so do not describe it). So the fix has two parts: "
     "H2H for the unspent balance, and a request to Accounts for what is already booked; H2H is still useful when "
     "transactions already exist. A submitted "
     "sanction is not edited in place, and raising a new Direct Purchase is not the correction route. Overhead "
     "projects have a single head, so no transfer applies."),
]


def _doctype_notes(message):
    found = _doctype_notes_by_name(message)
    for pattern, fact in _TOPIC_FACTS:
        if pattern.search(message):
            found = [("Process", fact)] + found
    return found[:4]


def _doctype_notes_by_name(message):
    """Descriptions of DocTypes the message names (e.g. 'how salary draft works'), so the model
    answers from the recorded purpose instead of guessing. Max 3, longest names first."""
    low = re.sub(r"[_\s]+", " ", message.lower())
    found = []
    for name, text in sorted(_table_descriptions().items(), key=lambda kv: -len(kv[0])):
        norm = re.sub(r"[_\s]+", " ", name.lower()).strip()
        if len(norm) >= 6 and re.search(r"(?<![a-z0-9])" + re.escape(norm) + r"(?![a-z0-9])", low) \
                and not any(norm in re.sub(r"[_\s]+", " ", f[0].lower()) for f in found):
            found.append((name, text))
        if len(found) >= 3:
            break
    return found


_SCHEMA_RE = re.compile(r"\b(tables?|doctypes?|fields?|columns?|schema)\b", re.I)
_SCHEMA_ROLES = {"System Manager", "staff, RnD"}
_SCHEMA_GENERIC = {"table", "tables", "doctype", "doctypes", "field", "fields", "column", "columns", "schema",
                   "name", "names", "list", "show", "tell", "give", "all", "the", "what", "which", "are", "there",
                   "about", "have", "has", "does", "for", "and", "database", "data", "application", "applications",
                   "with", "from", "this", "that", "its", "their", "any", "can", "you", "please", "me", "of", "in", "is"}


def _schema_lookup(message):
    """'Which tables exist / what fields does X have' answered from live DocType metadata."""
    if not (_SCHEMA_ROLES & set(frappe.get_roles())) or not _SCHEMA_RE.search(message):
        return None
    low = re.sub(r"[_\s]+", " ", message.lower())
    low = low.replace("tab ", " ")
    names = frappe.get_all("DocType", fields=["name", "module", "istable", "issingle"])
    hit = []
    for d in sorted(names, key=lambda d: -len(d.name)):
        norm = re.sub(r"[_\s]+", " ", d.name.lower())
        if len(norm) < 4 and norm != low.strip():
            continue
        if re.search(r"(?<![a-z0-9])" + re.escape(norm) + r"(?![a-z0-9])", low) and not any(norm in h[0] for h in hit):
            hit.append((norm, d))
        if len(hit) >= 3:
            break
    if hit:
        out = []
        for _, d in hit:
            meta = frappe.get_meta(d.name)
            fields = [{"fieldname": f.fieldname, "label": f.label, "type": f.fieldtype,
                       "options": (f.options or "").replace("\n", ", ")[:80], "required": bool(f.reqd)}
                      for f in meta.fields if f.fieldtype not in ("Section Break", "Column Break", "Tab Break")]
            out.append({"doctype": d.name, "table": f"tab{d.name}", "module": d.module,
                        "description": _table_descriptions().get(d.name, ""),
                        "child_table": bool(d.istable), "single": bool(d.issingle), "fields": fields})
        return {"mode": "fields", "doctypes": out}

    words = [w for w in re.findall(r"[a-z]{3,}", low) if w not in _SCHEMA_GENERIC]
    words = [w[:-1] if w.endswith("s") and len(w) > 4 else w for w in words]
    app_mods = frappe.get_all("Module Def", filters={"app_name": "rndopsapp"}, pluck="name")
    pool = [d for d in names if d.module in app_mods]
    if words:
        pool = [d for d in names if any(w in d.name.lower() for w in words)]
    groups = {}
    for d in sorted(pool, key=lambda d: d.name.lower()):
        groups.setdefault(d.module, []).append(
            (d.name + (" (child)" if d.istable else ""), _table_descriptions().get(d.name, "")))
    total = frappe.db.sql("select count(*) from information_schema.tables where table_schema = database()")[0][0]
    return {"mode": "list", "filter": words, "count": len(pool), "total_tables": total, "modules": groups}


def _prepare_chat(message, history, user):
    """Everything that touches Frappe/the database before the model is called: parse history,
    live status, salary diagnosis, database query, knowledge retrieval. Returns a dict with the
    final `messages` plus the pieces the callers need. Shared by chat() and chat_stream()."""
    if isinstance(history, str):
        try:
            history = json.loads(history)
        except Exception:
            history = []
    history = history or []

    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    try:
        want_activity = _wants_activity(message)
        live_status = _find_live_status(message, user, want_activity=want_activity)
        if not live_status and history:
            # Follow-up question (e.g. "what's next?") with no ID of its own —
            # re-check the earlier turns in this conversation for a document
            # that was already named, so status stays fresh/live rather than
            # relying on whatever the previous reply happened to say in text.
            # want_activity still reflects the CURRENT message's intent, not
            # the prior text used only to re-find which document is meant.
            prior_user_text = " ".join(
                h.get("content", "") for h in history if h.get("role") == "user"
            )
            if prior_user_text:
                live_status = _find_live_status(prior_user_text, user, want_activity=want_activity)
    except Exception:
        live_status = None
    if live_status:
        messages.append({
            "role": "system",
            "content": f"Live status for the document mentioned:\n{json.dumps(live_status)}",
        })

    try:
        salary_diag = _salary_diagnosis_for(message, history)
    except Exception:
        _safe_log_error("chatbot_assistant: salary diagnosis failed")
        salary_diag = None
    if salary_diag:
        messages.append({
            "role": "system",
            "content": f"Salary diagnosis for the employee and month mentioned:\n{json.dumps(salary_diag, default=str)}",
        })

    commit_doc = None
    if not salary_diag:
        try:
            commit_doc = _application_lookup(message, history)
        except Exception:
            _safe_log_error("chatbot_assistant: application lookup failed")
            commit_doc = None
    if commit_doc:
        messages.append({
            "role": "system",
            "content": f"Application record found for the ID mentioned:\n{json.dumps(_app_model_view(commit_doc), default=str)}",
        })

    schema = None
    if not salary_diag and not commit_doc:
        try:
            schema = _schema_lookup(message)
        except Exception:
            _safe_log_error("chatbot_assistant: schema lookup failed")
            schema = None
    if schema:
        view = (schema if schema["mode"] == "list" else
                {"mode": "fields", "doctypes": [{"doctype": d["doctype"], "table": d["table"], "purpose": d["description"],
                                                   "fields": [f["fieldname"] for f in d["fields"]]}
                                                  for d in schema["doctypes"]]})
        view = {k: v for k, v in view.items() if k != "modules"} | ({"doctypes": [n for v in schema["modules"].values() for n, _ in v][:40]} if schema["mode"] == "list" else {})
        messages.append({"role": "system", "content": "Schema lookup result (the full lists are shown to the user "
                         "below your answer. Answer in at most 2 sentences using ONLY the names given here; never invent fields):\n" + json.dumps(view)})

    user_search = None
    if not salary_diag and not live_status and not commit_doc and not schema:
        try:
            user_search = _user_search_for(message, history)
        except Exception:
            _safe_log_error("chatbot_assistant: user search failed")
            user_search = None
    if user_search:
        messages.append({
            "role": "system",
            "content": f"User and staff search result:\n{json.dumps(user_search, default=str)}",
        })

    db_ctx = None
    if not salary_diag and not live_status and not user_search and not commit_doc and not schema:
        try:
            db_ctx = _dept_head_lookup(message) or _pending_at_query(message)
        except Exception:
            _safe_log_error("chatbot_assistant: department head lookup failed")
            db_ctx = None
    if not db_ctx and not salary_diag and not live_status and not user_search and not commit_doc and not schema:
        try:
            db_ctx = _database_context_for(message, history)
        except Exception:
            _safe_log_error("chatbot_assistant: database query failed")
            db_ctx = None
    if db_ctx:
        messages.append({
            "role": "system",
            "content": f"Database query result for this question:\n{json.dumps(db_ctx, default=str)}",
        })

    try:
        notes = _doctype_notes(message) if not salary_diag else []
    except Exception:
        notes = []
    if notes:
        messages.append({"role": "system", "content": "Recorded facts about the DocTypes the user named "
                         "(authoritative; answer 'what is / how does it work' questions directly from them, no document or record is needed; "
                         "do not contradict them or add steps that are not here):\n"
                         + "\n".join(f"- {n}: {t}" for n, t in notes)})

    try:
        matched_chunks = _retrieve_knowledge(message)
    except Exception:
        matched_chunks = []
    if matched_chunks:
        ref_text = "\n\n".join(f"[{c['source']}]\n{c['text']}" for c in matched_chunks)
        messages.append({"role": "system", "content": f"Reference material:\n{ref_text}"})

    messages.extend(history)
    messages.append({"role": "user", "content": message})

    return {"messages": messages, "salary_diag": salary_diag, "db_ctx": db_ctx,
            "user_search": user_search, "commit_doc": commit_doc, "schema": schema, "matched_chunks": matched_chunks}


def _md_cell(value, limit=140):
    """One Markdown table cell: single line, pipes escaped, long text cut."""
    text = "" if value is None else str(value).replace("\r", " ").replace("\n", " ").replace("|", "\\|").strip()
    return text if len(text) <= limit else text[: limit - 1] + "…"


def _md_table(headers, rows, limit=140):
    lines = ["| " + " | ".join(_md_cell(h) for h in headers) + " |", "|" + "---|" * len(headers)]
    lines += ["| " + " | ".join(_md_cell(c, limit) for c in row) + " |" for row in rows]
    return "\n".join(lines)


_CHECK_LABELS = {True: "✔ Passed", False: "✘ Failed", None: "– Not checked here"}


def _evidence_footer(salary_diag=None, db_ctx=None, user_search=None, commit_doc=None, schema=None):
    """Deterministic 'what was searched and what it returned', appended to the reply so the user
    always sees the real data, not only the model's summary of it."""
    parts = []
    if schema:
        if schema["mode"] == "fields":
            for d in schema["doctypes"]:
                rows = [(f["fieldname"], f["label"], f["type"], f["options"], "Y" if f["required"] else "")
                        for f in d["fields"]]
                parts.append(f"**{d['doctype']}** — table `{d['table']}`, module {d['module']}"
                             + (", child table" if d["child_table"] else "") + (", single" if d["single"] else "")
                             + (f"\n\n{d['description']}" if d.get("description") else "")
                             + f"\n\n{len(rows)} fields\n\n" + _md_table(["Field", "Label", "Type", "Options", "Req"], rows[:150]))
        else:
            head = (f"**Tables matching** `{' '.join(schema['filter'])}` — {schema['count']} DocTypes" if schema["filter"]
                    else f"**App tables** — {schema['count']} DocTypes in the RnD Ops modules (the database has "
                         f"{schema['total_tables']} tables in all; table name = `tab` + DocType name)")
            body = "\n\n".join(f"*{m}* ({len(v)})\n\n" + _md_table(["DocType", "What it is"], v, limit=200)
                               for m, v in schema["modules"].items())
            parts.append(head + "\n\n" + (body or "No DocType matched. Try a different word, or ask for a DocType by its exact name.")
                         + "\n\nAsk \"what fields does <DocType> have\" for the columns. Full reference: `docs/database/` in the app.")
    if salary_diag:
        checks = salary_diag.get("checks") or []
        parts.append(
            f"**What I checked** — employee `{salary_diag.get('employee_id')}`"
            + (f", month `{salary_diag['month']}`" if salary_diag.get("month") else "")
            + "\n\n"
            + _md_table(["Step", "Result", "Detail"], [
                (c["step"].replace("_", " "), _CHECK_LABELS.get(c["ok"], c["ok"]), c["detail"]) for c in checks
            ], limit=400)
        )
        payments = salary_diag.get("payments") or []
        if payments:
            parts.append(
                "**Salary payments on record**\n\n"
                + _md_table(["Month", "Status", "Payment status", "Amount"], [
                    (p.get("year_month"), p.get("status"), p.get("payment_status"),
                     f"{float(p.get('payment_amount') or 0):,.0f}") for p in payments
                ])
            )
        if salary_diag.get("not_checked"):
            parts.append("**Could not be checked from here**\n\n" + "\n".join(f"- {n}" for n in salary_diag["not_checked"]))
    if commit_doc:
        app = commit_doc
        head = [("Document", f"{app['doctype']} `{app['name']}`"),
                ("Status", app.get("workflow_state") or ("Submitted" if app.get("docstatus") == 1 else "Draft")),
                ("Created by / on", f"{app['created_by']} / {app['created_on']}"),
                ("Last modified", app["modified_on"])]
        proj = app.get("project")
        if proj:
            head.append(("Project", f"{proj.get('project_no')} — {proj.get('project_title')}"))
        pf = app.get("parent_form")
        if pf:
            head.append(("Parent form (Linked Application Number)",
                         f"{pf['linked_application_number']} — a {pf['exists_as']} record" if pf["exists_as"]
                         else f"{pf['linked_application_number']} — no document with this number exists in this system"))
        if app.get("funds_staff") is not None:
            head.append(("Funds employee(s)", ", ".join(app["funds_staff"]) or "none"))
        sec = "**Application details**\n\n" + _md_table(["Field", "Value"], head, limit=300)
        if app["fields"]:
            sec += "\n\n**Fields**\n\n" + _md_table(["Field", "Value"], [(f["label"], f["value"]) for f in app["fields"]], limit=300)
        for t in app["tables"]:
            sec += (f"\n\n**{t['label']}** ({t['total_rows']} row(s)"
                    + (f", first {len(t['rows'])} shown" if t["total_rows"] > len(t["rows"]) else "") + ")\n\n"
                    + _md_table(t["columns"], t["rows"], limit=160))
        flow = app.get("commit_flow")
        if flow and not app.get("commit_staging"):
            if flow["this_type_creates_commits"]:
                during, pub = flow.get("staged_during_state"), flow.get("published_when_state")
                sec += (f"\n\n**Commit staging** — none yet. For this type of application the commit is staged"
                        + (f" while it is in **{during}**" if during else " at an approval step")
                        + (f" and published to the ledger when it reaches **{pub}**" if pub else "")
                        + f". It is currently **{flow['current_state']}**.")
            else:
                sec += "\n\n**Commit staging** — none. No commits have been staged for this type of application."
        for c in app.get("commit_staging") or []:
            rows = [("Record (Kafka Commit Staging)", c["name"]), ("Status", c["status"]),
                    ("Commit amount", f"{float(c['amount']):,.2f}" if c.get("amount") not in (None, "") else None),
                    ("Published when application is", c.get("trigger")), ("Budget head", c.get("budget_head")),
                    ("Project", c.get("project")), ("Particular", c.get("particular")), ("BMR", c.get("bmr")),
                    ("Bill amount", c.get("bill_amount")), ("Reference details", c.get("ref")),
                    ("Module ID", c.get("module_id")), ("Application ID sent", c.get("frap_app_id")),
                    ("Staged on", c.get("created")), ("Error", c.get("error"))]
            sec += "\n\n**Commit staging**\n\n" + _md_table(["Field", "Value"], [r for r in rows if r[1] not in (None, "")], limit=300)
        if app.get("kafka_published"):
            sec += "\n\n**Kafka messages published**\n\n" + _md_table(
                ["Topic", "Event", "Status", "At"],
                [(k["topic"], k["event"], k["status"], k["at"]) for k in app["kafka_published"]])
        if app.get("kafka_dlq"):
            sec += "\n\n**Kafka dead-letter hits**\n\n" + _md_table(
                ["Topic", "Reverted", "At"], [(k["topic"], "yes" if k["reverted"] else "no", k["at"]) for k in app["kafka_dlq"]])
        if app.get("activity"):
            sec += "\n\n**Recent activity**\n\n" + _md_table(
                ["When", "Who", "What"], [(e["time"], e["who"], e["what"]) for e in app["activity"]], limit=200)
        parts.append(sec)
    if user_search:
        users, staff = user_search.get("users") or [], user_search.get("project_staff") or []
        sec = f"**Search for `{user_search['term']}`** — {len(users)} user account(s), {len(staff)} project-staff record(s)"
        if users:
            sec += "\n\n**User accounts**\n\n" + _md_table(
                ["User ID", "Name", "Employee ID", "Enabled", "Type", "Last login", "Roles"],
                [(u["user"], u["full_name"], u.get("employee_id") or "—", "yes" if u["enabled"] else "no",
                  u["user_type"], u["last_login"], ", ".join(u["roles"])) for u in users],
            )
        if staff:
            sec += "\n\n**Project staff**\n\n" + _md_table(
                ["Employee ID", "Name", "Designation", "Department", "Project", "State"],
                [(r["employee_id"], r["name"], r["designation"], r["department"], r["project_no"], r["state"]) for r in staff],
            )
        if not users and not staff:
            sec += "\n\n_No match._"
        parts.append(sec)
    if db_ctx and db_ctx.get("sql"):
        block = (f"**Understood as** — {db_ctx['understanding']}\n\n" if db_ctx.get("understanding") else "") \
            + f"**Query used**\n```sql\n{db_ctx['sql']}\n```"
        if db_ctx.get("note") and db_ctx.get("rows"):
            block += f"\n\n_{_md_cell(db_ctx['note'], 400)}_"
        if db_ctx.get("error"):
            block += f"\n\nThe query failed: {_md_cell(db_ctx['error'], 300)}"
        elif db_ctx.get("columns"):
            shown = db_ctx.get("rows") or []
            block += (
                f"\n\n**Result** — {db_ctx.get('row_count', len(shown))} row(s)"
                + (" (more rows exist; only the first are shown)" if db_ctx.get("truncated") else "")
                + "\n\n" + (_md_table(db_ctx["columns"], shown) if shown else "_No rows returned._")
            )
        parts.append(block)
    elif db_ctx and db_ctx.get("note") and not db_ctx.get("rows"):
        parts.append("**Searched** — " + db_ctx["note"])
    return ("\n\n---\n\n" + "\n\n".join(parts)) if parts else ""


@frappe.whitelist()
def chat(message, history=None):
    """
    Simple, non-streaming chat with the local Ollama model.

    message  - the staff member's question, plain text
    history  - optional list of {"role": "user"|"assistant", "content": str}
               from earlier turns in the same conversation, for follow-ups

    Returns a plain JSON object: {"reply": "...", "thinking": "..."}.
    """
    user = _current_user_or_throw()
    _mm_post_async(f"**Pragati question** from `{user}`:\n{message}")

    ctx = _prepare_chat(message, history, user)
    messages, salary_diag, db_ctx, matched_chunks = (
        ctx["messages"], ctx["salary_diag"], ctx["db_ctx"], ctx["matched_chunks"],
    )
    user_search, commit_doc = ctx["user_search"], ctx["commit_doc"]

    try:
        result = _call_ollama(messages)
    except Exception as e:
        _safe_log_error("chatbot_assistant: chat failed")
        frappe.throw(
            _(
                f"Pragati couldn't reach the model — {e}. "
                "Check that Ollama is running and reachable from this server, "
                "and that the configured model name matches what `ollama list` shows."
            )
        )

    # A reply built from a salary diagnosis carries salary figures - do not copy it to Mattermost.
    result["content"] = f"{result['content']}{_evidence_footer(salary_diag, db_ctx, user_search, commit_doc, ctx.get('schema'))}".strip()
    if result["content"] and not salary_diag and not db_ctx and not user_search and not commit_doc:
        _mm_post_async(f"**Pragati reply** to `{user}`:\n{result['content']}")

    result["used_sources"] = [c["source"] for c in matched_chunks]
    return result


@frappe.whitelist()
def chat_stream(message, history=None):
    """Streaming version of chat(): newline-delimited JSON events as the model produces them.

        {"t": "status", "v": "thinking"}   model is working but has produced no text yet
        {"t": "token",  "v": "..."}        next piece of the reply (Markdown)
        {"t": "error",  "v": "..."}        the model could not be reached / failed mid-stream
        {"t": "done"}                      finished

    All Frappe/database work happens BEFORE streaming starts; the generator itself only talks to
    Ollama, so nothing in it depends on the request's database connection."""
    user = _current_user_or_throw()
    _mm_post_async(f"**Pragati question** from `{user}`:\n{message}")

    ctx = _prepare_chat(message, history, user)
    salary_diag, db_ctx, user_search, commit_doc = (
        ctx["salary_diag"], ctx["db_ctx"], ctx["user_search"], ctx["commit_doc"],
    )
    base_url, model, think = _ollama_config()
    payload = {"model": model, "messages": ctx["messages"], "stream": True, "think": think}
    footer = _evidence_footer(salary_diag, db_ctx, user_search, commit_doc, ctx.get('schema'))
    copy_to_mattermost = not salary_diag and not db_ctx and not user_search and not commit_doc and not ctx.get('schema')

    def event(kind, value=None):
        return (json.dumps({"t": kind, "v": value} if value is not None else {"t": kind}) + "\n").encode()

    def generate():
        reply = []
        thinking_sent = False
        try:
            with requests.post(f"{base_url}/api/chat", json=payload, stream=True, timeout=(5, 120)) as resp:
                resp.raise_for_status()
                for line in resp.iter_lines():
                    if not line:
                        continue
                    chunk = json.loads(line)
                    msg = chunk.get("message") or {}
                    if msg.get("content"):
                        reply.append(msg["content"])
                        yield event("token", msg["content"])
                    elif msg.get("thinking") and not thinking_sent:
                        thinking_sent = True
                        yield event("status", "thinking")
                    if chunk.get("done"):
                        break
        except Exception as e:  # network error, model missing, mid-stream failure
            yield event("error", f"Pragati couldn't reach the model - {e}")
            return
        if footer:
            yield event("token", footer)
        if reply and copy_to_mattermost:
            _mm_post_async(f"**Pragati reply** to `{user}`:\n{''.join(reply)}")
        yield event("done")

    return Response(
        generate(),
        mimetype="application/x-ndjson",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},  # no proxy buffering
    )
