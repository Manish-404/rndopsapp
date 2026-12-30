"""Endpoints backing the Legacy Records tab on the project overview page."""

import mimetypes
import os

import frappe
from frappe import _

from rndopsapp.legacy.file_source import LegacyFileError, read_legacy_file
from rndopsapp.legacy.importer import PDF_TYPE_CODE, pdf_code
from rndopsapp.legacy.workbook import MAX_ROWS, parse_workbook

UNREACHABLE = "The legacy file server could not be reached. Please try again later."


def _check_project_permission(docname):
	if not docname:
		frappe.throw(_("docname is required"))
	if not frappe.db.exists("Project Registration", docname):
		frappe.throw(_("Project {0} not found").format(docname), frappe.DoesNotExistError)
	# Routes through the app's has_permission hook, so delegated access works too.
	if not frappe.has_permission("Project Registration", "read", doc=docname):
		raise frappe.PermissionError


def _get_mapping(docname):
	if not frappe.db.exists("Legacy Project Mapping", docname):
		return None
	return frappe.get_doc("Legacy Project Mapping", docname)


def _pdf_employee_id(docname):
	"""Employee id of a PDF project, or None for any other project.

	Reads the generic overhead pair first and falls back to the legacy is_pdf_project /
	pdf_employee_id pair, the same precedence `overhead_fund` uses.
	"""
	row = frappe.db.get_value(
		"Project Registration",
		docname,
		["overhead_fund_type", "overhead_scope_id", "is_pdf_project", "pdf_employee_id"],
		as_dict=True,
	)
	if not row:
		return None

	if str(row.get("overhead_fund_type") or "").strip().upper() == PDF_TYPE_CODE:
		scope = row.get("overhead_scope_id")
	elif row.get("is_pdf_project"):
		scope = row.get("pdf_employee_id")
	else:
		return None

	scope = str(scope or "").strip()
	return int(scope) if scope.isdigit() else None


def _pdf_files(employee_id):
	"""Every legacy PDF workbook indexed against one employee id, across both systems."""
	if not employee_id:
		return []
	return frappe.get_all(
		"Legacy File Index",
		filters={"type_code": PDF_TYPE_CODE, "emp_id": employee_id},
		fields=["source_system", "file_name", "rel_path", "file_ext"],
		order_by="source_system asc, file_name asc",
		limit_page_length=0,
		ignore_permissions=True,
	)


def _project_files(docname):
	"""(mapping, files) for one project, each file carrying its own source_system.

	Files come from the migration mapping, plus -- for a PDF project -- the employee's
	legacy PDF workbooks, which no mapping row ever names (they have no project code).
	"""
	mapping = _get_mapping(docname)
	files = []
	seen = set()

	if mapping:
		for row in mapping.files:
			files.append(
				frappe._dict(
					source_system=mapping.source_system,
					file_name=row.file_name,
					rel_path=row.rel_path,
					file_ext=row.file_ext,
				)
			)
			seen.add((mapping.source_system, row.rel_path))

	for row in _pdf_files(_pdf_employee_id(docname)):
		if (row.source_system, row.rel_path) not in seen:
			files.append(row)
			seen.add((row.source_system, row.rel_path))

	return mapping, files


def _resolve_file(docname, rel_path):
	"""Return the file row for a path that genuinely belongs to this project."""
	mapping, files = _project_files(docname)
	if not (mapping or files):
		frappe.throw(_("No legacy record is mapped to this project"), frappe.DoesNotExistError)

	for row in files:
		if row.rel_path == rel_path:
			return row

	# Refusing unlisted paths stops this endpoint being used to read arbitrary files.
	raise frappe.PermissionError


def read_file(source_system, rel_path, file_name):
	"""Raw bytes of one legacy file, with read failures mapped to user-facing errors.

	Shared with the user-keyed endpoints in `my_api.py`, which resolve a file through a
	different allowlist but need identical error handling once the path is trusted.
	"""
	try:
		return read_legacy_file(source_system, rel_path)
	except FileNotFoundError:
		frappe.throw(
			_("{0} is no longer present on the {1} file server").format(file_name, source_system),
			frappe.DoesNotExistError,
		)
	except LegacyFileError as exc:
		frappe.throw(_(str(exc)))
	except Exception:
		frappe.log_error(frappe.get_traceback(), f"Legacy file read failed: {rel_path}")
		frappe.throw(_(UNREACHABLE))


def parse_file(raw, file_name, rel_path, max_rows=MAX_ROWS):
	"""Parse legacy workbook bytes into {sheets, sheet_count}. Shared with `my_api.py`."""
	try:
		max_rows = max(1, min(int(max_rows), MAX_ROWS))
	except (TypeError, ValueError):
		max_rows = MAX_ROWS

	try:
		return parse_workbook(raw, file_name, max_rows=max_rows)
	except Exception:
		frappe.log_error(frappe.get_traceback(), f"Legacy workbook parse failed: {rel_path}")
		frappe.throw(
			_("{0} could not be read as a spreadsheet. Try downloading it instead.").format(file_name)
		)


def send_as_download(file_name, raw):
	"""Hand raw bytes to the client as a file download. Shared with `my_api.py`."""
	frappe.response["filename"] = os.path.basename(file_name)
	frappe.response["filecontent"] = raw
	frappe.response["type"] = "download"
	frappe.response["content_type"] = (
		mimetypes.guess_type(file_name)[0] or "application/vnd.ms-excel"
	)


def _read(file_row):
	return read_file(file_row.source_system, file_row.rel_path, file_row.file_name)


@frappe.whitelist()
def get_legacy_files(docname):
	"""Legacy mapping and available files for one Project Registration.

	A PDF project with legacy PDF workbooks but no migration mapping still reports
	`has_mapping` -- that flag is what shows the Legacy Records tab -- with `mapping`
	describing the PDF account instead (`kind: "pdf"`).
	"""
	_check_project_permission(docname)
	mapping, files = _project_files(docname)

	if not (mapping or files):
		return {"has_mapping": False, "files": []}

	if mapping:
		mapping_info = {
			"kind": "project",
			"source_system": mapping.source_system,
			"old_project_number": mapping.old_project_number,
			"old_project_title": mapping.old_project_title,
			"old_pi_name": mapping.old_pi_name,
			"old_status": mapping.old_status,
			"match_method": mapping.match_method,
			"last_imported_on": mapping.last_imported_on,
		}
	else:
		mapping_info = {
			"kind": "pdf",
			"source_system": ", ".join(sorted({row.source_system for row in files})),
			"old_project_number": pdf_code(_pdf_employee_id(docname)),
			"old_project_title": "Professional Development Fund",
			"old_pi_name": None,
			"old_status": None,
			"match_method": "PDF employee id",
			"last_imported_on": None,
		}

	return {
		"has_mapping": True,
		"mapping": mapping_info,
		"files": [
			{
				"file_name": row.file_name,
				"rel_path": row.rel_path,
				"file_ext": row.file_ext,
				"source_system": row.source_system,
			}
			for row in files
		],
	}


@frappe.whitelist()
def get_legacy_file_data(docname, rel_path, max_rows=MAX_ROWS):
	"""Parse one legacy workbook into JSON rows for table rendering."""
	_check_project_permission(docname)
	file_row = _resolve_file(docname, rel_path)
	raw = _read(file_row)
	workbook = parse_file(raw, file_row.file_name, rel_path, max_rows=max_rows)

	return {
		"file_name": file_row.file_name,
		"source_system": file_row.source_system,
		"size": len(raw),
		**workbook,
	}


@frappe.whitelist()
def download_legacy_file(docname, rel_path):
	"""Stream the original legacy file through Frappe as a download."""
	_check_project_permission(docname)
	file_row = _resolve_file(docname, rel_path)
	raw = _read(file_row)
	send_as_download(file_row.file_name, raw)
