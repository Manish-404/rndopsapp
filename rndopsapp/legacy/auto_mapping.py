"""Regenerates the three legacy-import workbooks and re-imports them, unattended.

This is the in-app, server-side replacement for running two desktop scripts by hand
(`generate_final_excels.py` + `generate_pragati_migration_mapping.py` in the
`merging_excel_2_pi_on_pragati_empInitials` toolset) and then `bench import-legacy-mapping`.
It produces the exact workbooks `importer.py` already reads:

    PROJECT_Excel_Info.xlsx                   index of the Proman tree
    RNDOPS_PROJECTS_REMOTE_Excel_Info.xlsx    index of the R&D OPS tree
    Pragati_Migration_Mapping.xlsx            old project <-> Pragati project

Everything environment-specific comes from `site_config.json`, so the same code runs on a
developer's bench and on the production Pragati server:

    "legacy_import_dir":    where the workbooks are written (and read back by the importer)
    "legacy_file_sources":  {"Proman": {"root": ".../PROJECT"},
                             "R&D OPS": {"root": ".../RNDOPS_PROJECTS_REMOTE/PROJECT"}}
    "legacy_db_sources":    optional -- the old systems' databases (see db_source.py)
    "legacy_scan_roots":    optional -- override the folder to scan for one system
    "legacy_auto_refresh":  optional -- set 0 to switch the scheduled run off

Design points worth knowing before changing anything:

  * The old systems' databases are optional. With them, every old project is read live
    through `vw_project_summary`. Without them (the Pragati server may not host them), the
    previous `Pragati_Migration_Mapping.xlsx` is used as the snapshot of old projects and
    only the Pragati side is refreshed. A first-ever run with neither has nothing to match.
  * Matching is the same exact-title, one-to-one assignment as the desktop script -- see
    `build_mapping`. There is deliberately no fuzzy fallback.
  * A run is skipped when neither the file trees nor the Pragati projects changed since the
    last success (and the last success is under MAX_AGE_HOURS old), so the 30-minute
    scheduler tick costs one directory walk.
  * Workbooks are written to a temp file and renamed into place, so the importer never reads
    a half-written file, and the previous versions are kept under `_history/`.
"""

import json
import os
import re
import shutil
import time
from datetime import datetime

import frappe
import openpyxl
from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

from rndopsapp.legacy.db_source import (
	EXCLUDED_LEGACY_STATUSES,
	VIEW_NAME,
	LegacyDbError,
	_run_query,
	is_configured,
)
from rndopsapp.legacy.importer import (
	INDEX_SHEET,
	MAPPING_SHEET,
	SOURCE_SYSTEMS,
	excluded_project_codes,
	extract_code,
	import_legacy_mapping,
)
from rndopsapp.legacy.importer_api import DEFAULT_FILENAMES
from rndopsapp.legacy.my_api import CACHE_PREFIX

MAPPING_FILE, PROMAN_INDEX_FILE, RNDOPS_INDEX_FILE = DEFAULT_FILENAMES
INDEX_FILES = {"Proman": PROMAN_INDEX_FILE, "R&D OPS": RNDOPS_INDEX_FILE}

NEW_PROJECTS_SHEET = "New Projects Not In Old Systems"
STATE_FILE = ".legacy_auto_refresh.json"
LOCK_FILE = ".legacy_auto_refresh.lock"
HISTORY_DIR = "_history"
HISTORY_KEEP = 3

# Even when nothing on disk changed, redo the run this often: the old systems' databases and
# the Pragati user list are not part of the change signature.
MAX_AGE_HOURS = 24
JOB_ID = "rndopsapp-legacy-auto-refresh"
JOB_TIMEOUT = 30 * 60

EXCEL_EXTENSIONS = (".xls", ".xlsx")

MATCH_BY_EMP_ID_AND_TITLE = (0, "PI Employee ID + Exact Title")
MATCH_BY_TITLE = (1, "Exact Title Only")

INDEX_COLUMNS = [
	"Excel File Name",
	"Project Number",
	"Folder Path",
	"Department Name",
	"Dept Code",
	"Type Code",
	"Agency Code",
	"Serial",
	"Sub Folder Name",
	"Employee Initials",
	"Employee ID",
	"Pragati Employee Initials",
	"Pragati Employee ID",
]

MAPPING_COLUMNS = [
	"Source System",
	"Old Project Number",
	"Old Dept Code",
	"Old Type Code",
	"Old Agency Code",
	"Old Serial",
	"Old Project Title",
	"Old PI Employee ID",
	"Old PI Name",
	"Old Status",
	"Migrated to Pragati",
	"Pragati Project No",
	"Pragati Project Title",
	"Pragati PI Employee ID",
	"Pragati PI Name",
	"Pragati Workflow State",
	"Match Method",
]

NEW_PROJECT_COLUMNS = [
	"Pragati Project No",
	"Pragati Project Title",
	"Pragati PI Employee ID",
	"Pragati PI Name",
	"Pragati Workflow State",
]

CENTERED_INDEX_COLUMNS = {
	"Project Number",
	"Dept Code",
	"Type Code",
	"Agency Code",
	"Serial",
	"Sub Folder Name",
	"Employee Initials",
	"Employee ID",
	"Pragati Employee Initials",
	"Pragati Employee ID",
}


# ---------------------------------------------------------------------------------------
# Paths and configuration
# ---------------------------------------------------------------------------------------


class AutoMappingError(Exception):
	pass


def get_scan_root(source_system):
	"""Folder to walk for one system, or None when its files are not on this machine.

	Both trees must be directories named `PROJECT`: `importer._rel_path` cuts every stored
	path at its last `/PROJECT/` segment, which is also what the Tomcat servers serve.
	"""
	override = (frappe.conf.get("legacy_scan_roots") or {}).get(source_system)
	if override:
		return override

	config = (frappe.conf.get("legacy_file_sources") or {}).get(source_system) or {}
	backend = config.get("backend") or frappe.conf.get("legacy_file_backend") or "http"
	if backend == "local" and config.get("root"):
		return config["root"]

	# Nothing configured for this system: use the standard migration folder if present.
	if not config:
		return discovered_root(source_system)
	return None


# Standard layout of the migration folder, the same on every server:
#   <base>/PROJECT                            Proman
#   <base>/RNDOPS_PROJECTS_REMOTE/PROJECT     R&D OPS
MIGRATION_DIR_NAME = "pragati_EXCEL_migration"
_SYSTEM_SUBPATH = {"Proman": ("PROJECT",), "R&D OPS": ("RNDOPS_PROJECTS_REMOTE", "PROJECT")}


def get_migration_base():
	"""The `pragati_EXCEL_migration` folder on this server, or None.

	Order: `legacy_base_dir` in site_config, the PRAGATI_EXCEL_DIR environment variable,
	`~/pragati_EXCEL_migration` of the user running the bench, then any
	`/home/*/pragati_EXCEL_migration` (e.g. /home/prornd, /home/rndadmin).
	"""
	import glob

	candidates = [
		frappe.conf.get("legacy_base_dir"),
		os.environ.get("PRAGATI_EXCEL_DIR"),
		os.path.join(os.path.expanduser("~"), MIGRATION_DIR_NAME),
	]
	candidates += sorted(glob.glob(os.path.join("/home", "*", MIGRATION_DIR_NAME)))
	for base in candidates:
		if base and os.path.isdir(os.path.join(base, "PROJECT")):
			return base
	return None


def discovered_root(source_system):
	base = get_migration_base()
	subpath = _SYSTEM_SUBPATH.get(source_system)
	if not base or not subpath:
		return None
	root = os.path.join(base, *subpath)
	return root if os.path.isdir(root) else None


def get_import_dir():
	"""Where the workbooks live: `legacy_import_dir`, else beside the Proman tree, else the site."""
	configured = frappe.conf.get("legacy_import_dir")
	if configured:
		return configured

	proman_root = get_scan_root("Proman")
	if proman_root:
		return os.path.dirname(os.path.normpath(proman_root))

	return frappe.get_site_path("private", "legacy_import")


def _workbook_paths(directory):
	return {
		"mapping": os.path.join(directory, MAPPING_FILE),
		"Proman": os.path.join(directory, PROMAN_INDEX_FILE),
		"R&D OPS": os.path.join(directory, RNDOPS_INDEX_FILE),
	}


def _check_root(source_system, root):
	if not os.path.isdir(root):
		raise AutoMappingError(f"{source_system}: folder not found: {root}")
	if os.path.basename(os.path.normpath(root)) != "PROJECT":
		raise AutoMappingError(
			f"{source_system}: scan root must be a folder named PROJECT, got {root!r} "
			f"(the importer derives every file's path from its '/PROJECT/' segment)"
		)


# ---------------------------------------------------------------------------------------
# Project number decoding (display copy -- the importer keeps the padding, this one drops it)
# ---------------------------------------------------------------------------------------


def decode_for_display(code):
	"""Six slots of a project number, padding `X`s stripped, or {} when malformed.

	The regex itself is `importer.extract_code`, so the three copies of the decoder cannot
	drift apart on what counts as a project number. The trailing slots are anchored to the
	end of the string because PI initials are 3 characters in a minority of codes.
	"""
	found = extract_code(code)
	if not found:
		return {}

	emp_id, serial = found[11:16], found[-3:]
	if not (emp_id.isdigit() and serial.isdigit()):
		return {}

	return {
		"dept": found[0:4].lstrip("X"),
		"type_code": found[4:7],
		"agency": found[7:11].lstrip("X"),
		"emp_id": int(emp_id),
		"pi_initials": found[16:-3].lstrip("X"),
		"serial": int(serial),
	}


# ---------------------------------------------------------------------------------------
# File-tree indexing  (== generate_final_excels.py)
# ---------------------------------------------------------------------------------------


def normalize_id(value):
	if value is None:
		return ""
	text = str(value).strip()
	if text.endswith(".0"):
		text = text[:-2]
	return str(int(text)) if text.isdigit() else text


def employee_info(parts):
	"""(sub-folder name, initials, employee id) from the path segments, first match wins.

	  ABK_936 / ABK-1330 -> initials + numeric id;   VD_ -> initials only;
	  ABC_2017PS0068     -> initials + non-numeric suffix.
	"""
	for part in parts:
		match = re.fullmatch(r"([A-Za-z]+)_(\d+)", part) or re.fullmatch(r"([A-Za-z]+)-(\d+)", part)
		if match:
			return part, match.group(1), match.group(2)

		match = re.fullmatch(r"([A-Za-z]+)_$", part)
		if match:
			return part, match.group(1), ""

		match = re.fullmatch(r"([A-Za-z]+)_([A-Za-z0-9]+)", part)
		if match:
			return part, match.group(1), match.group(2)

	return "", "", ""


def load_pragati_employee_lookups():
	"""(by employee id, by initials) -> (initials, employee id), from the site's own users.

	Informational columns only -- nothing downstream joins on them. Employee id is tried
	first and initials second, and the first user wins a clash, as in the desktop script.
	"""
	by_id, by_initials = {}, {}
	try:
		rows = frappe.db.sql(
			"SELECT employee_id, pi_initials FROM `tabUser` ORDER BY name", as_dict=True
		)
	except Exception:
		return by_id, by_initials

	for row in rows:
		raw_id = str(row.get("employee_id") or "").strip()
		raw_initials = str(row.get("pi_initials") or "").strip()
		clean_id = normalize_id(raw_id)
		clean_initials = raw_initials.upper()
		result = (raw_initials, raw_id[:-2] if raw_id.endswith(".0") else raw_id)

		if clean_id and clean_id not in by_id:
			by_id[clean_id] = result
		if clean_initials and clean_initials not in by_initials:
			by_initials[clean_initials] = result

	return by_id, by_initials


def _iter_excel_dirs(root):
	"""(directory, [excel file names]) for every folder under `root`, in a stable order."""
	for current, dirs, files in os.walk(root):
		dirs.sort()
		excel_files = sorted(
			name
			for name in files
			if name.lower().endswith(EXCEL_EXTENSIONS) and not name.startswith("~$")
		)
		if excel_files:
			yield current, excel_files


def tree_signature(root):
	"""Cheap fingerprint of one tree: file count, newest mtime, total bytes."""
	count, newest, size = 0, 0, 0
	for current, excel_files in _iter_excel_dirs(root):
		for name in excel_files:
			try:
				stat = os.stat(os.path.join(current, name))
			except OSError:
				continue
			count += 1
			size += stat.st_size
			newest = max(newest, int(stat.st_mtime))
	return [count, newest, size]


def build_file_index(root, lookups, excluded_codes, stats):
	"""One record per Excel file under `root`, skipping dead (cancelled/rejected) projects."""
	by_id, by_initials = lookups
	records = []

	for current, excel_files in _iter_excel_dirs(root):
		relative = os.path.relpath(current, root)
		parts = [] if relative == "." else relative.split(os.sep)
		department = parts[0] if parts else ""
		sub_folder, initials, emp_id = employee_info(parts)

		clean_id = str(int(emp_id)) if emp_id.isdigit() else emp_id
		clean_initials = initials.strip().upper()
		pragati_initials = pragati_id = ""
		if clean_id and clean_id in by_id:
			pragati_initials, pragati_id = by_id[clean_id]
		elif clean_initials and clean_initials in by_initials:
			pragati_initials, pragati_id = by_initials[clean_initials]

		for file_name in excel_files:
			code = extract_code(file_name)
			if code and code in excluded_codes:
				stats["skipped_cancelled_rejected"] += 1
				continue
			if not code:
				stats["files_without_code"] += 1
			if not parts:
				# Sits directly in PROJECT/: the importer cannot derive a path for it.
				stats["files_in_root_folder"] += 1

			slots = decode_for_display(code)
			records.append(
				{
					"Excel File Name": file_name,
					"Project Number": code,
					"Folder Path": current,
					"Department Name": department,
					"Dept Code": slots.get("dept", ""),
					"Type Code": slots.get("type_code", ""),
					"Agency Code": slots.get("agency", ""),
					"Serial": slots.get("serial", ""),
					"Sub Folder Name": sub_folder,
					"Employee Initials": initials,
					"Employee ID": emp_id,
					"Pragati Employee Initials": pragati_initials,
					"Pragati Employee ID": pragati_id,
				}
			)

	return records


# ---------------------------------------------------------------------------------------
# Old projects  (== generate_pragati_migration_mapping.py: fetch_old_projects)
# ---------------------------------------------------------------------------------------


def normalize_title(value):
	return re.sub(r"\s+", " ", str(value)).strip() if value is not None else ""


def title_key(value):
	"""Comparison key for exact matching: case, whitespace and one import artifact only.

	Some Pragati titles arrive wrapped in double quotes with a stray backslash inside, e.g.
	`"Micro vibration control of spacecraft reaction \\ wheel ..."`. That is how the row was
	entered, not part of the title, so it is scrubbed -- the rest still has to agree
	character for character.
	"""
	text = re.sub(r"\\\s*", " ", str(value or ""))
	return normalize_title(text.strip().strip('"')).casefold()


def format_pi(name, email):
	"""'adutta (Anjan Dutta)', degrading gracefully when either piece is missing."""
	name = str(name).strip() if name and str(name).strip().lower() != "nan" else ""
	email = str(email).strip() if email and str(email).strip().lower() != "nan" else ""
	username = email.split("@")[0] if email else ""
	if username and name:
		return f"{username} ({name})"
	return username or name


def _old_project(source_system, number, title, emp_id, pi_display, status):
	slots = decode_for_display(number)
	return {
		"Source System": source_system,
		"Old Project Number": number,
		"Old Dept Code": slots.get("dept", ""),
		"Old Type Code": slots.get("type_code", ""),
		"Old Agency Code": slots.get("agency", ""),
		"Old Serial": slots.get("serial", ""),
		"Old Project Title": title,
		"Old PI Employee ID": emp_id,
		"Old PI Name": pi_display,
		"Old Status": status,
	}


def fetch_old_projects_from_db(source_system, warnings):
	"""Live old projects from `vw_project_summary`, one per project number.

	A project number carries several submission/revision rows. It is dropped only when
	every row is cancelled/rejected (a resubmission after a cancellation is a new row against
	the same number); of the live rows, the kept one is Approved first, then the longest
	title, then the latest verdict date.
	"""
	rows = _run_query(
		source_system,
		"SELECT `refNum`, `projectNumber`, `empId`, `projectTitle`, `piName`, `piEmail`, "
		"`projectStatus`, `verdictDate` "
		f"FROM `{VIEW_NAME}` WHERE `projectNumber` IS NOT NULL AND TRIM(`projectNumber`) <> ''",
	)

	by_number = {}
	for row in rows:
		by_number.setdefault(str(row["projectNumber"]).strip(), []).append(row)

	def rank(row):
		status = str(row.get("projectStatus") or "").strip()
		verdict = row.get("verdictDate")
		return (
			status == "Approved",
			len(normalize_title(row.get("projectTitle"))),
			verdict.toordinal() if verdict else 0,
			str(row.get("refNum") or "").zfill(12),
		)

	projects, dropped = [], 0
	for number, group in by_number.items():
		alive = [
			r for r in group if str(r.get("projectStatus") or "").strip() not in EXCLUDED_LEGACY_STATUSES
		]
		if not alive:
			dropped += 1
			continue
		best = max(alive, key=rank)
		projects.append(
			(
				rank(best),
				_old_project(
					source_system,
					number,
					normalize_title(best.get("projectTitle")),
					normalize_id(best.get("empId")),
					format_pi(best.get("piName"), best.get("piEmail")),
					best.get("projectStatus"),
				),
			)
		)

	# Same order the desktop script matched in: best rows first, so ties resolve identically.
	projects.sort(key=lambda item: item[0], reverse=True)
	if dropped:
		warnings.append(f"{source_system}: {dropped} cancelled/rejected project numbers left out.")
	return [project for _, project in projects]


def read_snapshot(mapping_path):
	"""Old-project rows of the previous mapping workbook, grouped by source system.

	Also accepts the `_updated.xlsx` name the desktop script falls back to when the file
	is open in Excel -- that copy is often the one that gets carried to a server.
	"""
	snapshot = {system: [] for system in SOURCE_SYSTEMS}
	if not os.path.isfile(mapping_path):
		mapping_path = mapping_path.replace(".xlsx", "_updated.xlsx")
	if not os.path.isfile(mapping_path):
		return snapshot

	book = openpyxl.load_workbook(mapping_path, read_only=True, data_only=True)
	try:
		if MAPPING_SHEET not in book.sheetnames:
			return snapshot
		rows = book[MAPPING_SHEET].iter_rows(values_only=True)
		headers = [str(h).strip() if h is not None else "" for h in next(rows, [])]
		for values in rows:
			row = dict(zip(headers, values))
			system = str(row.get("Source System") or "").strip()
			if system in snapshot and row.get("Old Project Number"):
				snapshot[system].append(
					_old_project(
						system,
						str(row["Old Project Number"]).strip(),
						normalize_title(row.get("Old Project Title")),
						normalize_id(row.get("Old PI Employee ID")),
						row.get("Old PI Name") or "",
						row.get("Old Status"),
					)
				)
	finally:
		book.close()

	return snapshot


def collect_old_projects(snapshot, warnings, stats):
	"""Old projects for every system: the database when reachable, else the last snapshot."""
	collected = []
	for system in SOURCE_SYSTEMS:
		projects = []
		if is_configured(system):
			try:
				projects = fetch_old_projects_from_db(system, warnings)
				stats[f"old_projects_{system}_source"] = "database"
			except LegacyDbError as exc:
				warnings.append(f"{system}: database unavailable ({exc}); using the previous workbook.")
		else:
			warnings.append(f"{system}: no legacy database configured; using the previous workbook.")

		if not projects and snapshot.get(system):
			projects = snapshot[system]
			stats[f"old_projects_{system}_source"] = "previous workbook"
		if not projects:
			warnings.append(f"{system}: no old projects available -- nothing to match.")
			stats[f"old_projects_{system}_source"] = "none"

		stats[f"old_projects_{system}"] = len(projects)
		collected.extend(projects)
	return collected


# ---------------------------------------------------------------------------------------
# Matching  (== generate_pragati_migration_mapping.py)
# ---------------------------------------------------------------------------------------


def fetch_pragati_projects():
	rows = frappe.db.sql(
		"""
		SELECT name, project_no, project_title, pi_employee_id,
		       principal_investigator_name, pi_webmail, workflow_state
		FROM `tabProject Registration`
		WHERE project_no IS NOT NULL AND project_no <> ''
		ORDER BY name
		""",
		as_dict=True,
	)
	for row in rows:
		row["clean_emp_id"] = normalize_id(row.get("pi_employee_id"))
		row["clean_title"] = normalize_title(row.get("project_title"))
		row["pi_display"] = format_pi(row.get("principal_investigator_name"), row.get("pi_webmail"))
	return rows


def candidate_pairs(old_index, old, by_title):
	"""(old, pragati, rank, method) for every Pragati project with this exact title.

	The PI employee id *ranks* candidates instead of gating them: the old systems record
	the PI inconsistently, so requiring both would drop real matches.
	"""
	key = title_key(old["Old Project Title"])
	if not key:
		return

	for pragati_index, emp_id in by_title.get(key, []):
		if old["Old PI Employee ID"] and emp_id == old["Old PI Employee ID"]:
			rank, method = MATCH_BY_EMP_ID_AND_TITLE
		else:
			rank, method = MATCH_BY_TITLE
		yield old_index, pragati_index, rank, method


def greedy_assign(pairs):
	"""One old project <-> one Pragati project, best-ranked pairs first.

	A Project Registration is one application, so it can be the true match of only one old
	project. sorted() is stable, so equal ranks fall back to generation order and the same
	input always gives the same assignment.
	"""
	used_old, used_pragati, assignment = set(), set(), {}
	for old_index, pragati_index, _rank, method in sorted(pairs, key=lambda pair: pair[2]):
		if old_index in used_old or pragati_index in used_pragati:
			continue
		assignment[old_index] = (pragati_index, method)
		used_old.add(old_index)
		used_pragati.add(pragati_index)
	return assignment


def build_mapping(old_projects, pragati_projects):
	"""(mapping rows, new-in-Pragati rows) -- exact title only, no similarity fallback."""
	by_title = {}
	for index, project in enumerate(pragati_projects):
		key = title_key(project["clean_title"])
		if key:
			by_title.setdefault(key, []).append((index, project["clean_emp_id"]))

	pairs = []
	for old_index, old in enumerate(old_projects):
		pairs.extend(candidate_pairs(old_index, old, by_title))
	assignment = greedy_assign(pairs)

	mapping = []
	for old_index, old in enumerate(old_projects):
		row = dict(old)
		if old_index in assignment:
			pragati_index, method = assignment[old_index]
			project = pragati_projects[pragati_index]
			row.update(
				{
					"Migrated to Pragati": "Yes",
					"Pragati Project No": project["project_no"],
					"Pragati Project Title": project["project_title"],
					"Pragati PI Employee ID": project["pi_employee_id"],
					"Pragati PI Name": project["pi_display"],
					"Pragati Workflow State": project["workflow_state"],
					"Match Method": method,
				}
			)
		else:
			row.update(
				{
					"Migrated to Pragati": "No",
					"Pragati Project No": "",
					"Pragati Project Title": "",
					"Pragati PI Employee ID": "",
					"Pragati PI Name": "",
					"Pragati Workflow State": "",
					"Match Method": "",
				}
			)
		mapping.append(row)

	# Same ordering as the desktop report: by system, matched rows first.
	mapping.sort(key=lambda r: (r["Source System"], r["Migrated to Pragati"] != "Yes"))

	matched = {pragati_index for pragati_index, _ in assignment.values()}
	new_projects = [
		{
			"Pragati Project No": project["project_no"],
			"Pragati Project Title": project["project_title"],
			"Pragati PI Employee ID": project["pi_employee_id"],
			"Pragati PI Name": project["pi_display"],
			"Pragati Workflow State": project["workflow_state"],
		}
		for index, project in enumerate(pragati_projects)
		if index not in matched
	]
	return mapping, new_projects


# ---------------------------------------------------------------------------------------
# Workbook writing
# ---------------------------------------------------------------------------------------


def _cell_value(value):
	"""Drop control characters Excel cannot store (a few pasted titles carry them)."""
	return ILLEGAL_CHARACTERS_RE.sub("", value) if isinstance(value, str) else value


def _write_sheet(book, title, columns, rows, centered=()):
	sheet = book.create_sheet(title=title[:31])
	header_fill = PatternFill(start_color="1F4E79", end_color="1F4E79", fill_type="solid")
	header_font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
	edge = Side(style="thin", color="D9D9D9")
	border = Border(left=edge, right=edge, top=edge, bottom=edge)
	left = Alignment(horizontal="left", vertical="center")
	middle = Alignment(horizontal="center", vertical="center")

	sheet.append(columns)
	for cell in sheet[1]:
		cell.fill, cell.font, cell.alignment = header_fill, header_font, middle

	centered_positions = {i for i, name in enumerate(columns) if name in centered}
	widths = [len(name) for name in columns]
	for row in rows:
		values = [_cell_value(row.get(name, "")) for name in columns]
		sheet.append(values)
		for i, value in enumerate(values):
			widths[i] = max(widths[i], len(str(value or "")))
	for cells in sheet.iter_rows(min_row=2):
		for i, cell in enumerate(cells):
			cell.border = border
			cell.alignment = middle if i in centered_positions else left

	for i, width in enumerate(widths, start=1):
		sheet.column_dimensions[get_column_letter(i)].width = min(max(width + 3, 12), 70)
	sheet.freeze_panes = "A2"


def _save_workbook(book, path):
	"""Write beside the target, then rename into place; keep the old file in _history/."""
	directory = os.path.dirname(path)
	temp_path = os.path.join(directory, f".{os.path.basename(path)}.{os.getpid()}.tmp")
	book.save(temp_path)

	if os.path.isfile(path):
		history = os.path.join(directory, HISTORY_DIR)
		os.makedirs(history, exist_ok=True)
		stem, extension = os.path.splitext(os.path.basename(path))
		stamp = datetime.fromtimestamp(os.path.getmtime(path)).strftime("%Y%m%d_%H%M%S")
		shutil.copy2(path, os.path.join(history, f"{stem}.{stamp}{extension}"))
		old = sorted(f for f in os.listdir(history) if f.startswith(stem + "."))
		for stale in old[:-HISTORY_KEEP]:
			os.remove(os.path.join(history, stale))

	try:
		os.replace(temp_path, path)
		return path
	except PermissionError:
		# The file is open in Excel on a Windows machine -- never lose the run.
		alternate = path.replace(".xlsx", "_updated.xlsx")
		os.replace(temp_path, alternate)
		return alternate


def write_index_workbook(records, path):
	book = openpyxl.Workbook()
	book.remove(book.active)
	_write_sheet(book, INDEX_SHEET, INDEX_COLUMNS, records, centered=CENTERED_INDEX_COLUMNS)
	return _save_workbook(book, path)


def write_mapping_workbook(mapping, new_projects, path):
	book = openpyxl.Workbook()
	book.remove(book.active)
	_write_sheet(book, MAPPING_SHEET, MAPPING_COLUMNS, mapping)
	_write_sheet(book, NEW_PROJECTS_SHEET, NEW_PROJECT_COLUMNS, new_projects)
	return _save_workbook(book, path)


# ---------------------------------------------------------------------------------------
# State, locking and change detection
# ---------------------------------------------------------------------------------------


def _read_state(directory):
	try:
		with open(os.path.join(directory, STATE_FILE), encoding="utf-8") as handle:
			return json.load(handle)
	except (OSError, ValueError):
		return {}


def _write_state(directory, state):
	path = os.path.join(directory, STATE_FILE)
	temp_path = f"{path}.{os.getpid()}.tmp"
	with open(temp_path, "w", encoding="utf-8") as handle:
		json.dump(state, handle, indent=2, default=str)
	os.replace(temp_path, path)


class _RunLock:
	"""Non-blocking exclusive lock so a scheduler tick and a manual run never overlap."""

	def __init__(self, directory):
		self.path = os.path.join(directory, LOCK_FILE)
		self.handle = None

	def __enter__(self):
		try:
			import fcntl
		except ImportError:  # not POSIX -- no locking, single-operator use only
			return True

		self.handle = open(self.path, "w")  # noqa: SIM115
		try:
			fcntl.flock(self.handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
		except OSError:
			self.handle.close()
			self.handle = None
			return False
		return True

	def __exit__(self, *exc):
		if self.handle:
			self.handle.close()


def current_signature():
	"""What a run depends on that can be checked cheaply."""
	signature = {}
	for system in SOURCE_SYSTEMS:
		root = get_scan_root(system)
		signature[system] = tree_signature(root) if root and os.path.isdir(root) else None

	count, newest = frappe.db.sql(
		"SELECT COUNT(*), MAX(modified) FROM `tabProject Registration` "
		"WHERE project_no IS NOT NULL AND project_no <> ''"
	)[0]
	signature["pragati_projects"] = [count, str(newest)]
	return signature


def needs_refresh():
	"""(True/False, reason) -- whether a scheduled tick should start a run."""
	state = _read_state(get_import_dir())
	if not state.get("last_success"):
		return True, "never run"

	age_hours = (time.time() - state.get("last_success_epoch", 0)) / 3600
	if age_hours >= MAX_AGE_HOURS:
		return True, f"last success {age_hours:.0f}h ago"

	if current_signature() != state.get("signature"):
		return True, "files or Pragati projects changed"

	return False, "unchanged"


# ---------------------------------------------------------------------------------------
# The run
# ---------------------------------------------------------------------------------------


def refresh(force=False, do_import=True, dry_run=False, out_dir=None):
	"""Regenerate the workbooks and (unless told not to) import them. Returns a stats dict.

	`dry_run` writes the workbooks to `out_dir` (default `<import dir>/_dry_run`) instead of
	replacing the live ones, runs the importer in its own dry-run mode, and records nothing.
	"""
	import_dir = get_import_dir()
	os.makedirs(import_dir, exist_ok=True)
	target_dir = out_dir or (os.path.join(import_dir, "_dry_run") if dry_run else import_dir)
	os.makedirs(target_dir, exist_ok=True)

	with _RunLock(import_dir) as acquired:
		if not acquired:
			return {"skipped": "another refresh is already running"}

		if not (force or dry_run):
			needed, reason = needs_refresh()
			if not needed:
				return {"skipped": reason}

		started = time.time()
		warnings = []
		stats = {"started": datetime.now().isoformat(timespec="seconds"), "import_dir": import_dir}
		signature = current_signature()
		previous_mapping = _workbook_paths(import_dir)["mapping"]
		snapshot = read_snapshot(previous_mapping)
		paths = _workbook_paths(target_dir)

		# 1. File indexes -- one workbook per system. A system whose files are not on this
		#    machine keeps its existing workbook (only usable if one is already there).
		lookups = load_pragati_employee_lookups()
		for system in SOURCE_SYSTEMS:
			system_stats = {
				"skipped_cancelled_rejected": 0,
				"files_without_code": 0,
				"files_in_root_folder": 0,
			}
			root = get_scan_root(system)
			if not root:
				live = _workbook_paths(import_dir)[system]
				if not os.path.isfile(live):
					raise AutoMappingError(
						f"{system}: no local folder configured and no existing {os.path.basename(live)}"
					)
				if live != paths[system]:
					shutil.copy2(live, paths[system])
				warnings.append(f"{system}: files are not on this machine; kept the existing index.")
				continue

			_check_root(system, root)
			excluded = excluded_project_codes(system, warnings)
			records = build_file_index(root, lookups, excluded, system_stats)
			if not records:
				raise AutoMappingError(f"{system}: no Excel files found under {root} -- refusing to continue")
			write_index_workbook(records, paths[system])
			stats[f"{system}_files_indexed"] = len(records)
			for key, value in system_stats.items():
				stats[f"{system}_{key}"] = value
			if system_stats["files_in_root_folder"]:
				warnings.append(
					f"{system}: {system_stats['files_in_root_folder']} file(s) sit directly in PROJECT/ "
					f"instead of a department folder; they cannot be served."
				)

		# 2. Mapping workbook.
		old_projects = collect_old_projects(snapshot, warnings, stats)
		if not old_projects:
			raise AutoMappingError(
				"No old projects from any source (no reachable legacy database and no previous "
				"Pragati_Migration_Mapping.xlsx) -- nothing to match."
			)
		pragati_projects = fetch_pragati_projects()
		mapping, new_projects = build_mapping(old_projects, pragati_projects)
		write_mapping_workbook(mapping, new_projects, paths["mapping"])

		matched = sum(1 for row in mapping if row["Migrated to Pragati"] == "Yes")
		stats.update(
			{
				"pragati_projects": len(pragati_projects),
				"old_projects": len(mapping),
				"matched": matched,
				"new_in_pragati": len(new_projects),
			}
		)

		# 3. Import.
		if do_import:
			import_stats = import_legacy_mapping(
				paths["mapping"], paths["Proman"], paths["R&D OPS"], dry_run=dry_run
			)
			warnings.extend(import_stats.pop("warnings", []))
			stats["import"] = import_stats
			if not dry_run:
				frappe.cache().delete_keys(f"{CACHE_PREFIX}:")

		stats["warnings"] = warnings
		stats["seconds"] = round(time.time() - started, 1)

		if not dry_run:
			_write_state(
				import_dir,
				{
					"signature": signature,
					"last_success": datetime.now().isoformat(timespec="seconds"),
					"last_success_epoch": time.time(),
					"imported": bool(do_import),
					"stats": stats,
				},
			)
		return stats


# ---------------------------------------------------------------------------------------
# Entry points: scheduler, upload tool, System Manager
# ---------------------------------------------------------------------------------------


def run_refresh_job(force=False):
	"""Background-job body. Failures are logged and recorded, then re-raised for the RQ UI."""
	try:
		return refresh(force=bool(force))
	except Exception:
		frappe.log_error(title="Legacy auto refresh failed")
		try:
			state = _read_state(get_import_dir())
			state["last_error"] = {
				"at": datetime.now().isoformat(timespec="seconds"),
				"message": frappe.get_traceback(with_context=False).strip().splitlines()[-1],
			}
			_write_state(get_import_dir(), state)
		except Exception:
			pass
		raise


def queue_refresh(force=True):
	"""Ask a background worker to regenerate and import. Safe to call after every upload.

	Calls made while a run is already queued collapse into that one run, so a burst of
	uploads costs a single refresh. The upload tool should call this once a file has been
	written under the system's PROJECT folder.
	"""
	frappe.enqueue(
		"rndopsapp.legacy.auto_mapping.run_refresh_job",
		queue="long",
		timeout=JOB_TIMEOUT,
		job_id=JOB_ID,
		deduplicate=True,
		force=bool(force),
	)
	return {"queued": True}


def scheduled_refresh():
	"""Cron entry point (every 30 minutes). Starts a run only when something changed."""
	if not frappe.conf.get("legacy_auto_refresh", 1):
		return

	try:
		needed, reason = needs_refresh()
	except Exception:
		frappe.log_error(title="Legacy auto refresh: change check failed")
		return

	if needed:
		queue_refresh(force=True)


@frappe.whitelist()
def refresh_legacy_mapping():
	"""System Manager: queue a full regeneration + import now."""
	frappe.only_for("System Manager")
	return queue_refresh(force=True)


@frappe.whitelist()
def get_refresh_status():
	"""System Manager: when the last run happened and what it did."""
	frappe.only_for("System Manager")
	import_dir = get_import_dir()
	state = _read_state(import_dir)
	return {
		"import_dir": import_dir,
		"enabled": bool(frappe.conf.get("legacy_auto_refresh", 1)),
		"last_success": state.get("last_success"),
		"last_error": state.get("last_error"),
		"stats": state.get("stats"),
	}
