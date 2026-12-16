# Copyright (c) 2026, rndops and contributors
"""
Read-only database access for debugging - System Manager only.

    /api/method/rndopsapp.rndopsapp.db_readonly_api.list_tables
    /api/method/rndopsapp.rndopsapp.db_readonly_api.describe_table?table=tabProject Registration
    /api/method/rndopsapp.rndopsapp.db_readonly_api.run_readonly_query?sql=SELECT ...

No database credentials are shared; the caller logs in with their normal Frappe
account. Defence in depth, because a regex is not a SQL parser:
  1. Role check: System Manager only.
  2. Text check: one SELECT/WITH statement, no comments, no INTO/FOR UPDATE/etc.
  3. DB-enforced: the statement runs inside START TRANSACTION READ ONLY (MariaDB
     itself rejects any write) with max_statement_time, then ROLLBACK.
  4. Credential tables/columns are blocked and secret-looking columns redacted.
  5. Every query is written to the `db_readonly_audit` log with user and SQL.
"""

import re

import frappe
from frappe import _

MAX_ROWS = 1000
DEFAULT_ROWS = 200
TIMEOUT_SECONDS = 15

# Tables/columns that hold credentials or live sessions. Matched anywhere in the SQL text.
BLOCKED_TERMS = (
	"__auth", "tabsessions", "tabtoken cache", "tabsocial login keys",
	"taboauth", "tabuser social login", "api_secret", "tabemail account", "tabaccess log", "tabapp secret",
)
# Columns redacted in results even if selected indirectly (e.g. via SELECT *).
REDACT_COLUMN = re.compile(
	r"(pass(word)?|secret|token|api_key|private_key"
	r"|contact|(^|_)(pan|aadhaa?r\w*|phone\w*|mobile\w*|account_number|ifsc\w*|date_of_birth|dob))",
	re.I,
)

FORBIDDEN_WORDS = re.compile(
	r"\b(into|outfile|dumpfile|load_file|for\s+update|lock\s+in\s+share\s+mode|sleep|benchmark|"
	r"get_lock|release_lock)\b",
	re.I,
)
COMMENT_MARKERS = ("--", "/*", "*/", "#")


def _require_system_manager():
	if "System Manager" not in frappe.get_roles(frappe.session.user):
		frappe.throw(_("Only System Manager can use read-only database access."), frappe.PermissionError)


def _audit(kind, text):
	frappe.logger("db_readonly_audit", allow_site=True, file_count=10).info(
		f"user={frappe.session.user} {kind}: {text[:2000]}"
	)


def _validate(sql):
	sql = (sql or "").strip()
	if sql.endswith(";"):
		sql = sql[:-1].rstrip()
	if not sql:
		frappe.throw(_("sql is required."), frappe.ValidationError)
	if ";" in sql:
		frappe.throw(_("Only a single statement is allowed."), frappe.ValidationError)
	if any(m in sql for m in COMMENT_MARKERS):
		frappe.throw(_("SQL comments are not allowed."), frappe.ValidationError)
	if not re.match(r"^(select|with)\b", sql, re.I):
		frappe.throw(_("Only SELECT queries are allowed."), frappe.ValidationError)
	bad = FORBIDDEN_WORDS.search(sql)
	if bad:
		frappe.throw(_("Keyword not allowed: {0}").format(bad.group(0)), frappe.ValidationError)
	lowered = re.sub(r"[`'\"]", "", sql.lower())
	for term in BLOCKED_TERMS:
		if term in lowered:
			frappe.throw(_("Access to credential data is blocked ({0}).").format(term), frappe.PermissionError)
	return sql


@frappe.whitelist()
def run_readonly_query(sql, limit=DEFAULT_ROWS):
	"""Run one SELECT and return {columns, rows, row_count, truncated}."""
	_require_system_manager()
	return execute_readonly(sql, limit)


def execute_readonly(sql, limit=DEFAULT_ROWS):
	"""The validated, read-only runner behind run_readonly_query. It does NOT check the caller's
	role - every caller (the whitelisted endpoint above, the Pragati chatbot) must do that first."""
	limit = max(1, min(int(limit or DEFAULT_ROWS), MAX_ROWS))
	sql = _validate(sql)
	_audit("query", sql)

	try:
		frappe.db.sql("START TRANSACTION READ ONLY")
		# sql_select_limit caps rows server-side (limit+1 lets us detect truncation).
		fetched = frappe.db.sql(
			f"SET STATEMENT max_statement_time={TIMEOUT_SECONDS}, sql_select_limit={limit + 1} FOR {sql}",
			as_dict=True,
		)
		columns = list(fetched[0].keys()) if fetched else []
	except Exception as e:
		_audit("error", str(e))
		frappe.throw(_("Query failed: {0}").format(str(e)[:300]), frappe.ValidationError)
	finally:
		frappe.db.rollback()

	truncated = len(fetched) > limit
	redact = {c for c in columns if REDACT_COLUMN.search(c)}
	rows = [
		[("***" if c in redact and row[c] is not None else row[c]) for c in columns]
		for row in fetched[:limit]
	]
	return {"columns": columns, "rows": rows, "row_count": len(rows), "truncated": truncated}


@frappe.whitelist()
def list_tables(search=None):
	"""Table names with approximate row counts (blocked credential tables hidden)."""
	_require_system_manager()
	_audit("list_tables", search or "")
	rows = frappe.db.sql(
		"select table_name, table_rows from information_schema.tables "
		"where table_schema = database() order by table_name",
		as_dict=True,
	)
	out = []
	for r in rows:
		name = r["table_name"]
		if any(t in name.lower() for t in BLOCKED_TERMS):
			continue
		if search and search.lower() not in name.lower():
			continue
		out.append({"table": name, "approx_rows": r["table_rows"]})
	return out


@frappe.whitelist()
def describe_table(table):
	"""Column names/types of one table."""
	_require_system_manager()
	if not re.fullmatch(r"[\w \-]{1,128}", table or ""):
		frappe.throw(_("Invalid table name."), frappe.ValidationError)
	if any(t in table.lower() for t in BLOCKED_TERMS):
		frappe.throw(_("Access to credential data is blocked."), frappe.PermissionError)
	_audit("describe", table)
	cols = frappe.db.sql(
		"select column_name, column_type, is_nullable, column_key from information_schema.columns "
		"where table_schema = database() and table_name = %s order by ordinal_position",
		(table,), as_dict=True,
	)
	if not cols:
		frappe.throw(_("Table {0} not found.").format(table), frappe.DoesNotExistError)
	return [c for c in cols if "api_secret" not in c["column_name"].lower()]
