"""Endpoints backing the "My Old Project Excel" page.

The sibling of `api.py`. That module answers "what legacy record does *this Pragati
project* have?" and is gated on Project Registration permission. This one answers "what
legacy projects did *this signed-in user* run?" and is gated on the caller's own
identity -- so it also reaches old projects that were never migrated into Pragati and
therefore have no Legacy Project Mapping at all.

Two independent sources are stitched together per legacy system:

  * `Legacy File Index` -- the Excel files, found by the employee id embedded in the
    project code. Always available, since it is imported from the index workbooks.
  * `Legacy_Project_Details.xlsx` -- title, PI, agency, dates, amount (see `details_workbook`).
    It replaces the live read of each system's `vw_project_summary`: the sheet is exported
    from those databases and can be corrected in Excel, and it also carries titles for
    projects the databases never knew. Optional: when the workbook is missing, projects still
    list with their files, just without metadata.

Joining the two on the full project code alone leaves roughly a third of the files
untitled, because the file name and the database disagree on the code's padding slots;
`_collect` retries those on the numeric slots (see `importer.build_fallback_index`).

Cancelled and rejected projects are filtered out here as well as at import time -- the
workbook can be newer than the last import, so the import-time filter in `Legacy File Index`
does not cover projects whose status changed since.
"""

import frappe
from frappe import _

from rndopsapp.legacy.api import parse_file, read_file, send_as_download
from rndopsapp.legacy.db_source import LegacyDbError, email_local_part_for_match
from rndopsapp.legacy.details_workbook import (
	fetch_projects_for_pi,
	is_available,
	workbook_stamp,
)
from rndopsapp.legacy.importer import (
	build_fallback_index,
	decode_pdf_code,
	extract_code,
	is_excluded_status,
	resolve_code,
)
from rndopsapp.legacy.workbook import MAX_ROWS

SOURCE_SYSTEMS = ("Proman", "R&D OPS")
PDF_TITLE = "Professional Development Fund"

# Bumped when the shape or the filtering of the cached payload changes, so that entries
# written by the previous version expire immediately instead of serving stale listings.
CACHE_PREFIX = "legacy_my_projects:v5"
CACHE_TTL = 15 * 60


def _cache_key(user):
	# The workbook's save time is part of the key, so an edit in Excel shows up on the next
	# load instead of after the 15 minute TTL.
	return f"{CACHE_PREFIX}:{workbook_stamp()}:{user}"


def _identity():
	"""The caller's legacy identity: numeric employee id plus e-mail local part.

	`employee_id` on User holds `2017PS0077` for project staff, who were never legacy
	PIs -- only a purely numeric id is usable as a match key, so anything else is
	dropped rather than coerced.

	The e-mail local part is only offered for a login on an IITG mail domain; the same
	local part on any other domain is not evidence of being the same person.
	"""
	user = frappe.session.user
	if user in ("Guest", "Administrator"):
		return user, None, None

	employee_id = frappe.db.get_value("User", user, "employee_id")
	employee_id = str(employee_id or "").strip()
	employee_id = int(employee_id) if employee_id.isdigit() else None

	email_local_part = email_local_part_for_match(user)

	return user, employee_id, email_local_part


def _files_by_code(employee_id):
	"""(source_system, project_code) -> [file rows] for everything this employee owns."""
	if not employee_id:
		return {}

	rows = frappe.get_all(
		"Legacy File Index",
		filters={"emp_id": employee_id},
		fields=["source_system", "project_code", "file_name", "rel_path", "file_ext"],
		order_by="project_code asc, file_name asc",
		limit_page_length=0,
		ignore_permissions=True,
	)

	grouped = {}
	for row in rows:
		grouped.setdefault((row.source_system, row.project_code), []).append(
			{"file_name": row.file_name, "rel_path": row.rel_path, "file_ext": row.file_ext}
		)
	return grouped


def _attach(row, files):
	"""Add `files` to a project row, keeping it free of duplicate paths.

	Two file codes can resolve to the same project once the fallback keys are in play,
	and they sometimes carry the same workbook.
	"""
	seen = {entry["rel_path"] for entry in row["files"]}
	row["files"].extend(entry for entry in files if entry["rel_path"] not in seen)


def _collect(source_system, employee_id, email_local_part, files_by_code):
	"""One legacy system's projects, from its database and its file index combined."""
	system_files = {
		code: files
		for (system, code), files in files_by_code.items()
		if system == source_system
	}

	projects = []
	db_error = None
	# Every code the workbook returned, whether or not its project survived the status
	# filter -- a cancelled project's files must not reappear as an untitled entry below.
	db_codes = set()
	rows_by_code = {}
	configured = is_available()

	if configured:
		try:
			for row in fetch_projects_for_pi(source_system, employee_id, email_local_part):
				# Same normalisation the index was built with, so the two sides join:
				# stored codes are alphanumeric-only and uppercased.
				# `fileCode` is the optional "File Project Number" column: the file's own number
				# for a row whose database number does not line up with the file name.
				code = extract_code(row.pop("fileCode", None) or row.get("projectNumber"))
				db_codes.add(code)
				if is_excluded_status(row.get("projectStatus")):
					continue
				row["files"] = list(system_files.get(code, []))
				row["has_metadata"] = True
				rows_by_code.setdefault(code, row)
				projects.append(row)
		except LegacyDbError as exc:
			# A workbook that cannot be read must not hide the files we can still list
			# from the index.
			db_error = str(exc)
			frappe.log_error(frappe.get_traceback(), f"Legacy details workbook read failed: {source_system}")
	else:
		db_error = _("The legacy details workbook (Legacy_Project_Details.xlsx) was not found on this site.")

	# The file name and the database disagree on the padding slots for a large share of
	# codes, so a code that found no exact match is retried on employee id + serial.
	fallback = build_fallback_index(db_codes)

	for code, files in sorted(system_files.items()):
		if code in db_codes:
			continue

		matched = resolve_code(code, db_codes, fallback)
		if matched:
			row = rows_by_code.get(matched)
			if row is not None:
				_attach(row, files)
			# No row for a matched code means its project was cancelled or rejected --
			# drop the files with it rather than listing them untitled.
			continue

		# Codes the index knows about but the workbook has no title for -- the old database
		# never held the project, or the workbook is missing. Listed anyway so the files stay
		# reachable. The synthetic PDF<emp_id> code never has a database row: it is the
		# PI's Professional Development Fund account, so it is labelled as one.
		is_pdf = decode_pdf_code(code) is not None
		projects.append(
			{
				"refNum": None,
				"projectNumber": code,
				"empId": employee_id,
				"projectTitle": PDF_TITLE if is_pdf else None,
				"projectCategory": PDF_TITLE if is_pdf else None,
				"has_metadata": False,
				"files": files,
			}
		)

	return {
		"source_system": source_system,
		"db_configured": configured,
		"db_error": db_error,
		"project_count": len(projects),
		# Distinct paths, not a plain sum: a legacy project number is not unique -- a few
		# are shared by several refNums, which each carry the same files.
		"file_count": len(
			{file_row["rel_path"] for project in projects for file_row in project["files"]}
		),
		"projects": projects,
	}


def _my_projects():
	"""Cached per user -- the legacy databases are slow and the data never changes."""
	user, employee_id, email_local_part = _identity()

	if not (employee_id or email_local_part):
		return {"employee_id": None, "systems": []}

	cache_key = _cache_key(user)
	# `expires=True` matters: without it get_value memoises a miss into frappe.local.cache,
	# and set_value with expires_in_sec only writes to Redis -- so the stale None would
	# shadow the value we are about to store for the rest of the request.
	cached = frappe.cache().get_value(cache_key, expires=True)
	if cached:
		return cached

	files_by_code = _files_by_code(employee_id)
	payload = {
		"employee_id": employee_id,
		"systems": [
			_collect(source_system, employee_id, email_local_part, files_by_code)
			for source_system in SOURCE_SYSTEMS
		],
	}

	frappe.cache().set_value(cache_key, payload, expires_in_sec=CACHE_TTL)
	return payload


def _resolve_own_file(source_system, rel_path):
	"""Return the file row for a path that genuinely belongs to the caller.

	Same defence as `api._resolve_file`: the caller's own listing is the allowlist, so
	this endpoint cannot be used to read arbitrary files off the legacy servers.
	"""
	if source_system not in SOURCE_SYSTEMS:
		frappe.throw(_("Unknown source system {0}").format(source_system))
	if not rel_path:
		frappe.throw(_("rel_path is required"))

	for system in _my_projects().get("systems", []):
		if system["source_system"] != source_system:
			continue
		for project in system["projects"]:
			for file_row in project["files"]:
				if file_row["rel_path"] == rel_path:
					return file_row

	raise frappe.PermissionError


@frappe.whitelist()
def get_my_legacy_projects():
	"""Every legacy project the signed-in user was PI on, grouped by source system."""
	return _my_projects()


@frappe.whitelist()
def get_my_legacy_file_data(source_system, rel_path, max_rows=MAX_ROWS):
	"""Parse one of the caller's own legacy workbooks into JSON rows."""
	file_row = _resolve_own_file(source_system, rel_path)
	raw = read_file(source_system, rel_path, file_row["file_name"])

	return {
		"file_name": file_row["file_name"],
		"source_system": source_system,
		"size": len(raw),
		"sheets": parse_file(raw, file_row["file_name"], rel_path, max_rows=max_rows),
	}


@frappe.whitelist()
def download_my_legacy_file(source_system, rel_path):
	"""Stream one of the caller's own legacy files through Frappe as a download."""
	file_row = _resolve_own_file(source_system, rel_path)
	raw = read_file(source_system, rel_path, file_row["file_name"])
	send_as_download(file_row["file_name"], raw)


@frappe.whitelist()
def clear_my_legacy_cache():
	"""Drop this user's cached listing, for when a fresh import has just landed."""
	frappe.cache().delete_value(_cache_key(frappe.session.user))
	return {"cleared": True}
