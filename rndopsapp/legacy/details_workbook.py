"""Project details for the "My Old Project Excel" page, kept in `Legacy_Project_Details.xlsx`.

The page used to read each legacy project's title, PI, agency and dates live from the old
systems' databases (`vw_project_summary`). It now reads this workbook instead, so the data
can be reviewed and corrected in Excel, and so a project the old databases never knew can
still be given a title.

One sheet, "Project Details", one row per legacy project:

  * Row Source = "Database"                  -- exported from the old database by `export_workbook`.
  * Row Source = "Needs title (files only)"  -- the Excel file exists but the old database has no
                                                row for it. The row is ignored until a title is
                                                typed into "Old Project Title".

The workbook sits next to `Pragati_Migration_Mapping.xlsx` (`legacy_import_dir`). The 30 minute
auto refresh never writes it. Re-run the export only when the old databases change:

    bench --site <site> execute rndopsapp.legacy.details_workbook.export_workbook

A re-export refreshes the "Database" rows from the databases and keeps everything that was typed
into the "Needs title" rows; the previous file is kept under `_history/`.

"File Project Number" is an optional join key. When the number in the old database does not line
up with the number in the Excel file name (a padding character missing), put the file's number
there and the row finds its files.
"""

import collections
import os
import re
import threading
from datetime import date, datetime
from decimal import Decimal

import frappe
from frappe import _

from rndopsapp.legacy.db_source import (
	COLUMNS,
	DEFAULT_MAX_ROWS,
	IITG_MAIL_DOMAINS,
	VIEW_NAME,
	LegacyDbError,
	_run_query,
	is_configured,
)
from rndopsapp.legacy.importer import (
	_normalize_code,
	build_fallback_index,
	decode_pdf_code,
	decode_project_code,
	extract_code,
	resolve_code,
)
from rndopsapp.legacy.workbook import ERROR_PREFIX

FILE_NAME = "Legacy_Project_Details.xlsx"
SHEET = "Project Details"
INSTRUCTIONS_SHEET = "Instructions"
SOURCE_SYSTEMS = ("Proman", "R&D OPS")

ROW_DATABASE = "Database"
ROW_NEEDS_TITLE = "Needs title (files only)"

# (header, key, kind, role). `role` colours the header: key / info are reference columns,
# req is the one a person must fill, opt are optional details.
FIELDS = (
	("Source System", "source", "text", "key"),
	("Row Source", "rowSource", "text", "key"),
	("Old Project Number", "projectNumber", "text", "key"),
	("File Project Number", "fileCode", "text", "opt"),
	("Ref Num", "refNum", "text", "info"),
	("Old PI Employee ID", "empId", "int", "info"),
	("Old PI Name", "piName", "text", "info"),
	("PI Email", "piEmail", "text", "opt"),
	("Co-PI", "coPIName", "text", "opt"),
	("Co-PI Email", "coPIEmailId", "text", "opt"),
	("Old Project Title", "projectTitle", "text", "req"),
	("Scheme", "projectScheme", "text", "opt"),
	("Sanction Letter No", "sanctionLetterNo", "text", "opt"),
	("Sanction Letter Date", "sanctionLetterDate", "date", "opt"),
	("Project Category", "projectCategory", "text", "opt"),
	("Other Project Category", "otherProjectCategory", "text", "opt"),
	("Agency Type", "projectType", "text", "opt"),
	("Department", "department", "text", "opt"),
	("Department Initials", "departmentInitials", "text", "opt"),
	("Funding Agency", "fundingAgency", "text", "opt"),
	("Sanctioned On", "verdictDate", "date", "opt"),
	("Completion Date", "completionDate", "date", "opt"),
	("Total Sanctioned Amount", "totalSanctionedAmount", "num", "opt"),
	("Old Status", "projectStatus", "text", "opt"),
	("Old Dept Code", "_dept", "text", "info"),
	("Old Type Code", "_type", "text", "info"),
	("Old Agency Code", "_agency", "text", "info"),
	("Old Serial", "_serial", "text", "info"),
	("File Count", "_file_count", "text", "info"),
	("File Names", "_file_names", "text", "info"),
	("Notes", "notes", "text", "opt"),
)

_WIDTHS = {
	"source": 12, "rowSource": 22, "projectNumber": 28, "fileCode": 26, "refNum": 9, "empId": 11,
	"piName": 26, "piEmail": 26, "coPIName": 22, "coPIEmailId": 24, "projectTitle": 64,
	"projectScheme": 16, "sanctionLetterNo": 26, "sanctionLetterDate": 14, "projectCategory": 20,
	"otherProjectCategory": 18, "projectType": 14, "department": 20, "departmentInitials": 12,
	"fundingAgency": 28, "verdictDate": 14, "completionDate": 14, "totalSanctionedAmount": 16,
	"projectStatus": 12, "_dept": 9, "_type": 9, "_agency": 10, "_serial": 8, "_file_count": 7,
	"_file_names": 40, "notes": 30,
}

_cache = {}
_cache_lock = threading.Lock()


# ---------------------------------------------------------------------------------- reading


def main_path():
	"""Where an export writes: always the main file name, never the `_updated` twin."""
	from rndopsapp.legacy.auto_mapping import get_import_dir

	return os.path.join(get_import_dir(), FILE_NAME)


def details_path():
	"""The workbook to read: `Legacy_Project_Details.xlsx`, or its `_updated` twin when newer.

	An export cannot replace the file while it is open in Excel on Windows, so it writes
	`Legacy_Project_Details_updated.xlsx` instead (same convention as the other legacy
	workbooks). The newer of the two wins, so nothing waits on someone closing Excel.
	"""
	main = main_path()
	twin = main.replace(".xlsx", "_updated.xlsx")
	if os.path.isfile(twin) and (not os.path.isfile(main) or os.path.getmtime(twin) > os.path.getmtime(main)):
		return twin
	return main


def is_available():
	return os.path.isfile(details_path())


def workbook_stamp():
	"""Changes whenever the workbook is saved -- part of the page's cache key."""
	try:
		return int(os.path.getmtime(details_path()))
	except OSError:
		return 0


def _clean(value, kind):
	if value is None:
		return None
	if isinstance(value, str):
		value = value.strip()
		if not value:
			return None

	if kind == "date":
		if isinstance(value, datetime):
			return value.date().isoformat()
		if isinstance(value, date):
			return value.isoformat()
		return str(value)[:10]

	if kind == "num":
		if isinstance(value, (int, float, Decimal)):
			return float(value) if not float(value).is_integer() else int(value)
		try:
			number = float(str(value).replace(",", ""))
		except ValueError:
			return None
		return number if not number.is_integer() else int(number)

	if kind == "int":
		text = str(value).strip()
		if isinstance(value, float) and value.is_integer():
			return int(value)
		return int(text) if text.isdigit() else text

	if isinstance(value, float) and value.is_integer():
		value = int(value)
	return str(value).strip()


def _read_rows(path):
	"""Every data row of the "Project Details" sheet as {key: value}, header-name driven."""
	import openpyxl

	try:
		book = openpyxl.load_workbook(path, read_only=True, data_only=True)
	except Exception as exc:
		raise LegacyDbError(f"The details workbook {os.path.basename(path)} could not be opened: {exc}") from exc

	try:
		if SHEET not in book.sheetnames:
			raise LegacyDbError(f"{os.path.basename(path)} has no '{SHEET}' sheet")

		lookup = {header.lower(): (key, kind) for header, key, kind, _role in FIELDS}
		rows = []
		columns = None
		for raw in book[SHEET].iter_rows(values_only=True):
			if columns is None:
				columns = [lookup.get(str(cell or "").strip().lower()) for cell in raw]
				continue
			row = {}
			for spec, cell in zip(columns, raw):
				if spec:
					row[spec[0]] = _clean(cell, spec[1])
			if row.get("source") and (row.get("projectNumber") or row.get("fileCode") or row.get("projectTitle")):
				rows.append(row)
		return rows
	finally:
		book.close()


def load_rows():
	"""Cached by file time and size, so an edit in Excel is picked up on the next request."""
	path = details_path()
	try:
		stat = os.stat(path)
	except OSError as exc:
		raise LegacyDbError(
			_("The legacy details workbook {0} was not found in {1}.").format(FILE_NAME, os.path.dirname(path))
		) from exc

	signature = (path, stat.st_mtime, stat.st_size)
	with _cache_lock:
		hit = _cache.get("rows")
		if hit and hit[0] == signature:
			return hit[1]

	rows = _read_rows(path)
	with _cache_lock:
		_cache["rows"] = (signature, rows)
	return rows


def _numeric_emp_id(value):
	text = str(value or "").strip()
	return int(text) if text.isdigit() else None


def _email_matches(row_email, email_local_part):
	"""Same rule the database query applied: bare username, or an IITG-family address."""
	mail = str(row_email or "").strip().lower()
	if not mail or not email_local_part:
		return False
	local, at, _rest = mail.partition("@")
	if local != email_local_part.lower():
		return False
	return (not at) or mail.rpartition("@")[2] in IITG_MAIL_DOMAINS


def _number_or_zero(value):
	try:
		return float(value)
	except (TypeError, ValueError):
		return 0.0


def fetch_projects_for_pi(source_system, employee_id=None, email_local_part=None):
	"""Legacy projects where this person was the PI, newest first -- read from the workbook.

	Same contract as `db_source.fetch_projects_for_pi`: employee id first, the e-mail local part
	only ever widens it. "Needs title" rows take part only once they have a title.
	"""
	if not (employee_id or email_local_part):
		return []

	matched = []
	for row in load_rows():
		if row["source"] != source_system:
			continue
		if row.get("rowSource") != ROW_DATABASE and not row.get("projectTitle"):
			continue
		if (employee_id and _numeric_emp_id(row.get("empId")) == employee_id) or _email_matches(
			row.get("piEmail"), email_local_part
		):
			matched.append(row)

	# ORDER BY verdictDate IS NULL, verdictDate DESC, refNum DESC -- two stable passes.
	matched.sort(key=lambda row: _number_or_zero(row.get("refNum")), reverse=True)
	matched.sort(key=lambda row: row.get("verdictDate") or "", reverse=True)
	matched.sort(key=lambda row: row.get("verdictDate") is None)

	limit = int(frappe.conf.get("legacy_db_max_rows") or DEFAULT_MAX_ROWS)
	return [{column: row.get(column) for column in COLUMNS} | {"fileCode": row.get("fileCode")} for row in matched[:limit]]


# ---------------------------------------------------------------------------------- export

SANCTION_RE = re.compile(r"Sanctioned\s+by\s+(?P<agency>.*?)\s+vide\s+letter\s+no\.?\s*(?P<letter>.*)", re.I)
LETTER_DATE_SPLIT = re.compile(r"\s+d(?:a)?te?d?\s*[:.\-]?\s*(?=\d)", re.I)
_LEDGER_SKIP = re.compile(r"^(sanction|igst|cgst|sgst|overhead|opening)", re.I)
_CLIENT_TYPES = ("CNL", "ICN", "STC", "OET")


def _iso(text):
	match = re.match(r"^(\d{1,2})[./-](\d{1,2})[./-](\d{2,4})$", str(text or "").strip())
	if not match:
		return None
	day, month, year = (int(group) for group in match.groups())
	if year < 100:
		year += 1900 if year >= 70 else 2000
	try:
		return date(year, month, day).isoformat()
	except ValueError:
		return None


def _workbook_hints(source_system, files):
	"""Funding agency, sanction letter and date read from the project's own workbook.

	Only a starting point for the person filling the sheet in -- the old ledgers carry a
	"Sanctioned by <agency> vide letter no <no> dtd <date>" line, never a project title.
	"""
	from rndopsapp.legacy.api import parse_file, read_file

	hints = {"fundingAgency": None, "sanctionLetterNo": None, "sanctionLetterDate": None, "verdictDate": None}
	client = None
	for entry in files[:2]:
		try:
			raw = read_file(source_system, entry["rel_path"], entry["file_name"])
			sheets = parse_file(raw, entry["file_name"], entry["rel_path"], max_rows=14)["sheets"]
		except Exception:
			continue

		for sheet in sheets:
			for row in sheet["rows"]:
				cells = [str(cell).strip() for cell in row if cell not in (None, "")]
				# An error cell is not text to take an agency or client name from.
				cells = [text for text in cells if not text.startswith(ERROR_PREFIX)]
				for position, text in enumerate(cells):
					found = SANCTION_RE.search(text)
					if found and not hints["fundingAgency"]:
						hints["fundingAgency"] = re.sub(r"\s+", " ", found.group("agency")).strip() or None
						parts = LETTER_DATE_SPLIT.split(found.group("letter").strip(), maxsplit=1)
						hints["sanctionLetterNo"] = re.sub(r"\s+", " ", parts[0]).strip(" .:") or None
						if len(parts) > 1 and parts[1].strip():
							hints["sanctionLetterDate"] = _iso(parts[1].strip().split()[0].rstrip(".,"))
						if position > 0:
							hints["verdictDate"] = _iso(cells[position - 1])
				if not client and len(cells) >= 3 and cells[0] == "1" and not SANCTION_RE.search(cells[2]):
					candidate = cells[2]
					if re.search(r"[A-Za-z]{4}", candidate) and not _LEDGER_SKIP.match(candidate):
						client = re.sub(r"\s+", " ", candidate)[:120]
			if hints["fundingAgency"]:
				break
		if hints["fundingAgency"] or client:
			break

	hints["client"] = client
	return hints


def _excel_value(value, kind):
	from openpyxl.cell.cell import ILLEGAL_CHARACTERS_RE

	if value is None:
		return None
	if isinstance(value, (datetime, date)):
		return (value.date() if isinstance(value, datetime) else value).isoformat()
	if isinstance(value, Decimal):
		return float(value) if not value == value.to_integral_value() else int(value)
	if isinstance(value, str):
		value = ILLEGAL_CHARACTERS_RE.sub("", value).strip()
		return re.sub(r"\s+", " ", value) if kind == "text" else value or None
	return value


def _existing_manual_rows(path):
	"""(source, normalised number) -> row, for the "Needs title" rows already in the workbook."""
	if not os.path.isfile(path):
		return {}
	try:
		rows = _read_rows(path)
	except LegacyDbError:
		return {}
	return {
		(row["source"], _normalize_code(row.get("projectNumber"))): row
		for row in rows
		if row.get("rowSource") != ROW_DATABASE
	}


def _file_groups():
	"""(source, emp_id, project_code) -> [file entries], from the Legacy File Index."""
	groups = collections.defaultdict(list)
	for record in frappe.get_all(
		"Legacy File Index",
		fields=["source_system", "project_code", "emp_id", "file_name", "rel_path"],
		limit_page_length=0,
		ignore_permissions=True,
	):
		if record.emp_id:
			groups[(record.source_system, int(record.emp_id), record.project_code)].append(
				{"file_name": record.file_name, "rel_path": record.rel_path}
			)
	return groups


_LENIENT_RE = re.compile(r"(\d{5})[A-Z0-9]{3,4}(\d{3})$")


def _build_rows(warnings):
	groups = _file_groups()
	needs_title, database = [], []
	stats = collections.OrderedDict()

	for source_system in SOURCE_SYSTEMS:
		if not is_configured(source_system):
			warnings.append(f"{source_system}: no database configured -- skipped.")
			continue

		cols = ", ".join(f"`{column}`" for column in COLUMNS)
		rows = _run_query(source_system, f"SELECT {cols} FROM `{VIEW_NAME}`")

		by_emp = collections.defaultdict(list)
		for row in rows:
			emp = _numeric_emp_id(row.get("empId"))
			if emp is not None:
				by_emp[emp].append(row)

		claimed = {}  # id(row) -> file code the row was lined up with
		file_only = 0
		for (system, emp, code), files in sorted(groups.items()):
			if system != source_system or decode_pdf_code(code) is not None:
				continue

			emp_rows = by_emp.get(emp, [])
			db_codes = {extract_code(row["projectNumber"]) for row in emp_rows}
			if code in db_codes or resolve_code(code, db_codes, build_fallback_index(db_codes)):
				continue

			slots = decode_project_code(code)
			lined_up = None
			if slots:
				for row in emp_rows:
					if extract_code(row["projectNumber"]) or id(row) in claimed:
						continue
					found = _LENIENT_RE.search(_normalize_code(row["projectNumber"]))
					if found and int(found.group(1)) == slots["emp_id"] and int(found.group(2)) == slots["serial"]:
						lined_up = row
						break
			if lined_up is not None:
				claimed[id(lined_up)] = code
				continue

			file_only += 1
			needs_title.append((source_system, emp, code, slots or {}, files))

		for row in rows:
			database.append((source_system, row, claimed.get(id(row))))
		stats[source_system] = {"database_rows": len(rows), "file_only_rows": file_only, "lined_up": len(claimed)}

	return needs_title, database, stats


def _row_values(source_system, row_source, data, slots, files, pi_name=None):
	values = {key: data.get(key) for _h, key, _k, _r in FIELDS if not key.startswith("_")}
	values.update({"source": source_system, "rowSource": row_source})
	if pi_name and not values.get("piName"):
		values["piName"] = pi_name
	for slot, key in (("dept", "_dept"), ("type_code", "_type"), ("agency", "_agency"), ("serial", "_serial")):
		values[key] = slots.get(slot)
	if files:
		values["_file_count"] = len({entry["rel_path"] for entry in files})
		values["_file_names"] = "; ".join(sorted({entry["file_name"] for entry in files}))[:250]
	return values


def export_workbook(path=None):
	"""Write `Legacy_Project_Details.xlsx` from the two legacy databases and the file index."""
	import openpyxl
	from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
	from openpyxl.utils import get_column_letter

	from rndopsapp.legacy.auto_mapping import _save_workbook

	path = path or main_path()
	warnings = []
	previous = _existing_manual_rows(details_path() if path == main_path() else path)
	needs_title, database, stats = _build_rows(warnings)

	users = {}
	for record in frappe.db.sql(
		"select employee_id, full_name from `tabUser` where employee_id regexp '^[0-9]+$'", as_dict=True
	):
		users.setdefault(int(record.employee_id), record.full_name)
	names = {}
	for _system, row, _code in database:
		emp = _numeric_emp_id(row.get("empId"))
		if emp is not None and row.get("piName"):
			names.setdefault(emp, row["piName"])

	out_rows = []
	manual_fields = [key for _h, key, _k, role in FIELDS if role in ("req", "opt")]
	hinted = 0
	for source_system, emp, code, slots, files in needs_title:
		old = previous.get((source_system, code))
		data = {"projectNumber": code, "empId": emp, "piName": names.get(emp) or users.get(emp)}
		if old:
			for key in manual_fields:
				if old.get(key) is not None:
					data[key] = old[key]
		else:
			hint = _workbook_hints(source_system, files)
			hinted += 1
			for key in ("fundingAgency", "sanctionLetterNo", "sanctionLetterDate", "verdictDate"):
				data[key] = hint.get(key)
			if not data.get("fundingAgency") and slots.get("type_code") in _CLIENT_TYPES:
				data["fundingAgency"] = hint.get("client")
		out_rows.append(_row_values(source_system, ROW_NEEDS_TITLE, data, slots, files))

	groups = _file_groups()
	for source_system, row, file_code in database:
		code = extract_code(file_code or row.get("projectNumber"))
		slots = decode_project_code(code) or {}
		emp = _numeric_emp_id(row.get("empId"))
		files = groups.get((source_system, emp, code), []) if emp is not None else []
		data = dict(row)
		data["fileCode"] = file_code
		data["empId"] = emp if emp is not None else row.get("empId")
		out_rows.append(_row_values(source_system, ROW_DATABASE, data, slots, files))

	book = openpyxl.Workbook()
	sheet = book.active
	sheet.title = SHEET
	fills = {"key": "D9D9D9", "info": "EDEDED", "req": "FFD966", "opt": "FFF2CC"}
	edge = Side(style="thin", color="BFBFBF")
	for column, (header, key, _kind, role) in enumerate(FIELDS, 1):
		cell = sheet.cell(row=1, column=column, value=header)
		cell.font = Font(bold=True)
		cell.fill = PatternFill("solid", fgColor=fills[role])
		cell.alignment = Alignment(wrap_text=True, vertical="center")
		cell.border = Border(top=edge, bottom=edge, left=edge, right=edge)
		sheet.column_dimensions[get_column_letter(column)].width = _WIDTHS[key]
	sheet.row_dimensions[1].height = 32

	def order(values):
		return (values["rowSource"] == ROW_DATABASE, values["source"], _numeric_emp_id(values.get("empId")) or 0,
			str(values.get("projectNumber") or ""))

	for line, values in enumerate(sorted(out_rows, key=order), 2):
		for column, (_h, key, kind, _r) in enumerate(FIELDS, 1):
			sheet.cell(row=line, column=column, value=_excel_value(values.get(key), kind))
	sheet.freeze_panes = "D2"
	sheet.auto_filter.ref = f"A1:{get_column_letter(len(FIELDS))}{len(out_rows) + 1}"

	notes = book.create_sheet(INSTRUCTIONS_SHEET)
	lines = [
		"Legacy_Project_Details.xlsx -- the data behind 'My Old Project Excel'",
		"",
		"WHAT THIS IS",
		"The page reads this workbook, not the old Proman / R&D OPS databases. Keep it next to Pragati_Migration_Mapping.xlsx (legacy_import_dir).",
		"Rows marked 'Database' were exported from the old databases. Rows marked 'Needs title (files only)' are Excel files the old databases know nothing about.",
		"",
		"HOW TO FILL",
		"1. 'Needs title' rows are ignored until 'Old Project Title' (orange) is filled in. Everything else on them is optional.",
		"2. Do not change 'Source System', 'Row Source' or 'Old Project Number'. Grey columns are for reference.",
		"3. Funding Agency, Sanction Letter No/Date and Sanctioned On on 'Needs title' rows were read from the workbook itself -- please check them.",
		"4. Dates: YYYY-MM-DD (2013-11-19). Total Sanctioned Amount: a plain number.",
		"5. Project Category (optional): Consultancy_D, Consultancy_E, Consultancy_T, Consultancy, Research projects, Start-UpGrant, Training, Shorttermcourse. Blank = decided from the project number.",
		"6. 'File Project Number': only when the number in the old database does not line up with the Excel file's name. Type the file's number there and the row finds its files.",
		"7. Save as .xlsx. The page picks the change up on the next load.",
		"",
		"RE-EXPORTING",
		"bench --site <site> execute rndopsapp.legacy.details_workbook.export_workbook",
		"Refreshes the 'Database' rows from the databases and keeps what was typed into the 'Needs title' rows. The previous file is kept under _history/.",
		"Edits made to 'Database' rows are replaced by a re-export -- correct the old database, or make the edit again afterwards.",
	]
	for line, text in enumerate(lines, 1):
		cell = notes.cell(row=line, column=1, value=text)
		cell.alignment = Alignment(wrap_text=True, vertical="top")
		if line == 1 or text.isupper():
			cell.font = Font(bold=True)
	notes.column_dimensions["A"].width = 150

	saved = _save_workbook(book, path)
	return {
		"path": saved,
		"rows": len(out_rows),
		"needs_title": len(needs_title),
		"database": len(database),
		"new_workbook_hints_read": hinted,
		"by_system": stats,
		"warnings": warnings,
	}


@frappe.whitelist()
def run_export():
	frappe.only_for("System Manager")
	return export_workbook()
