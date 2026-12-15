"""Staff upload tool for legacy project Excel files (Tools -> Legacy Excel Upload).

R&D staff drop an updated or newly found Proman / R&D OPS workbook here instead of
copying it onto the server by hand. The file is written into that system's PROJECT tree
-- `legacy_file_sources.<system>.root` in site_config.json, which in production is
`/home/prornd/pragati_EXCEL_migration/...` -- at the documented place:

    <root>/<DEPARTMENT>/<INITIALS>_<EMPID>/<file>.xls

and `auto_mapping.queue_refresh()` is called, so the index workbooks are regenerated and
re-imported and the file shows up in Legacy Records / My Old Project Excel.

Two ways in:

  * replace -- pick an indexed file; the upload goes into the same folder and the old
    file is moved to the upload history (so a renamed "-Reconciled" copy does not leave
    the old sheet listed beside it).
  * add     -- pick a department and an employee folder (existing, or a new
    `INITIALS_EMPID` one).

Every overwritten or replaced file is kept under `<import dir>/_history/uploads/<stamp>/`,
and every upload is appended to `<import dir>/_history/uploads/upload_log.jsonl`.
"""

import json
import os
import re
from datetime import datetime

import frappe
from frappe import _

from rndopsapp.legacy.auto_mapping import (
	AutoMappingError,
	_check_root,
	_read_state,
	get_import_dir,
	get_scan_root,
	queue_refresh,
)
from rndopsapp.legacy.importer import (
	PDF_FILE_RE,
	SOURCE_SYSTEMS,
	extract_code,
	pdf_employee_id,
)

UPLOAD_ROLES = ("staff, RnD", "System Manager")
EXCEL_EXTENSIONS = (".xls", ".xlsx", ".xlsm")
MAX_UPLOAD_BYTES = 25 * 1024 * 1024
MAX_NAME_LENGTH = 180
SEARCH_LIMIT = 40
RECENT_LIMIT = 25

# An employee folder is `<initials>_<employee id>` -- "ABK_936", "AD_2023PS0068",
# "C.Pal_1227", "L. Borbora_407". Only a new folder is checked against this; existing
# folders are accepted as they are, however they were named.
EMPLOYEE_FOLDER_RE = re.compile(r"^[A-Za-z][A-Za-z0-9. ]{0,40}_[A-Za-z0-9]{1,20}$")

# First bytes of the two Excel container formats: OLE2 (.xls) and ZIP (.xlsx / .xlsm).
OLE2_MAGIC = b"\xd0\xcf\x11\xe0\xa1\xb1\x1a\xe1"
ZIP_MAGIC = b"PK\x03\x04"


# ---------------------------------------------------------------------------------------
# Guards
# ---------------------------------------------------------------------------------------


def _require_uploader():
	frappe.only_for(UPLOAD_ROLES)


def _system(source_system):
	if source_system not in SOURCE_SYSTEMS:
		frappe.throw(_("Unknown legacy system {0}").format(source_system))
	return source_system


def _root(source_system):
	"""This system's PROJECT folder on this server, or a clear error."""
	root = get_scan_root(_system(source_system))
	if not root:
		frappe.throw(
			_(
				"{0} files are not stored on this server. Set legacy_file_backend to "
				"'local' and legacy_file_sources.{0}.root in site_config.json."
			).format(source_system)
		)
	try:
		_check_root(source_system, root)
	except AutoMappingError as exc:
		frappe.throw(str(exc))
	return os.path.realpath(root)


def _plain_name(value, what):
	"""A single path segment: no separators, no traversal, no hidden or lock files."""
	name = str(value or "").strip()
	if (
		not name
		or name in (".", "..")
		or "/" in name
		or "\\" in name
		or "\x00" in name
		or name.startswith((".", "~$"))
		or len(name) > MAX_NAME_LENGTH
	):
		frappe.throw(_("Invalid {0}: {1!r}").format(what, value))
	return name


def _inside(root, *parts):
	"""Join under `root`, refusing anything that resolves outside it."""
	path = os.path.realpath(os.path.join(root, *parts))
	if path != root and not path.startswith(root + os.sep):
		raise frappe.PermissionError
	return path


def _subdirs(path):
	try:
		return sorted(
			entry.name
			for entry in os.scandir(path)
			if entry.is_dir(follow_symlinks=False) and not entry.name.startswith(".")
		)
	except FileNotFoundError:
		return []


def _detect(file_name):
	"""What the importer will see in this name: a project number, a PDF account, or nothing."""
	code = extract_code(file_name)
	if code:
		return {"kind": "project", "project_code": code}
	if PDF_FILE_RE.search(file_name):
		employee_id = pdf_employee_id(file_name)
		if employee_id:
			return {"kind": "pdf", "pdf_employee_id": employee_id}
	return {"kind": "none"}


# ---------------------------------------------------------------------------------------
# History
# ---------------------------------------------------------------------------------------


def _history_dir():
	path = os.path.join(get_import_dir(), "_history", "uploads")
	os.makedirs(path, exist_ok=True)
	return path


def _system_slug(source_system):
	return re.sub(r"[^A-Za-z0-9]+", "_", source_system).strip("_")


def _back_up(source_system, root, path, stamp):
	"""Move `path` into the upload history and return where it went."""
	rel_path = os.path.relpath(path, root)
	target = os.path.join(_history_dir(), stamp, _system_slug(source_system), rel_path)
	os.makedirs(os.path.dirname(target), exist_ok=True)
	os.replace(path, target)
	return target


def _log(entry):
	with open(os.path.join(_history_dir(), "upload_log.jsonl"), "a", encoding="utf-8") as handle:
		handle.write(json.dumps(entry, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------------------


@frappe.whitelist()
def get_upload_targets(source_system):
	"""Departments and their employee folders under one system's PROJECT tree."""
	_require_uploader()
	root = _root(source_system)
	return {
		"source_system": source_system,
		"root": root,
		"departments": [
			{"name": department, "folders": _subdirs(os.path.join(root, department))}
			for department in _subdirs(root)
		],
	}


@frappe.whitelist()
def search_legacy_files(source_system, query):
	"""Indexed files of one system whose name, project number or employee id matches."""
	_require_uploader()
	_system(source_system)
	query = str(query or "").strip()
	if len(query) < 2:
		return []

	or_filters = [
		["file_name", "like", f"%{query}%"],
		["rel_path", "like", f"%{query}%"],
		["project_code", "like", f"%{re.sub(r'[^A-Za-z0-9]', '', query).upper()}%"],
	]
	if query.isdigit():
		or_filters.append(["emp_id", "=", int(query)])

	rows = frappe.get_all(
		"Legacy File Index",
		filters={"source_system": source_system},
		or_filters=or_filters,
		fields=["file_name", "rel_path", "project_code", "emp_id"],
		order_by="file_name asc",
		limit_page_length=SEARCH_LIMIT,
		ignore_permissions=True,
	)

	seen = set()
	results = []
	for row in rows:
		if row.rel_path in seen:
			continue
		seen.add(row.rel_path)
		parts = row.rel_path.split("/")
		results.append(
			{
				"file_name": row.file_name,
				"rel_path": row.rel_path,
				"project_code": row.project_code,
				"emp_id": row.emp_id,
				"department": parts[0] if len(parts) > 1 else "",
				"folder": "/".join(parts[1:-1]),
			}
		)
	return results


@frappe.whitelist(methods=["POST"])
def upload_legacy_excel(
	source_system,
	department=None,
	employee_folder=None,
	replace_rel_path=None,
	overwrite=0,
):
	"""Write one uploaded workbook into the PROJECT tree and queue an index refresh."""
	_require_uploader()
	root = _root(source_system)

	uploaded = frappe.request.files.get("file") if frappe.request else None
	if not uploaded:
		frappe.throw(_("No file was uploaded"))

	file_name = _plain_name(os.path.basename(uploaded.filename or ""), _("file name"))
	if not file_name.lower().endswith(EXCEL_EXTENSIONS):
		frappe.throw(_("Only Excel files (.xls, .xlsx, .xlsm) can be uploaded"))

	content = uploaded.stream.read(MAX_UPLOAD_BYTES + 1)
	if len(content) > MAX_UPLOAD_BYTES:
		frappe.throw(_("File is larger than {0} MB").format(MAX_UPLOAD_BYTES // (1024 * 1024)))
	if not content:
		frappe.throw(_("The uploaded file is empty"))
	if not content.startswith((OLE2_MAGIC, ZIP_MAGIC)):
		frappe.throw(_("{0} is not a valid Excel workbook").format(file_name))

	stamp = datetime.now().strftime("%Y%m%d-%H%M%S-") + frappe.generate_hash(length=4)
	replaced = None
	backed_up = []

	if replace_rel_path:
		# Replace mode: the folder comes from the file being replaced, which must be one
		# the index actually knows about in this system.
		if not frappe.db.exists(
			"Legacy File Index", {"source_system": source_system, "rel_path": replace_rel_path}
		):
			frappe.throw(_("{0} is not an indexed {1} file").format(replace_rel_path, source_system))
		old_path = _inside(root, replace_rel_path)
		target_dir = os.path.dirname(old_path)
		if not os.path.isdir(target_dir):
			frappe.throw(_("The folder of {0} no longer exists").format(replace_rel_path))
		replaced = replace_rel_path
	else:
		department = _plain_name(department, _("department"))
		employee_folder = _plain_name(employee_folder, _("employee folder"))
		department_dir = _inside(root, department)
		if not os.path.isdir(department_dir):
			frappe.throw(_("Department folder {0} does not exist").format(department))
		target_dir = _inside(root, department, employee_folder)
		if not os.path.isdir(target_dir):
			if not EMPLOYEE_FOLDER_RE.match(employee_folder):
				frappe.throw(
					_("A new employee folder must be named INITIALS_EMPID, e.g. ADutta_222 or ABK_936")
				)
			os.makedirs(target_dir)

	target = _inside(root, os.path.relpath(target_dir, root), file_name)

	if os.path.exists(target):
		if not (replaced or frappe.utils.cint(overwrite)):
			frappe.throw(
				_("{0} already exists in this folder. Tick 'Overwrite' to replace it.").format(file_name),
				frappe.DuplicateEntryError,
			)
		backed_up.append(_back_up(source_system, root, target, stamp))

	if replaced:
		old_path = _inside(root, replaced)
		if old_path != target and os.path.exists(old_path):
			backed_up.append(_back_up(source_system, root, old_path, stamp))

	# Written beside the target and renamed into place, so a reader never sees half a file.
	temp_path = f"{target}.uploading-{stamp}"
	try:
		with open(temp_path, "wb") as handle:
			handle.write(content)
		os.replace(temp_path, target)
	finally:
		if os.path.exists(temp_path):
			os.remove(temp_path)

	rel_path = os.path.relpath(target, root).replace(os.sep, "/")
	detected = _detect(file_name)
	entry = {
		"at": datetime.now().isoformat(timespec="seconds"),
		"user": frappe.session.user,
		"source_system": source_system,
		"rel_path": rel_path,
		"size": len(content),
		"replaced": replaced,
		"backed_up": backed_up,
		"detected": detected,
	}
	_log(entry)

	try:
		queue_refresh(force=True)
		refresh_queued = True
	except Exception:
		frappe.log_error(title="Legacy Excel upload: could not queue refresh")
		refresh_queued = False

	return {**entry, "refresh_queued": refresh_queued}


@frappe.whitelist()
def get_upload_status():
	"""Recent uploads and the state of the index refresh they trigger."""
	_require_uploader()
	import_dir = get_import_dir()
	state = _read_state(import_dir)

	recent = []
	log_path = os.path.join(import_dir, "_history", "uploads", "upload_log.jsonl")
	if os.path.isfile(log_path):
		with open(log_path, encoding="utf-8") as handle:
			lines = handle.readlines()[-RECENT_LIMIT:]
		for line in reversed(lines):
			try:
				recent.append(json.loads(line))
			except ValueError:
				continue

	roots = {}
	for system in SOURCE_SYSTEMS:
		roots[system] = get_scan_root(system)

	return {
		"import_dir": import_dir,
		"roots": roots,
		"last_success": state.get("last_success"),
		"last_error": state.get("last_error"),
		"recent": recent,
	}
