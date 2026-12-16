"""Reads legacy project metadata from whichever database holds it.

The sibling of `file_source.py`: that module resolves a legacy system's *files*, this
one resolves its *records*. Both are driven entirely from `site_config.json`, so moving
from a developer's local MySQL to the production Proman / R&D OPS servers is a config
edit with no code change:

    "legacy_db_sources": {
        "Proman":  {"host": "127.0.0.1", "port": 3307, "user": "...", "password": "...",
                    "database": "rndautomation"},
        "R&D OPS": {"host": "127.0.0.1", "port": 3307, "user": "...", "password": "...",
                    "database": "rndautomation_rndops"}
    }

Each database exposes the same `vw_project_summary` view (see `sql/vw_project_summary.sql`)
and nothing here selects anything else -- the view is the contract, so a schema difference
between the two old systems is absorbed in SQL rather than in Python. The account named
here only needs SELECT on that one view; `sql/grant_legacy_reader.sql` creates such an
account, so the legacy servers' root credentials never enter site_config.json.

"host" accepts the literal "wsl-gateway" as a development shorthand -- see
WSL_GATEWAY_HOST below.

A source that is not configured, or whose server is down, raises LegacyDbError. Callers
are expected to degrade to "files without metadata" for that one system rather than fail
the whole page.
"""

import socket
import struct

import frappe
import pymysql
from pymysql.cursors import DictCursor

CONNECT_TIMEOUT = 5
DEFAULT_READ_TIMEOUT = 15
DEFAULT_MAX_ROWS = 2000

# Development convenience: a bench running in WSL reaches a database on the Windows host
# through the NAT gateway, whose address changes every time WSL restarts -- and WSL is
# given no stable hostname for the host. Setting "host": "wsl-gateway" resolves the
# current default gateway at connect time so site_config.json does not go stale.
# Production configs name a real host and never touch this path.
WSL_GATEWAY_HOST = "wsl-gateway"

# db_source only ever reads this view, never a base table.
VIEW_NAME = "vw_project_summary"

# Statuses whose projects are dead and must not surface anywhere -- neither in the file
# index nor on the "My Old Project Excel" page. Deliberately only these two literals:
# "Canceling" is a cancellation still in flight and "Rejected Extension" rejects only an
# extension request, so both leave the project itself valid.
EXCLUDED_LEGACY_STATUSES = frozenset({"Cancelled", "Rejected"})

# Mail domains under which the same local part is taken to be the same person. The old
# systems stored `piEmail` as a bare username, an `@iitg.ernet.in` address (the institute's
# former domain) or an `@iitg.ac.in` one, and Pragati logins use the same family. A local
# part on any other domain ("ravi@gmail.com") says nothing about who a legacy "ravi" was,
# so the e-mail match is only offered to logins in this family, and only against legacy
# addresses that are bare or in it.
IITG_MAIL_DOMAINS = frozenset({"iitg.ac.in", "iitg.ernet.in", "rnd.iitg.ac.in", "iisi.iitg.ac.in"})

COLUMNS = (
	"refNum",
	"projectNumber",
	"empId",
	"projectTitle",
	"piName",
	"piEmail",
	"coPIName",
	"coPIEmailId",
	"projectScheme",
	"sanctionLetterNo",
	"sanctionLetterDate",
	"projectCategory",
	"otherProjectCategory",
	"projectType",
	"department",
	"departmentInitials",
	"fundingAgency",
	"verdictDate",
	"completionDate",
	"totalSanctionedAmount",
	"projectStatus",
)


class LegacyDbError(Exception):
	pass


def _source_config(source_system):
	sources = frappe.conf.get("legacy_db_sources") or {}
	config = sources.get(source_system)
	if not config:
		raise LegacyDbError(
			f"No legacy database configured for '{source_system}'. "
			f"Add it under 'legacy_db_sources' in site_config.json."
		)
	if not config.get("database"):
		raise LegacyDbError(f"Legacy database source '{source_system}' has no 'database' configured")
	return config


def _resolve_host(host):
	"""Expand the `wsl-gateway` placeholder to the current default gateway."""
	if host != WSL_GATEWAY_HOST:
		return host

	try:
		with open("/proc/net/route") as handle:
			for line in handle.readlines()[1:]:
				fields = line.split()
				# Destination 00000000 is the default route; gateway is little-endian hex.
				if len(fields) > 2 and fields[1] == "00000000":
					return socket.inet_ntoa(struct.pack("<L", int(fields[2], 16)))
	except OSError:
		pass

	raise LegacyDbError(
		f"'{WSL_GATEWAY_HOST}' needs a Linux default route to resolve. "
		f"Set an explicit 'host' in legacy_db_sources instead."
	)


def _connect(config):
	return pymysql.connect(
		host=_resolve_host(config.get("host") or "127.0.0.1"),
		port=int(config.get("port") or 3306),
		user=config.get("user") or "root",
		password=config.get("password") or "",
		database=config["database"],
		connect_timeout=CONNECT_TIMEOUT,
		read_timeout=frappe.conf.get("legacy_db_timeout") or DEFAULT_READ_TIMEOUT,
		cursorclass=DictCursor,
		charset="utf8mb4",
	)


def is_configured(source_system):
	"""True when this system has a database entry, without opening a connection."""
	return bool((frappe.conf.get("legacy_db_sources") or {}).get(source_system))


def email_local_part_for_match(login):
	"""The part of a Pragati login that may be matched against a legacy `piEmail`, else None.

	Only a login on an IITG mail domain qualifies: a bare username, or an address on any
	other domain, is not evidence of being the legacy PI who shared that local part.
	"""
	local_part, at, domain = str(login or "").strip().lower().rpartition("@")
	if not at or domain not in IITG_MAIL_DOMAINS:
		return None
	return local_part.strip() or None


def _run_query(source_system, query, params=()):
	"""Execute one read against a legacy system, with every failure mapped to LegacyDbError."""
	config = _source_config(source_system)
	try:
		connection = _connect(config)
	except pymysql.MySQLError as exc:
		raise LegacyDbError(
			f"Could not reach the {source_system} database: {exc}"
		) from exc

	try:
		with connection.cursor() as cursor:
			cursor.execute(query, params)
			return list(cursor.fetchall())
	except pymysql.err.ProgrammingError as exc:
		# Almost always the view not being applied to this schema yet.
		raise LegacyDbError(
			f"{source_system}: {VIEW_NAME} could not be queried -- has "
			f"sql/vw_project_summary.sql been applied to '{config['database']}'? ({exc})"
		) from exc
	except pymysql.MySQLError as exc:
		raise LegacyDbError(f"{source_system} query failed: {exc}") from exc
	finally:
		connection.close()


def fetch_project_statuses(source_system):
	"""(projectNumber, projectStatus) for every project in one legacy system.

	Deliberately unfiltered and unaggregated: a project number can carry several rows
	(revisions/resubmissions) with different statuses, and only the caller knows how to
	fold those together -- see `importer.excluded_project_codes`, which drops a code only
	when *every* one of its rows is dead.
	"""
	return _run_query(
		source_system,
		f"SELECT `projectNumber`, `projectStatus` FROM `{VIEW_NAME}` "
		f"WHERE `projectNumber` IS NOT NULL AND TRIM(`projectNumber`) <> ''",
	)


def fetch_projects_for_pi(source_system, employee_id=None, email_local_part=None):
	"""Legacy projects where this person was the PI, newest first.

	Matched on employee id first -- `piEmail` is NULL, a bare username ("shrishi") or an
	old `@iitg.ernet.in` address across a large share of rows, so it only ever widens the
	employee-id match, never replaces it. The e-mail clause is further limited to the IITG
	mail family: a legacy address on another domain ("ravi@gmail.com") is not matched, and
	callers pass `email_local_part` only for logins in that family (see
	`email_local_part_for_match`).
	"""
	if not (employee_id or email_local_part):
		return []

	clauses = []
	params = []

	# Legacy empId is unpadded ("222"), the project code embeds it zero-padded ("00222"),
	# and a few rows hold project-staff ids like "2017PS0068" -- compare numerically and
	# let the REGEXP skip the non-numeric ones instead of letting CAST silently match 0.
	if employee_id:
		clauses.append("(empId REGEXP '^[0-9]+$' AND CAST(empId AS UNSIGNED) = %s)")
		params.append(employee_id)

	if email_local_part:
		# A bare username (no "@") has no domain to contradict; an address must be in the
		# IITG family. SUBSTRING_INDEX(..., -1) is the text after the last "@".
		domains = sorted(IITG_MAIL_DOMAINS)
		placeholders = ", ".join(["%s"] * len(domains))
		clauses.append(
			"(piEmail IS NOT NULL AND TRIM(piEmail) <> '' "
			"AND LOWER(SUBSTRING_INDEX(TRIM(piEmail), '@', 1)) = %s "
			"AND (LOCATE('@', TRIM(piEmail)) = 0 "
			f"OR LOWER(SUBSTRING_INDEX(TRIM(piEmail), '@', -1)) IN ({placeholders})))"
		)
		params.append(email_local_part.lower())
		params.extend(domains)

	max_rows = frappe.conf.get("legacy_db_max_rows") or DEFAULT_MAX_ROWS
	query = (
		f"SELECT {', '.join(f'`{column}`' for column in COLUMNS)} FROM `{VIEW_NAME}` "
		f"WHERE {' OR '.join(clauses)} "
		f"ORDER BY `verdictDate` IS NULL, `verdictDate` DESC, `refNum` DESC "
		f"LIMIT {int(max_rows)}"
	)

	return _run_query(source_system, query, params)
