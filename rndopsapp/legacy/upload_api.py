"""Legacy Excel Explorer (Tools -> Legacy Excel Explorer): staff file manager for the
Proman / R&D OPS project Excel trees.

R&D staff used to manage these trees over RDP in Windows Explorer, dropping each evening's
workbooks into place. This module gives the same operations through Pragati, confined to
each system's PROJECT folder -- `legacy_file_sources.<system>.root` in site_config.json,
which in production is under `/home/prornd/pragati_EXCEL_migration`:

    <root>/<DEPARTMENT>/<INITIALS>_<EMPID>/<file>.xls

  * browse           -- list one folder (sub-folders + Excel files)
  * create_folder    -- a new department (top level) or employee folder (in a department)
  * upload           -- into an employee folder; same-name files only with `overwrite`
  * delete_file      -- moved to the upload history, never destroyed
  * delete_folder    -- only when empty
  * download_file    -- the raw workbook

Every change is logged to `<import dir>/_history/uploads/upload_log.jsonl`, every file it
displaces is kept under `<import dir>/_history/uploads/<stamp>/`, and every file change
calls `auto_mapping.queue_refresh()` so Legacy Records and My Old Project Excel follow.

Only "staff, RnD" and System Manager may call any of it.
"""

import json
import os
import re
from datetime import datetime

import frappe
from frappe import _

from rndopsapp.legacy.api import send_as_download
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

# Depth of a folder below PROJECT: 0 = PROJECT itself, 1 = department, 2 = employee.
DEPARTMENT_DEPTH = 1
EMPLOYEE_DEPTH = 2

# "BIOSCIENCES & BIOENGINEERING", "CENTRE FOR  INTELLIGENT CYBER PHYSICAL SYSTEMS".
DEPARTMENT_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 &().,'-]{1,99}$")
# "ABK_936", "AD_2023PS0068", "C.Pal_1227", "L. Borbora_407".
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


def _segments(path):
	"""A relative folder path ("DEPT/AB_12") as validated segments; "" is PROJECT itself."""
	raw = str(path or "").replace("\\", "/").strip("/")
	if not raw:
		return []
	return [_plain_name(part, _("folder")) for part in raw.split("/")]


def _inside(root, *parts):
	"""Join under `root`, refusing anything that resolves outside it."""
	path = os.path.realpath(os.path.join(root, *parts))
	if path != root and not path.startswith(root + os.sep):
		raise frappe.PermissionError
	return path


def _rel(root, path):
	rel = os.path.relpath(path, root)
	return "" if rel == "." else rel.replace(os.sep, "/")


def _is_excel(name):
	return name.lower().endswith(EXCEL_EXTENSIONS) and not name.startswith(("~$", "."))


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


def _folder_rule(depth):
	"""What a new folder created at this depth must look like, or None if none may be."""
	if depth == 0:
		return "department"
	if depth == DEPARTMENT_DEPTH:
		return "employee"
	return None


# ---------------------------------------------------------------------------------------
# History
# ---------------------------------------------------------------------------------------


def _history_dir():
	path = os.path.join(get_import_dir(), "_history", "uploads")
	os.makedirs(path, exist_ok=True)
	return path


def _system_slug(source_system):
	return re.sub(r"[^A-Za-z0-9]+", "_", source_system).strip("_")


def _stamp():
	return datetime.now().strftime("%Y%m%d-%H%M%S-") + frappe.generate_hash(length=4)


def _back_up(source_system, root, path, stamp):
	"""Move `path` into the upload history and return where it went."""
	target = os.path.join(_history_dir(), stamp, _system_slug(source_system), os.path.relpath(path, root))
	os.makedirs(os.path.dirname(target), exist_ok=True)
	os.replace(path, target)
	return target


def _log(action, source_system, rel_path, **extra):
	entry = {
		"at": datetime.now().isoformat(timespec="seconds"),
		"user": frappe.session.user,
		"action": action,
		"source_system": source_system,
		"rel_path": rel_path,
		**extra,
	}
	with open(os.path.join(_history_dir(), "upload_log.jsonl"), "a", encoding="utf-8") as handle:
		handle.write(json.dumps(entry, ensure_ascii=False) + "\n")
	return entry


def _read_log():
	log_path = os.path.join(get_import_dir(), "_history", "uploads", "upload_log.jsonl")
	if not os.path.isfile(log_path):
		return []
	entries = []
	with open(log_path, encoding="utf-8") as handle:
		for line in handle:
			try:
				entries.append(json.loads(line))
			except ValueError:
				continue
	return entries


def _created_folders(source_system):
	"""Folders this tool created (as they are named now) -- the only ones that may be renamed.

	Replays the change log: a create adds a path, a delete drops it, and a rename moves it
	and everything created beneath it. Folders that came with the legacy trees are never in
	here, so their names -- which the old systems and the index depend on -- stay fixed.
	"""
	created = set()
	for entry in _read_log():
		if entry.get("source_system") != source_system:
			continue
		action = entry.get("action")
		path = entry.get("rel_path")
		if action == "create_folder":
			created.add(path)
		elif action == "delete_folder":
			created.discard(path)
		elif action == "rename_folder":
			old = entry.get("old_rel_path")
			created = {
				path + item[len(old):] if item == old or item.startswith(old + "/") else item
				for item in created
			}
	return created


def _check_folder_name(name, depth):
	"""Validate (and normalise) a folder name for the level it sits at."""
	rule = _folder_rule(depth)
	if rule == "department":
		if not DEPARTMENT_RE.match(name):
			frappe.throw(_("A department folder name may use letters, digits, spaces and & ( ) . , ' -"))
		return name.upper()
	if rule == "employee":
		if not EMPLOYEE_FOLDER_RE.match(name):
			frappe.throw(_("An employee folder must be named INITIALS_EMPID, e.g. ADutta_222 or ABK_936"))
		return name
	frappe.throw(_("Folders go two levels deep: Department, then INITIALS_EMPID"))


def _contains_excel(path):
	for _current, _dirs, files in os.walk(path):
		if any(_is_excel(name) for name in files):
			return True
	return False


def _queue_refresh():
	try:
		queue_refresh(force=True)
		return True
	except Exception:
		frappe.log_error(title="Legacy Excel Explorer: could not queue refresh")
		return False


# ---------------------------------------------------------------------------------------
# Pragati links
# ---------------------------------------------------------------------------------------


def _pragati_links(source_system, files):
	"""rel_path -> [{registration, project_no, via}] for the Pragati projects a file feeds.

	Two routes in, mirroring what Legacy Records shows:

	  * "mapping" -- the file is listed on a migrated project's Legacy Project Mapping.
	    The mapping is named after its Project Registration (the "ref" number). One
	    workbook can sit on several mappings, since project_no is not unique in Pragati.
	  * "pdf"     -- a Professional Development Fund workbook, linked to the PDF project
	    whose employee id is in its name.

	`files` is [(rel_path, detected)]. The project number is read live from Project
	Registration, so a renumbered project shows its current number.
	"""
	links = {}
	rel_paths = [rel_path for rel_path, _detected in files]

	if rel_paths:
		rows = frappe.db.sql(
			"""
			select f.rel_path, m.name as registration,
				coalesce(nullif(pr.project_no, ''), m.pragati_project_no) as project_no
			from `tabLegacy Project File` f
			join `tabLegacy Project Mapping` m on m.name = f.parent
			left join `tabProject Registration` pr on pr.name = m.name
			where m.source_system = %(system)s and f.rel_path in %(paths)s
			order by m.name
			""",
			{"system": source_system, "paths": tuple(rel_paths)},
			as_dict=True,
		)
		for row in rows:
			links.setdefault(row.rel_path, []).append(
				{"registration": row.registration, "project_no": row.project_no, "via": "mapping"}
			)

	pdf_ids = {
		str(detected["pdf_employee_id"])
		for _rel_path, detected in files
		if detected.get("kind") == "pdf"
	}
	if pdf_ids:
		projects = frappe.db.sql(
			"""
			select name, project_no,
				case when overhead_fund_type = 'PDF' then overhead_scope_id
					else pdf_employee_id end as employee_id
			from `tabProject Registration`
			where (overhead_fund_type = 'PDF' and overhead_scope_id in %(ids)s)
				or (ifnull(overhead_fund_type, '') = '' and is_pdf_project = 1
					and pdf_employee_id in %(ids)s)
			order by name
			""",
			{"ids": tuple(pdf_ids)},
			as_dict=True,
		)
		by_employee = {}
		for project in projects:
			by_employee.setdefault(str(project.employee_id).strip(), []).append(project)
		for rel_path, detected in files:
			if detected.get("kind") != "pdf":
				continue
			for project in by_employee.get(str(detected["pdf_employee_id"]), []):
				links.setdefault(rel_path, []).append(
					{"registration": project.name, "project_no": project.project_no, "via": "pdf"}
				)

	return links


# ---------------------------------------------------------------------------------------
# Browse / search
# ---------------------------------------------------------------------------------------


@frappe.whitelist()
def browse(source_system, path=""):
	"""One folder of a system's PROJECT tree: its sub-folders and Excel files."""
	_require_uploader()
	root = _root(source_system)
	segments = _segments(path)
	folder = _inside(root, *segments)
	if not os.path.isdir(folder):
		frappe.throw(_("Folder not found: {0}").format("/".join(segments)), frappe.DoesNotExistError)

	entries = []
	hidden = 0
	for entry in os.scandir(folder):
		if entry.name.startswith((".", "~$")) or ".uploading-" in entry.name:
			continue
		try:
			stat = entry.stat(follow_symlinks=False)
		except OSError:
			continue
		if entry.is_dir(follow_symlinks=False):
			try:
				children = sum(1 for child in os.scandir(entry.path) if not child.name.startswith("."))
			except OSError:
				children = 0
			entries.append(
				{
					"name": entry.name,
					"type": "folder",
					"modified": datetime.fromtimestamp(stat.st_mtime).isoformat(timespec="seconds"),
					"items": children,
				}
			)
		elif entry.is_file(follow_symlinks=False) and _is_excel(entry.name):
			entries.append(
				{
					"name": entry.name,
					"type": "file",
					"size": stat.st_size,
					"modified": datetime.fromtimestamp(stat.st_mtime).isoformat(timespec="seconds"),
					"detected": _detect(entry.name),
				}
			)
		else:
			hidden += 1

	entries.sort(key=lambda item: (item["type"] != "folder", item["name"].lower()))
	depth = len(segments)

	def rel_of(name):
		return "/".join([*segments, name])

	created = _created_folders(source_system)
	for item in entries:
		if item["type"] == "folder":
			item["renamable"] = rel_of(item["name"]) in created

	links = _pragati_links(
		source_system,
		[(rel_of(item["name"]), item["detected"]) for item in entries if item["type"] == "file"],
	)
	for item in entries:
		if item["type"] == "file":
			item["pragati"] = links.get(rel_of(item["name"]), [])

	return {
		"source_system": source_system,
		"root": root,
		"path": "/".join(segments),
		"depth": depth,
		"can_upload": depth >= EMPLOYEE_DEPTH,
		"new_folder": _folder_rule(depth),
		"entries": entries,
		"hidden_count": hidden,
	}


@frappe.whitelist()
def list_departments(source_system):
	"""Top-level department folders, for the navigation pane."""
	_require_uploader()
	root = _root(source_system)
	return sorted(
		entry.name
		for entry in os.scandir(root)
		if entry.is_dir(follow_symlinks=False) and not entry.name.startswith(".")
	)


def _files_for_pragati_query(source_system, query):
	"""Index rows reached through a Pragati project number or Project Registration name."""
	registrations = frappe.get_all(
		"Project Registration",
		or_filters=[["project_no", "like", f"%{query}%"], ["name", "like", f"%{query}%"]],
		fields=["name", "is_pdf_project", "pdf_employee_id", "overhead_fund_type", "overhead_scope_id"],
		limit_page_length=SEARCH_LIMIT,
		ignore_permissions=True,
	)
	if not registrations:
		return []

	rel_paths = frappe.get_all(
		"Legacy Project File",
		filters={"parent": ["in", [row.name for row in registrations]], "parenttype": "Legacy Project Mapping"},
		pluck="rel_path",
		ignore_permissions=True,
	)
	pdf_ids = set()
	for row in registrations:
		if str(row.overhead_fund_type or "").upper() == "PDF":
			scope = row.overhead_scope_id
		elif row.is_pdf_project:
			scope = row.pdf_employee_id
		else:
			continue
		if str(scope or "").strip().isdigit():
			pdf_ids.add(int(str(scope).strip()))

	or_filters = []
	if rel_paths:
		or_filters.append(["rel_path", "in", rel_paths])
	if pdf_ids:
		or_filters.append(["project_code", "in", [f"PDF{emp}" for emp in pdf_ids]])
	if not or_filters:
		return []

	return frappe.get_all(
		"Legacy File Index",
		filters={"source_system": source_system},
		or_filters=or_filters,
		fields=["file_name", "rel_path", "project_code", "emp_id"],
		order_by="file_name asc",
		limit_page_length=SEARCH_LIMIT,
		ignore_permissions=True,
	)


@frappe.whitelist()
def search_legacy_files(source_system, query):
	"""Indexed files matching a file name, old project number, employee id, or a Pragati
	project number / Project Registration name of the project they were migrated into."""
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

	rows = _files_for_pragati_query(source_system, query) + frappe.get_all(
		"Legacy File Index",
		filters={"source_system": source_system},
		or_filters=or_filters,
		fields=["file_name", "rel_path", "project_code", "emp_id"],
		order_by="file_name asc",
		limit_page_length=SEARCH_LIMIT,
		ignore_permissions=True,
	)

	seen = set()
	unique = []
	for row in rows:
		if row.rel_path not in seen:
			seen.add(row.rel_path)
			unique.append(row)
	unique = unique[:SEARCH_LIMIT]

	links = _pragati_links(
		source_system,
		[(row.rel_path, _detect(row.file_name)) for row in unique],
	)
	return [
		{
			"file_name": row.file_name,
			"rel_path": row.rel_path,
			"folder": row.rel_path.rsplit("/", 1)[0] if "/" in row.rel_path else "",
			"project_code": row.project_code,
			"emp_id": row.emp_id,
			"pragati": links.get(row.rel_path, []),
		}
		for row in unique
	]


# ---------------------------------------------------------------------------------------
# Changes
# ---------------------------------------------------------------------------------------


@frappe.whitelist(methods=["POST"])
def create_folder(source_system, path, name):
	"""A new department (at the top) or employee folder (inside a department)."""
	_require_uploader()
	root = _root(source_system)
	segments = _segments(path)
	parent = _inside(root, *segments)
	if not os.path.isdir(parent):
		frappe.throw(_("Folder not found: {0}").format("/".join(segments)))

	name = _check_folder_name(_plain_name(name, _("folder name")), len(segments))

	target = _inside(root, *segments, name)
	if os.path.exists(target):
		frappe.throw(_("{0} already exists").format(name), frappe.DuplicateEntryError)
	# A department differing only in case would split one department's files in two.
	if any(existing.lower() == name.lower() for existing in os.listdir(parent)):
		frappe.throw(_("A folder named {0} already exists (different capitalisation)").format(name))

	os.makedirs(target)
	rel_path = _rel(root, target)
	return _log("create_folder", source_system, rel_path)


@frappe.whitelist(methods=["POST"])
def rename_folder(source_system, rel_path, new_name):
	"""Rename a folder this tool created (a mistyped department or employee folder).

	Folders that came with the legacy trees cannot be renamed: the old systems and the
	file index address files by those paths.
	"""
	_require_uploader()
	root = _root(source_system)
	segments = _segments(rel_path)
	if not segments:
		frappe.throw(_("The PROJECT folder itself cannot be renamed"))
	old_path = _inside(root, *segments)
	if not os.path.isdir(old_path):
		frappe.throw(_("Folder not found: {0}").format(rel_path), frappe.DoesNotExistError)

	old_rel = _rel(root, old_path)
	if old_rel not in _created_folders(source_system):
		frappe.throw(
			_("Only folders created in Legacy Excel Explorer can be renamed. {0} came with the legacy files.").format(
				segments[-1]
			)
		)

	new_name = _check_folder_name(_plain_name(new_name, _("folder name")), len(segments) - 1)
	if new_name == segments[-1]:
		frappe.throw(_("The new name is the same as the current one"))

	parent = os.path.dirname(old_path)
	new_path = _inside(root, *segments[:-1], new_name)
	# A case-only change ("Ad_1" -> "AD_1") is the same folder; anything else must be free.
	if any(
		existing.lower() == new_name.lower() and existing != segments[-1]
		for existing in os.listdir(parent)
	):
		frappe.throw(_("A folder named {0} already exists").format(new_name), frappe.DuplicateEntryError)

	os.rename(old_path, new_path)
	entry = _log("rename_folder", source_system, _rel(root, new_path), old_rel_path=old_rel)
	refresh_queued = _queue_refresh() if _contains_excel(new_path) else False
	return {**entry, "refresh_queued": refresh_queued}


@frappe.whitelist(methods=["POST"])
def upload_legacy_excel(source_system, path, overwrite=0):
	"""Write one uploaded workbook into an employee folder and queue an index refresh."""
	_require_uploader()
	root = _root(source_system)
	segments = _segments(path)
	if len(segments) < EMPLOYEE_DEPTH:
		frappe.throw(_("Open an employee folder (Department / INITIALS_EMPID) to upload into"))
	folder = _inside(root, *segments)
	if not os.path.isdir(folder):
		frappe.throw(_("Folder not found: {0}").format("/".join(segments)))

	uploaded = frappe.request.files.get("file") if frappe.request else None
	if not uploaded:
		frappe.throw(_("No file was uploaded"))

	file_name = _plain_name(os.path.basename(uploaded.filename or ""), _("file name"))
	if not _is_excel(file_name):
		frappe.throw(_("Only Excel files (.xls, .xlsx, .xlsm) can be uploaded"))

	content = uploaded.stream.read(MAX_UPLOAD_BYTES + 1)
	if len(content) > MAX_UPLOAD_BYTES:
		frappe.throw(_("File is larger than {0} MB").format(MAX_UPLOAD_BYTES // (1024 * 1024)))
	if not content:
		frappe.throw(_("The uploaded file is empty"))
	if not content.startswith((OLE2_MAGIC, ZIP_MAGIC)):
		frappe.throw(_("{0} is not a valid Excel workbook").format(file_name))

	target = _inside(root, *segments, file_name)
	stamp = _stamp()
	backed_up = None
	if os.path.exists(target):
		if not frappe.utils.cint(overwrite):
			frappe.throw(
				_("{0} already exists in this folder").format(file_name), frappe.DuplicateEntryError
			)
		backed_up = _back_up(source_system, root, target, stamp)

	# Written beside the target and renamed into place, so a reader never sees half a file.
	temp_path = f"{target}.uploading-{stamp}"
	try:
		with open(temp_path, "wb") as handle:
			handle.write(content)
		os.replace(temp_path, target)
	finally:
		if os.path.exists(temp_path):
			os.remove(temp_path)

	entry = _log(
		"upload",
		source_system,
		_rel(root, target),
		size=len(content),
		replaced=bool(backed_up),
		backed_up=backed_up,
		detected=_detect(file_name),
	)
	return {**entry, "refresh_queued": _queue_refresh()}


@frappe.whitelist(methods=["POST"])
def delete_file(source_system, rel_path):
	"""Move one Excel file out of the tree into the upload history."""
	_require_uploader()
	root = _root(source_system)
	segments = _segments(rel_path)
	if not segments:
		frappe.throw(_("rel_path is required"))
	target = _inside(root, *segments)
	if not (os.path.isfile(target) and _is_excel(segments[-1])):
		frappe.throw(_("File not found: {0}").format(rel_path), frappe.DoesNotExistError)

	backed_up = _back_up(source_system, root, target, _stamp())
	entry = _log("delete_file", source_system, _rel(root, target), backed_up=backed_up)
	return {**entry, "refresh_queued": _queue_refresh()}


@frappe.whitelist(methods=["POST"])
def delete_folder(source_system, rel_path):
	"""Remove an empty folder -- a mistyped new department or employee folder."""
	_require_uploader()
	root = _root(source_system)
	segments = _segments(rel_path)
	if not segments:
		frappe.throw(_("The PROJECT folder itself cannot be deleted"))
	target = _inside(root, *segments)
	if not os.path.isdir(target):
		frappe.throw(_("Folder not found: {0}").format(rel_path), frappe.DoesNotExistError)
	if os.listdir(target):
		frappe.throw(_("{0} is not empty. Only empty folders can be deleted.").format(segments[-1]))

	os.rmdir(target)
	return _log("delete_folder", source_system, _rel(root, target))


@frappe.whitelist()
def download_file(source_system, rel_path):
	"""Stream one Excel file from the tree."""
	_require_uploader()
	root = _root(source_system)
	segments = _segments(rel_path)
	if not segments:
		frappe.throw(_("rel_path is required"))
	target = _inside(root, *segments)
	if not (os.path.isfile(target) and _is_excel(segments[-1])):
		frappe.throw(_("File not found: {0}").format(rel_path), frappe.DoesNotExistError)
	with open(target, "rb") as handle:
		send_as_download(segments[-1], handle.read())


@frappe.whitelist()
def get_upload_status():
	"""Recent changes and the state of the index refresh they trigger."""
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

	return {
		"import_dir": import_dir,
		"roots": {system: get_scan_root(system) for system in SOURCE_SYSTEMS},
		"last_success": state.get("last_success"),
		"last_error": state.get("last_error"),
		"recent": recent,
	}
