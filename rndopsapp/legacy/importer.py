"""Loads the externally-generated migration mapping into Legacy Project Mapping.

Three workbooks feed this, all produced by the scripts in the
`merging_excel_2_pi_on_pragati_empInitials` toolset:

  Pragati_Migration_Mapping.xlsx        old project <-> Pragati project (sheet "Migration Mapping")
  PROJECT_Excel_Info.xlsx               Proman file index            (sheet "Extracted Files")
  RNDOPS_PROJECTS_REMOTE_Excel_Info.xlsx  R&D OPS file index         (sheet "Extracted Files")

Re-running is safe: each Pragati project's mapping row is replaced wholesale,
so a regenerated mapping simply overwrites the previous one.
"""

import os
import re
from datetime import datetime

import frappe
import openpyxl

from rndopsapp.legacy.db_source import (
	EXCLUDED_LEGACY_STATUSES,
	LegacyDbError,
	fetch_project_statuses,
	is_configured,
)

MAPPING_SHEET = "Migration Mapping"
INDEX_SHEET = "Extracted Files"
COMMIT_EVERY = 50

SOURCE_SYSTEMS = ("Proman", "R&D OPS")

# Legacy filenames carry noise around the project code -- "-reconciled",
# " Final UC", surrounding parentheses -- so the code is extracted rather than
# compared whole. Format: 4-char dept, 3-char type, 4-char agency, 5-digit
# employee id, 3-4 char initials, 3-digit serial.
CODE_RE = re.compile(r"[A-Z0-9]{4}[A-Z]{3}[A-Z0-9]{4}\d{5}[A-Z0-9]{3,4}\d{3}")

# Professional Development Fund workbooks carry no project code at all. They are named
# after the PI and their employee id instead -- "CE-PDF-ADutta 222.xls",
# "BSBE-PDF_C. Navin Gupta-1192 Reconciled.xls", "PDF_Himangshu Singh_1470.xls" -- and
# Pragati holds one PDF project per employee (`pdf_employee_id`), so the employee id is
# the whole join key. They are indexed under the synthetic code PDF<emp_id>.
PDF_TYPE_CODE = "PDF"
PDF_FILE_RE = re.compile(r"(?<![A-Za-z])PDF(?![A-Za-z])", re.IGNORECASE)
PDF_CODE_RE = re.compile(r"^PDF(\d+)$")


def _trailing_number(value):
	numbers = re.findall(r"\d+", str(value or ""))
	return int(numbers[-1]) if numbers else None


def pdf_employee_id(file_name, index_employee_id=None, folder_path=None):
	"""Employee id a PDF workbook belongs to, or None.

	The number in the file name wins: it names the PI the account belongs to, while the
	index's own Employee ID column is derived from the enclosing folder -- which is wrong
	where a workbook was filed under someone else ("BM_426/CLE-PDF-SGumma_515.xls" is
	S. Gumma's account, 515). Three names carry no number ("PDF_Arabin Kumar Dey.xls"),
	and only for those does the folder ("AKD_835") decide.
	"""
	stem = os.path.splitext(str(file_name or ""))[0]
	for candidate in (
		_trailing_number(stem),
		_trailing_number(index_employee_id),
		_trailing_number(str(folder_path or "").replace("\\", "/").rstrip("/").rsplit("/", 1)[-1]),
	):
		if candidate:
			return candidate
	return None


def pdf_code(employee_id):
	return f"{PDF_TYPE_CODE}{int(employee_id)}"


def decode_pdf_code(code):
	"""Index slots for a synthetic PDF<emp_id> code, or None if `code` is not one."""
	match = PDF_CODE_RE.match(str(code or ""))
	if not match:
		return None
	return {
		"dept": "",
		"type_code": PDF_TYPE_CODE,
		"agency": "",
		"emp_id": int(match.group(1)),
		"pi_initials": "",
		"serial": 0,
	}


def _normalize_code(value):
	return re.sub(r"[^A-Za-z0-9]", "", str(value or "")).upper()


def extract_code(value):
	match = CODE_RE.search(_normalize_code(value))
	return match.group(0) if match else ""


def _rel_path(folder_path, file_name):
	"""Path relative to the source system's own PROJECT root, forward-slashed.

	Both index workbooks store absolute paths from the machine that scanned
	them, but every one of them contains the system's PROJECT root as a
	segment -- which is also the directory Tomcat serves in production.
	"""
	folder = str(folder_path or "").replace("\\", "/")
	if "/PROJECT/" not in folder:
		return ""
	return folder.rsplit("/PROJECT/", 1)[1].strip("/") + "/" + str(file_name)


def _read_sheet(path, sheet_name):
	"""Yield each row of a sheet as a dict keyed by its header text."""
	if not os.path.isfile(path):
		frappe.throw(f"Workbook not found: {path}")

	book = openpyxl.load_workbook(path, read_only=True, data_only=True)
	try:
		if sheet_name not in book.sheetnames:
			frappe.throw(f"Sheet '{sheet_name}' not found in {os.path.basename(path)}")
		sheet = book[sheet_name]
		rows = sheet.iter_rows(values_only=True)
		headers = [str(h).strip() if h is not None else "" for h in next(rows, [])]
		for row in rows:
			yield dict(zip(headers, row))
	finally:
		book.close()


def build_file_index(proman_index_path, rndops_index_path):
	"""(source_system, project_code) -> [{file_name, rel_path, file_ext}]"""
	index = {}

	for source_system, path in (("Proman", proman_index_path), ("R&D OPS", rndops_index_path)):
		for row in _read_sheet(path, INDEX_SHEET):
			file_name = row.get("Excel File Name")
			code = extract_code(row.get("Project Number") or file_name)
			if not code and PDF_FILE_RE.search(str(file_name or "")):
				employee_id = pdf_employee_id(
					file_name, row.get("Employee ID"), row.get("Folder Path")
				)
				code = pdf_code(employee_id) if employee_id else ""
			rel_path = _rel_path(row.get("Folder Path"), file_name)
			if not (code and rel_path):
				continue
			index.setdefault((source_system, code), []).append(
				{
					"file_name": str(file_name),
					"rel_path": rel_path,
					"file_ext": os.path.splitext(str(file_name))[1].lower(),
				}
			)

	for files in index.values():
		files.sort(key=lambda f: f["file_name"])

	return index


def decode_project_code(code):
	"""Split a legacy project code into its six fixed slots, or None if it is malformed.

	    xxCECNLxBEL00222xxAD426
	    ^^^^                     dept          4  ("xx" pads a 2-letter department)
	        ^^^                  type_code     3  (CNL consultancy, SPN sponsored, ...)
	           ^^^^              agency        4
	               ^^^^^         emp_id        5  zero-padded PI employee id
	                    ^^^^     pi_initials 3-4  (CODE_RE allows either width)
	                        ^^^  serial        3  per-PI running number

	Only `emp_id` sits at a fixed offset from both ends; `pi_initials` is 3 chars in 45 of
	the ~3500 indexed codes, so the trailing slots are anchored to the end of the string
	rather than counted forward -- a fixed `[16:20]` would silently shear those.

	`emp_id`/`serial` come back as ints (leading zeros dropped, so they compare equal to
	the legacy databases' unpadded `empId`); the alphabetic slots stay verbatim, padding
	`X`s and all, so two codes are only ever compared like for like.

	Caveat on the alphabetic slots: a handful of legacy codes overflow a slot -- a 5-char
	department ("CHEME...") or agency ("...xMOCP...") -- and CODE_RE can only match them
	by sliding one character right, which shifts everything ahead of the employee id.
	Measured against both legacy databases: 16 of 3935 codes, plus ~8 whose `type_code`
	ends up nonsense. It is not corrected here because `extract_code` -- and therefore
	the stored `project_code` join key -- has always matched this way, on both sides of
	the join, so the shift is self-consistent. `emp_id` and `serial` are unaffected in
	every case (the regex pins its digit groups), which is why matching keys on those two
	and the rest are treated as display only.
	"""
	code = _normalize_code(code)
	if len(code) not in (22, 23):
		return None

	emp_id, serial = code[11:16], code[-3:]
	if not (emp_id.isdigit() and serial.isdigit()):
		return None

	return {
		"dept": code[0:4],
		"type_code": code[4:7],
		"agency": code[7:11],
		"emp_id": int(emp_id),
		"pi_initials": code[16:-3],
		"serial": int(serial),
	}


def is_excluded_status(status):
	return str(status or "").strip() in EXCLUDED_LEGACY_STATUSES


def excluded_project_codes(source_system, warnings=None):
	"""Normalised codes of one system's cancelled/rejected projects.

	A project number can carry several rows -- a resubmission after a cancellation is a
	new row against the same number -- so a code is only dead when *every* row for it is.
	Folding that here (rather than in SQL) keeps `db_source` a plain reader.

	Never fatal: a system that is unconfigured or unreachable yields an empty set plus a
	warning, so an import still runs with the file server alone.
	"""
	if not is_configured(source_system):
		if warnings is not None:
			warnings.append(
				f"{source_system}: no database configured -- cancelled/rejected projects "
				f"could not be filtered out of the file index."
			)
		return set()

	try:
		rows = fetch_project_statuses(source_system)
	except LegacyDbError as exc:
		if warnings is not None:
			warnings.append(f"{source_system}: status filter skipped -- {exc}")
		return set()

	statuses = {}
	for row in rows:
		code = _normalize_code(row.get("projectNumber"))
		if code:
			statuses.setdefault(code, []).append(row.get("projectStatus"))

	return {
		code
		for code, code_statuses in statuses.items()
		if all(is_excluded_status(status) for status in code_statuses)
	}


def _fallback_keys(code):
	"""Progressively looser join keys for one code, most specific first.

	The file name and the database disagree on the padding slots often enough that ~1284
	of the indexed codes fail an exact join, while `emp_id` and `serial` -- the two purely
	numeric slots -- still agree. Departments are included as a first pass so that the
	tighter key wins whenever it can.
	"""
	slots = decode_project_code(code)
	if not slots:
		return []
	return [
		(slots["dept"], slots["emp_id"], slots["serial"]),
		(slots["emp_id"], slots["serial"]),
	]


def build_fallback_index(codes):
	"""key -> code, for keys that identify exactly one code.

	Ambiguous keys are dropped rather than resolved arbitrarily: `(emp_id, serial)` maps
	to more than one project for 71 Proman and 45 R&D OPS codes, and attaching a
	spreadsheet to the wrong project is worse than showing it without a title.
	"""
	candidates = {}
	for code in codes:
		for key in _fallback_keys(code):
			candidates.setdefault(key, set()).add(code)

	return {key: next(iter(matches)) for key, matches in candidates.items() if len(matches) == 1}


def resolve_code(code, exact, fallback):
	"""Best match for `code`: exact first, then the tiered fallback keys."""
	if code in exact:
		return code
	for key in _fallback_keys(code):
		match = fallback.get(key)
		if match:
			return match
	return None


def rebuild_file_index(file_index, batch, warnings=None):
	"""Replace Legacy File Index with a flat, employee-id-keyed view of `file_index`.

	`Legacy Project Mapping.files` only carries files for projects that were migrated
	into Pragati. This table carries every indexed file regardless, so a PI can still
	find old projects that never made it across -- and so R&D OPS files stay findable
	even when its database is unreachable.

	Cancelled and rejected projects are dropped here rather than at read time, so every
	consumer of the table inherits the filter.

	Replaced wholesale, like the mappings: the index workbooks are the source of truth.
	"""
	rows = []
	skipped = 0
	skipped_excluded = 0
	excluded_by_system = {
		source_system: excluded_project_codes(source_system, warnings)
		for source_system in SOURCE_SYSTEMS
	}

	for (source_system, code), files in file_index.items():
		if code in excluded_by_system.get(source_system, ()):
			skipped_excluded += len(files)
			continue

		slots = decode_project_code(code) or decode_pdf_code(code)
		if slots is None:
			skipped += len(files)
			continue

		for entry in files:
			rows.append(
				(
					frappe.generate_hash(length=10),
					source_system,
					code,
					slots["emp_id"],
					slots["dept"],
					slots["type_code"],
					slots["agency"],
					slots["pi_initials"],
					slots["serial"],
					entry["file_name"],
					entry["rel_path"],
					entry["file_ext"],
					batch,
				)
			)

	frappe.db.delete("Legacy File Index")
	if rows:
		frappe.db.bulk_insert(
			"Legacy File Index",
			fields=[
				"name",
				"source_system",
				"project_code",
				"emp_id",
				"dept_slot",
				"type_code",
				"agency_slot",
				"pi_initials",
				"serial",
				"file_name",
				"rel_path",
				"file_ext",
				"import_batch",
			],
			values=rows,
		)
	frappe.db.commit()

	return {
		"indexed_rows": len(rows),
		"skipped_unparseable_code": skipped,
		"skipped_cancelled_rejected": skipped_excluded,
	}


def _upsert(docname, mapping_row, files, batch):
	if frappe.db.exists("Legacy Project Mapping", docname):
		doc = frappe.get_doc("Legacy Project Mapping", docname)
	else:
		doc = frappe.new_doc("Legacy Project Mapping")
		doc.project_registration = docname

	doc.source_system = mapping_row["source_system"]
	doc.old_project_number = mapping_row["old_project_number"]
	doc.old_project_title = mapping_row["old_project_title"]
	doc.old_pi_name = mapping_row["old_pi_name"]
	doc.old_status = mapping_row["old_status"]
	doc.match_method = mapping_row["match_method"]
	doc.import_batch = batch
	doc.last_imported_on = datetime.now()

	doc.set("files", [])
	for entry in files:
		doc.append("files", entry)

	doc.flags.ignore_permissions = True
	doc.save()
	return doc


def import_legacy_mapping(mapping_path, proman_index_path, rndops_index_path, dry_run=False):
	"""Upsert one Legacy Project Mapping per migrated Pragati project."""
	batch = datetime.now().strftime("%Y%m%d%H%M%S")
	file_index = build_file_index(proman_index_path, rndops_index_path)

	stats = {
		"batch": batch,
		"dry_run": bool(dry_run),
		"indexed_files": sum(len(v) for v in file_index.values()),
		"index_rows": 0,
		"index_skipped_unparseable_code": 0,
		"index_skipped_cancelled_rejected": 0,
		"migrated_rows": 0,
		"skipped_cancelled_rejected": 0,
		"created": 0,
		"updated": 0,
		"with_files": 0,
		"with_files_via_fallback": 0,
		"without_files": 0,
		"unknown_project_no": 0,
		"removed_stale": 0,
		"warnings": [],
	}
	touched = 0

	# Independent of the mapping workbook -- the index is keyed by employee id, not by
	# whether a project was migrated, so it is rebuilt from the two index workbooks alone.
	if not dry_run:
		index_stats = rebuild_file_index(file_index, batch, stats["warnings"])
		stats["index_rows"] = index_stats["indexed_rows"]
		stats["index_skipped_unparseable_code"] = index_stats["skipped_unparseable_code"]
		stats["index_skipped_cancelled_rejected"] = index_stats["skipped_cancelled_rejected"]

	# Codes the file names carry, per system, plus the looser keys they can also be
	# reached by -- built once, since a mapping row's exact lookup misses often.
	codes_by_system = {system: set() for system in SOURCE_SYSTEMS}
	for system, code in file_index:
		codes_by_system.setdefault(system, set()).add(code)
	fallback_by_system = {
		system: build_fallback_index(codes) for system, codes in codes_by_system.items()
	}

	for row in _read_sheet(mapping_path, MAPPING_SHEET):
		if str(row.get("Migrated to Pragati") or "").strip().lower() != "yes":
			continue
		# A cancelled or rejected project keeps no mapping, so its Legacy Records tab
		# stays empty even if it was matched into Pragati.
		if is_excluded_status(row.get("Old Status")):
			stats["skipped_cancelled_rejected"] += 1
			continue
		stats["migrated_rows"] += 1

		pragati_no = str(row.get("Pragati Project No") or "").strip()
		source_system = str(row.get("Source System") or "").strip()
		if not pragati_no or source_system not in SOURCE_SYSTEMS:
			stats["warnings"].append(f"Skipped row with project_no={pragati_no!r} source={source_system!r}")
			continue

		# project_no is not unique in Pragati -- a handful are shared by several
		# Project Registration docs, and each of them gets its own mapping.
		docnames = frappe.get_all(
			"Project Registration", filters={"project_no": pragati_no}, pluck="name"
		)
		if not docnames:
			stats["unknown_project_no"] += 1
			stats["warnings"].append(f"No Project Registration with project_no {pragati_no}")
			continue

		old_number = str(row.get("Old Project Number") or "").strip()
		code = _normalize_code(old_number)
		matched_code = resolve_code(
			code, codes_by_system.get(source_system, ()), fallback_by_system.get(source_system, {})
		)
		files = file_index.get((source_system, matched_code), []) if matched_code else []
		if files:
			stats["with_files"] += 1
			if matched_code != code:
				stats["with_files_via_fallback"] += 1
		else:
			stats["without_files"] += 1

		mapping_row = {
			"source_system": source_system,
			"old_project_number": old_number,
			"old_project_title": row.get("Old Project Title"),
			"old_pi_name": row.get("Old PI Name"),
			"old_status": row.get("Old Status"),
			"match_method": row.get("Match Method"),
		}

		for docname in docnames:
			existed = frappe.db.exists("Legacy Project Mapping", docname)
			if not dry_run:
				_upsert(docname, mapping_row, files, batch)
				touched += 1
				if touched % COMMIT_EVERY == 0:
					frappe.db.commit()
			stats["updated" if existed else "created"] += 1

	# A regenerated mapping can drop a project that previously matched. Anything
	# this run did not touch is no longer a confirmed migration, so it goes --
	# otherwise the project would keep showing a legacy record that the matcher
	# has since rejected.
	# (Skipped on a dry run, where nothing was stamped with this batch and every
	# existing record would therefore look stale.)
	# `touched` guards against a wrong or empty workbook pruning every mapping.
	if not dry_run and touched:
		stale = frappe.get_all(
			"Legacy Project Mapping", filters={"import_batch": ["!=", batch]}, pluck="name"
		)
		stats["removed_stale"] = len(stale)
		for docname in stale:
			frappe.delete_doc("Legacy Project Mapping", docname, ignore_permissions=True, force=True)
		frappe.db.commit()

	return stats
