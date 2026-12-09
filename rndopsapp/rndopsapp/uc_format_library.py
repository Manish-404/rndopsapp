# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

"""
UC Format Library: the agencies' UC / Statement of Expenditure format files, kept once in
MinIO and reused for every UC Request (design: docs/uc-request/uc-format-autofill-design.md,
§8.1, §8.7, §8.8 in the frontend repo).

One `UC Format Template` record per format file. Rules this module enforces:

- Files live under one dedicated MinIO path, site config `uc_format_library_prefix`
  (default "UC_Formats/"), at "<prefix><record>/v<version>/<file name>". The path never uses
  the title, so renaming a format, or moving it to another agency, never moves a file and
  never breaks the link an old UC Request holds.
- Replacing a file creates a new record (version + 1). The old one is retired, not changed,
  because UCs filled from it still point to it.
- A file already in the library (same SHA-256) is never stored twice.
- Delete only removes a format no UC Request has used; a used one is retired instead.
- .doc / .xls files are converted once, when added, to a .docx / .xlsx working copy (with
  LibreOffice, when it is installed on the server). The original is kept beside it.

Every change goes through these whitelisted methods (Desk users only read the doctype).
"""

import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile

import frappe
from frappe import _
from frappe.utils import cint, now_datetime

DOCTYPE = "UC Format Template"
CHILD_DOCTYPE = "UC Filled Document"
UC_REQUEST = "UC Request"
STAFF_ROLE = "staff, RnD"
BUCKET_URL_PREFIX = "/prod-rnd-files/"  # how every other module stores MinIO URLs
MAX_FILE_BYTES = 20 * 1024 * 1024

KIND_BY_EXT = {"docx": "Word", "doc": "Word", "xlsx": "Excel", "xls": "Excel", "pdf": "PDF"}
# Legacy formats converted once to a working copy (LibreOffice filter names)
CONVERT_TO = {"doc": "docx", "xls": "xlsx"}
DOCUMENT_TYPES = ("UC", "UC - Recurring", "UC - Non-Recurring", "Statement of Expenditure", "Other")
PAYMENT_MODES = ("Any", "TSA", "RTGS")
EDITABLE_DETAILS = ("title", "agency", "scheme", "document_type", "payment_mode", "source_link", "notes")
LIST_FIELDS = [
	"name", "title", "agency", "scheme", "document_type", "payment_mode", "status", "format_kind",
	"original_file_name", "file_url", "working_file_url", "conversion_note", "file_size", "version",
	"previous_version", "superseded_by", "source_link", "notes", "used_count", "last_used_on",
	"mapped_by", "mapped_on", "modified", "owner",
]
# States in which R&D Staff chooses the documents to fill (Prepare UC)
CHOOSE_STATES = ("Pending Staff Review",)


# ---------------------------------------------------------------- helpers


def _require_staff():
	roles = frappe.get_roles(frappe.session.user)
	if STAFF_ROLE not in roles and "System Manager" not in roles:
		frappe.throw(_("Only R&D Staff can manage the UC format library."), frappe.PermissionError)


def _prefix():
	"""The dedicated MinIO path of the library, "UC_Formats/" unless configured."""
	prefix = (frappe.conf.get("uc_format_library_prefix") or "UC_Formats/").strip().strip("/")
	if not prefix or any(p in ("", ".", "..") for p in prefix.split("/")):
		frappe.throw(_("Site config uc_format_library_prefix is invalid."))
	return prefix + "/"


def _service():
	from rndopsapp.minio import get_rnd_file_service

	return get_rnd_file_service()


def _ext(file_name):
	return (os.path.splitext(file_name or "")[1] or "").lstrip(".").lower()


def _safe_file_name(file_name):
	"""Keep the agency's own file name (staff recognise it), minus path and odd characters."""
	base = os.path.basename((file_name or "").replace("\\", "/")).strip()
	base = re.sub(r"[^\w.\- ()&]+", "_", base).strip(" .")
	if not base or _ext(base) not in KIND_BY_EXT:
		frappe.throw(_("Upload a .docx, .doc, .xlsx, .xls or .pdf file."))
	return base


def _decode(file_data):
	import base64

	data = file_data or ""
	if "," in data[:100]:
		data = data.split(",", 1)[1]
	try:
		content = base64.b64decode(data)
	except Exception:
		frappe.throw(_("The file could not be read."))
	if not content:
		frappe.throw(_("The file is empty."))
	if len(content) > MAX_FILE_BYTES:
		frappe.throw(_("The file is larger than {0} MB.").format(MAX_FILE_BYTES // (1024 * 1024)))
	return content


def _sha256(content):
	return hashlib.sha256(content).hexdigest()


def _key_from_url(url):
	"""The MinIO object key of a stored value: "/prod-rnd-files/…", "/Project_Registration/…"
	or a full MinIO URL. Same rules (and path sanitising) as the authenticated file route."""
	from rndopsapp.rndopsapp.file_api import _normalise_key

	return _normalise_key(url)


def _store(key, content, file_name):
	service = _service()
	service.storage.upload(key, content, service._mime(file_name))
	return BUCKET_URL_PREFIX + key


def _duplicate_of(file_hash, exclude=None):
	filters = {"file_hash": file_hash}
	if exclude:
		filters["name"] = ["!=", exclude]
	name = frappe.db.get_value(DOCTYPE, filters, "name", order_by="creation asc")
	return frappe.db.get_value(DOCTYPE, name, LIST_FIELDS, as_dict=True) if name else None


def _clean_details(details):
	details = json.loads(details) if isinstance(details, str) else (details or {})
	out = {k: (str(details.get(k)).strip() if details.get(k) is not None else None) for k in EDITABLE_DETAILS if k in details}
	if "document_type" in out and out["document_type"] not in DOCUMENT_TYPES:
		frappe.throw(_("Unknown document type: {0}").format(out["document_type"]))
	if "payment_mode" in out and out["payment_mode"] not in PAYMENT_MODES:
		frappe.throw(_("Unknown payment mode: {0}").format(out["payment_mode"]))
	for required in ("title", "agency"):
		if required in out and not out[required]:
			frappe.throw(_("{0} is required.").format(required.title()))
	return out


def _soffice():
	return shutil.which("soffice") or shutil.which("libreoffice")


# LibreOffice opens Excel / ODF workbooks without recalculating by default and shows each
# formula's saved result. Filled UC workbooks must show their new totals in the PDF, so
# every conversion runs with "always recalculate" (0) in its own throw-away profile.
_RECALC_PROFILE = """<?xml version="1.0" encoding="UTF-8"?>
<oor:items xmlns:oor="http://openoffice.org/2001/registry" xmlns:xs="http://www.w3.org/2001/XMLSchema" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
<item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="OOXMLRecalcMode" oor:op="fuse"><value>0</value></prop></item>
<item oor:path="/org.openoffice.Office.Calc/Formula/Load"><prop oor:name="ODFRecalcMode" oor:op="fuse"><value>0</value></prop></item>
</oor:items>
"""


def _write_recalc_profile(profile_dir):
	user = os.path.join(profile_dir, "user")
	os.makedirs(user, exist_ok=True)
	with open(os.path.join(user, "registrymodifications.xcu"), "w") as f:
		f.write(_RECALC_PROFILE)


def convert_legacy(content, file_name, target=None):
	"""Convert a file with LibreOffice: .doc / .xls to .docx / .xlsx, or (target="pdf")
	anything it opens to PDF.

	Returns (bytes, new file name, note). bytes is None when the file needs no conversion
	or could not be converted (note says why)."""
	ext = _ext(file_name)
	target = target or CONVERT_TO.get(ext)
	if not target:
		return None, None, None
	soffice = _soffice()
	if not soffice:
		return None, None, _("LibreOffice is not installed on the server, so this .{0} file was not converted. "
			"Open it in Word / Excel, save it as .{1} and replace the file.").format(ext, target)
	work = tempfile.mkdtemp(prefix="ucfmt_")
	try:
		_write_recalc_profile(os.path.join(work, "profile"))
		src = os.path.join(work, "source." + ext)
		with open(src, "wb") as f:
			f.write(content)
		result = subprocess.run(
			[soffice, f"-env:UserInstallation=file://{work}/profile", "--headless", "--norestore",
			 "--convert-to", target, "--outdir", os.path.join(work, "out"), src],
			capture_output=True, timeout=120,
		)
		out = os.path.join(work, "out", "source." + target)
		if result.returncode != 0 or not os.path.exists(out):
			frappe.log_error(result.stderr.decode(errors="replace")[:2000], "UC format conversion failed")
			return None, None, _("LibreOffice could not convert this file. Save it as .{0} and replace the file.").format(target)
		with open(out, "rb") as f:
			converted = f.read()
		return converted, os.path.splitext(file_name)[0] + "." + target, None
	except subprocess.TimeoutExpired:
		return None, None, _("Converting the file took too long. Save it as .{0} and replace the file.").format(target)
	finally:
		shutil.rmtree(work, ignore_errors=True)


def _create(content, file_name, details, previous=None):
	"""Store a new library record and its file(s). `previous` is the record being replaced."""
	file_name = _safe_file_name(file_name)
	file_hash = _sha256(content)
	duplicate = _duplicate_of(file_hash)
	if duplicate:
		return {"status": "duplicate", "existing": duplicate}

	doc = frappe.get_doc({
		"doctype": DOCTYPE,
		**details,
		"format_kind": KIND_BY_EXT[_ext(file_name)],
		"original_file_name": file_name,
		"file_hash": file_hash,
		"file_size": len(content),
		"version": (cint(previous.version) + 1) if previous else 1,
		"previous_version": previous.name if previous else None,
		"status": "File only",
	})
	doc.insert(ignore_permissions=True)

	folder = f"{_prefix()}{doc.name}/v{doc.version}/"
	updates = {"file_url": _store(folder + file_name, content, file_name)}
	converted, converted_name, note = convert_legacy(content, file_name)
	if converted:
		updates["working_file_url"] = _store(folder + "working/" + converted_name, converted, converted_name)
	updates["conversion_note"] = note
	doc.db_set(updates, update_modified=False)
	return {"status": "success", "format": frappe.db.get_value(DOCTYPE, doc.name, LIST_FIELDS, as_dict=True)}


def _is_used(name):
	return bool(frappe.db.exists(CHILD_DOCTYPE, {"uc_format_template": name}))


# ---------------------------------------------------------------- library


@frappe.whitelist()
def list_formats(search=None, include_retired=0):
	"""Every library format, newest version first within each agency."""
	filters = {} if cint(include_retired) else {"status": ["!=", "Retired"]}
	or_filters = None
	if search:
		like = f"%{search.strip()}%"
		or_filters = [[f, "like", like] for f in ("title", "agency", "scheme", "original_file_name", "document_type")]
	rows = frappe.get_all(
		DOCTYPE, filters=filters, or_filters=or_filters, fields=LIST_FIELDS,
		order_by="agency asc, title asc, version desc", limit_page_length=0,
	)
	return {"status": "success", "data": rows, "prefix": _prefix()}


@frappe.whitelist()
def upload_format(file_name, file_data, details=None):
	"""Add a new format to the library. Returns {"status": "duplicate", "existing": …} when
	exactly the same file is already there."""
	_require_staff()
	clean = _clean_details(details)
	clean.setdefault("title", os.path.splitext(os.path.basename(file_name or ""))[0])
	if not clean.get("agency"):
		frappe.throw(_("Agency is required."))
	return _create(_decode(file_data), file_name, clean)


@frappe.whitelist()
def update_format_details(name, details):
	"""Rename a format or change its details. The file in MinIO is never moved."""
	_require_staff()
	doc = frappe.get_doc(DOCTYPE, name)
	doc.update(_clean_details(details))
	doc.save(ignore_permissions=True)
	return {"status": "success", "format": frappe.db.get_value(DOCTYPE, name, LIST_FIELDS, as_dict=True)}


@frappe.whitelist()
def replace_format_file(name, file_name, file_data):
	"""A newer version of the agency's form: stored as a new record (version + 1) with the
	same details; the old record is retired and points to the new one."""
	_require_staff()
	old = frappe.get_doc(DOCTYPE, name)
	if old.superseded_by:
		frappe.throw(_("This format was already replaced by {0}. Replace that one instead.").format(old.superseded_by))
	details = {k: old.get(k) for k in EDITABLE_DETAILS}
	result = _create(_decode(file_data), file_name, details, previous=old)
	if result["status"] == "success":
		old.db_set({"status": "Retired", "superseded_by": result["format"]["name"]})
	return result


@frappe.whitelist()
def set_format_status(name, status):
	"""Retire a format (hidden when choosing) or restore it."""
	_require_staff()
	if status not in ("Retired", "Active"):
		frappe.throw(_("Status must be Retired or Active."))
	doc = frappe.get_doc(DOCTYPE, name)
	if status == "Active":
		if doc.superseded_by:
			frappe.throw(_("This version was replaced by {0}. Restore that one instead.").format(doc.superseded_by))
		# Ready = the format has a saved field layout and fills on pick
		status = "Ready" if doc.field_mapping else "File only"
	doc.db_set("status", status)
	return {"status": "success", "format": frappe.db.get_value(DOCTYPE, name, LIST_FIELDS, as_dict=True)}


@frappe.whitelist()
def delete_format(name):
	"""Delete a format no UC Request has used, with its files. A used one must be retired."""
	_require_staff()
	doc = frappe.get_doc(DOCTYPE, name)
	if _is_used(name) or cint(doc.used_count):
		frappe.throw(_("This format has been used by a UC Request, so it can't be deleted. Retire it instead."))

	service = _service()
	for obj in service.storage.list_prefix(f"{_prefix()}{name}/"):
		service.storage.delete(obj.object_name)
	# Keep the version chain consistent around the deleted record
	frappe.db.set_value(DOCTYPE, {"previous_version": name}, "previous_version", doc.previous_version)
	if doc.previous_version:
		frappe.db.set_value(DOCTYPE, doc.previous_version, "superseded_by", None)
	frappe.delete_doc(DOCTYPE, name, ignore_permissions=True, force=True)
	return {"status": "success"}


@frappe.whitelist()
def find_by_file(file_url):
	"""The library format whose file is byte-for-byte the given stored file (e.g. a PI's
	upload), or None."""
	_require_staff()
	result = _service().get_file(_key_from_url(file_url))
	if not result.get("status"):
		frappe.throw(_("File not found"), frappe.DoesNotExistError)
	return {"status": "success", "match": _duplicate_of(_sha256(result["data"]["content"]))}


# ---------------------------------------------------------------- documents on a UC Request


def _uc_for_staff(docname):
	_require_staff()
	doc = frappe.get_doc(UC_REQUEST, docname)
	if (doc.workflow_state or "") not in CHOOSE_STATES:
		frappe.throw(_("Documents can only be chosen while the request is pending Staff review."))
	return doc


@frappe.whitelist()
def add_uc_document(docname, document_title, uc_format_template=None, file_url=None, source=None):
	"""Add one document to fill to a UC Request: a library format, or (source "PI Upload" /
	"Staff Upload") a file that is not in the library yet."""
	doc = _uc_for_staff(docname)
	document_title = (document_title or "").strip()
	if not document_title:
		frappe.throw(_("Document name is required."))

	row = {"document_title": document_title, "fill_status": "Not started"}
	if uc_format_template:
		fmt = frappe.get_doc(DOCTYPE, uc_format_template)
		if fmt.status == "Retired":
			frappe.throw(_("{0} is retired. Choose a current format.").format(fmt.title))
		if fmt.format_kind != "PDF" and fmt.original_file_name and _ext(fmt.original_file_name) in CONVERT_TO and not fmt.working_file_url:
			frappe.throw(_("{0} has not been converted yet: {1}").format(fmt.title, fmt.conversion_note or ""))
		row.update(
			source="Library", uc_format_template=fmt.name, format_version=fmt.version,
			format_kind=fmt.format_kind, source_file=fmt.working_file_url or fmt.file_url,
			# A Ready format brings its field layout, so the document fills straight away
			field_mapping=fmt.field_mapping or None,
		)
	else:
		if source not in ("PI Upload", "Staff Upload") or not file_url:
			frappe.throw(_("Choose a library format or a file."))
		ext = _ext(file_url.split("?")[0])
		if ext not in KIND_BY_EXT:
			frappe.throw(_("Only .docx, .doc, .xlsx, .xls and .pdf files can be filled."))
		row.update(source=source, format_kind=KIND_BY_EXT[ext], source_file=file_url)

	doc.append("uc_documents", row)
	doc.flags.ignore_permissions = True
	doc.save()
	if uc_format_template:
		frappe.db.set_value(DOCTYPE, uc_format_template, {
			"used_count": cint(frappe.db.get_value(DOCTYPE, uc_format_template, "used_count")) + 1,
			"last_used_on": now_datetime(),
		}, update_modified=False)
	frappe.db.commit()
	return {"status": "success", "uc_documents": [r.as_dict() for r in doc.uc_documents]}


@frappe.whitelist()
def remove_uc_document(docname, row_name):
	doc = _uc_for_staff(docname)
	row = next((r for r in doc.uc_documents if r.name == row_name), None)
	if not row:
		frappe.throw(_("Document not found on this request."))
	doc.remove(row)
	doc.flags.ignore_permissions = True
	doc.save()
	frappe.db.commit()
	return {"status": "success", "uc_documents": [r.as_dict() for r in doc.uc_documents]}


# ---------------------------------------------------------------- first load


def _guess_from_path(rel_path):
	"""(agency, scheme, payment_mode, document_type, title) from a path like
	"Format_SERB_TARE/TSA/Utilization Certificate.docx"."""
	parts = rel_path.replace("\\", "/").split("/")
	folder = parts[0] if len(parts) > 1 else ""
	tokens = re.sub(r"^Format_?", "", folder, flags=re.I).split("_") if folder else []
	agency = tokens[0].strip() if tokens and tokens[0].strip() else "Other"
	# "TSA" / "RTGS" is the payment mode wherever it appears (Format_SERB_TSA, …/TSA/…)
	modes = [t.upper() for t in tokens[1:] + parts[1:-1] if t.upper() in ("TSA", "RTGS")]
	mode = modes[0] if modes else "Any"
	scheme = " ".join(t for t in tokens[1:] if t and t.upper() not in ("TSA", "RTGS")).strip() or None
	stem = os.path.splitext(parts[-1])[0]
	low = re.sub(r"[\s_]+", " ", stem.lower())
	has_uc = re.search(r"utili[sz]ation|\buc\b", low)
	has_soe = re.search(r"statement of (expenditure|accounts)|\bsoe\b", low)
	if has_uc and has_soe:
		dtype = "UC"  # one file holding both, e.g. DBT RA "UC and SoE"
	elif has_soe:
		dtype = "Statement of Expenditure"
	elif re.search(r"non[ -]?recurring|\bnr\b", low):
		dtype = "UC - Non-Recurring"
	elif re.search(r"\brecurring\b|\br\b", low):
		dtype = "UC - Recurring"
	elif re.search(r"utili[sz]ation|\buc\b", low):
		dtype = "UC"
	else:
		dtype = "Other"
	clean_stem = re.sub(r"\s+", " ", stem.replace("_", " ")).strip()
	title = " ".join(x for x in (agency, scheme, mode if mode != "Any" else None) if x) + " - " + clean_stem
	return agency, scheme, mode, dtype, title


def import_folder(path, dry_run=0):
	"""One-time load of an existing collection of formats into the library.

	    bench --site <site> execute rndopsapp.rndopsapp.uc_format_library.import_folder \\
	        --kwargs '{"path": "/path/to/All Formats", "dry_run": 1}'

	Folders are read as Format_<Agency>[_<Scheme>]/[TSA|RTGS]/<file>. Exact duplicates are
	skipped. Every file is registered as "File only"; Staff maps them afterwards."""
	if frappe.session.user != "Administrator":
		_require_staff()
	root = os.path.abspath(path)
	if not os.path.isdir(root):
		frappe.throw(_("Not a folder: {0}").format(root))

	report = {"added": [], "duplicates": [], "skipped": [], "errors": []}
	seen = {}  # hash -> first path in this run (a dry run stores nothing to compare against)
	for dirpath, _dirs, files in sorted(os.walk(root)):
		for fn in sorted(files):
			full = os.path.join(dirpath, fn)
			rel = os.path.relpath(full, root)
			if fn.startswith(("~$", ".")) or _ext(fn) not in KIND_BY_EXT:
				report["skipped"].append(rel)
				continue
			agency, scheme, mode, dtype, title = _guess_from_path(rel)
			with open(full, "rb") as f:
				content = f.read()
			file_hash = _sha256(content)
			existing = _duplicate_of(file_hash)
			if existing:
				report["duplicates"].append(f"{rel} = {existing.name} ({existing.title})")
				continue
			if file_hash in seen:
				report["duplicates"].append(f"{rel} = {seen[file_hash]}")
				continue
			seen[file_hash] = rel
			if cint(dry_run):
				report["added"].append(f"{rel} -> [{agency} | {scheme or '-'} | {mode} | {dtype}] {title}")
				continue
			try:
				res = _create(content, fn, {
					"title": title, "agency": agency, "scheme": scheme, "payment_mode": mode, "document_type": dtype,
					"notes": f"Imported from {rel}",
				})
				if res["status"] == "duplicate":
					report["duplicates"].append(f"{rel} = {res['existing'].name}")
				else:
					f_ = res["format"]
					report["added"].append(f"{rel} -> {f_.name} {f_.title}" + (f"  [{f_.conversion_note}]" if f_.conversion_note else ""))
				frappe.db.commit()
			except Exception as e:
				frappe.db.rollback()
				report["errors"].append(f"{rel}: {e}")
	return report


# ---------------------------------------------------------------- filling (M2)


def _json_text(value, what):
	"""Validate a JSON payload from the browser and return it as compact text."""
	if value in (None, ""):
		return None
	data = json.loads(value) if isinstance(value, str) else value
	if not isinstance(data, dict):
		frappe.throw(_("{0} must be a JSON object.").format(what))
	return json.dumps(data, separators=(",", ":"), ensure_ascii=False)


@frappe.whitelist()
def save_uc_document_fill(docname, row_name, field_mapping=None, filled_values=None, head_mapping=None, verified=0):
	"""Save one document's field layout, values and head mapping (Prepare UC). With
	verified=1 every field must be checked; the document is then marked Verified."""
	doc = _uc_for_staff(docname)
	row = next((r for r in doc.uc_documents if r.name == row_name), None)
	if not row:
		frappe.throw(_("Document not found on this request."))

	mapping_text = _json_text(field_mapping, "field_mapping")
	values_text = _json_text(filled_values, "filled_values")
	heads_text = _json_text(head_mapping, "head_mapping")

	if cint(verified):
		fields = (json.loads(mapping_text) if mapping_text else {}).get("fields") or []
		values = json.loads(values_text) if values_text else {}
		if not fields:
			frappe.throw(_("Add at least one field before marking the document verified."))
		unchecked = [f.get("id") for f in fields if not (values.get(f.get("id")) or {}).get("checked")]
		if unchecked:
			frappe.throw(_("{0} field(s) are not checked yet.").format(len(unchecked)))

	row.field_mapping = mapping_text
	row.filled_values = values_text
	row.head_mapping = heads_text
	if cint(verified):
		row.fill_status = "Verified"
		row.verified_by = frappe.session.user
		row.verified_on = now_datetime()
		# This verification's files come next (store_uc_document_outputs); an older copy's
		# PDF must not let the request be forwarded in the meantime
		row.filled_pdf = None
		row.filled_file = None
	else:
		# Any change after verification needs verifying again
		row.fill_status = "In progress" if (mapping_text or values_text) else "Not started"
		row.verified_by = None
		row.verified_on = None
	doc.flags.ignore_permissions = True
	doc.save()
	frappe.db.commit()
	return {"status": "success", "row": row.as_dict()}


@frappe.whitelist()
def save_mapping_to_library(docname, row_name):
	"""Save a document's field layout (not its values) to its library format, which then
	becomes Ready: the next UC that picks it fills automatically."""
	doc = _uc_for_staff(docname)
	row = next((r for r in doc.uc_documents if r.name == row_name), None)
	if not row or not row.uc_format_template:
		frappe.throw(_("Only a document chosen from the library can save its layout there."))
	mapping = json.loads(row.field_mapping or "{}")
	if not mapping.get("fields"):
		frappe.throw(_("Save the document with at least one field first."))
	fmt = frappe.get_doc(DOCTYPE, row.uc_format_template)
	if fmt.status == "Retired":
		frappe.throw(_("{0} is retired; its layout can't be changed.").format(fmt.title))
	layout = {k: mapping[k] for k in ("version", "fields", "groupSets") if k in mapping}
	fmt.db_set({
		"field_mapping": json.dumps(layout, separators=(",", ":"), ensure_ascii=False),
		"status": "Ready",
		"mapped_by": frappe.session.user,
		"mapped_on": now_datetime(),
	})
	frappe.db.commit()
	return {"status": "success", "format": frappe.db.get_value(DOCTYPE, fmt.name, LIST_FIELDS, as_dict=True)}


@frappe.whitelist()
def get_previous_head_mapping(docname, uc_format_template):
	"""The head mapping used for the same format in this project's most recent other UC
	Request, to pre-select the heads (design §11.2). None when there is none."""
	_require_staff()
	project_no = frappe.db.get_value(UC_REQUEST, docname, "project_no")
	if not project_no or not uc_format_template:
		return {"status": "success", "head_mapping": None}
	rows = frappe.db.sql(
		"""SELECT d.head_mapping FROM `tabUC Filled Document` d
		JOIN `tabUC Request` r ON r.name = d.parent
		WHERE d.parenttype = 'UC Request' AND r.project_no = %s AND r.name != %s
		AND d.uc_format_template = %s AND IFNULL(d.head_mapping, '') != ''
		ORDER BY r.modified DESC LIMIT 1""",
		(project_no, docname, uc_format_template),
	)
	return {"status": "success", "head_mapping": json.loads(rows[0][0]) if rows else None}


@frappe.whitelist()
def set_uc_period(docname, kind, period_from=None, period_to=None):
	"""Staff sets the UC period while preparing (requests made before the period field
	existed have none). The UC Request controller checks the dates."""
	doc = _uc_for_staff(docname)
	doc.uc_period_kind = kind or None
	doc.uc_period_from = period_from or None
	doc.uc_period_to = period_to or None
	doc.flags.ignore_permissions = True
	doc.save()
	frappe.db.commit()
	return {"status": "success", "uc_period_kind": doc.uc_period_kind, "uc_period_from": doc.uc_period_from, "uc_period_to": doc.uc_period_to}


# ---------------------------------------------------------------- outputs (M3)


def _slug(text):
	return re.sub(r"[^A-Za-z0-9]+", "-", text or "").strip("-")[:60] or "document"


def _documents_folder(doc, row):
	return f"Project_Registration/{doc.project_no or 'unknown'}/UC/{doc.name}/documents/{row.idx}-{_slug(row.document_title)}"


@frappe.whitelist()
def store_uc_document_outputs(docname, row_name, docx_data=None, pdf_data=None):
	"""Store the filled agency file and its PDF for a verified document as the next
	numbered copy (Copy 1, Copy 2, … after each Put Back and re-verification)."""
	doc = _uc_for_staff(docname)
	row = next((r for r in doc.uc_documents if r.name == row_name), None)
	if not row:
		frappe.throw(_("Document not found on this request."))
	if row.fill_status != "Verified":
		frappe.throw(_("Mark the document verified before creating its files."))
	if not pdf_data:
		frappe.throw(_("The PDF is missing."))

	copies = json.loads(row.verified_copies or "[]")
	number = len(copies) + 1
	folder = f"{_documents_folder(doc, row)}/copy-{number}/"
	base = _slug(row.document_title)
	ext = _ext(row.source_file or "") or "docx"
	entry = {
		"copy": number,
		"on": str(now_datetime()),
		"by": frappe.session.user,
		"pdf": _store(folder + base + ".pdf", _decode(pdf_data), base + ".pdf"),
		"file": _store(folder + base + "." + ext, _decode(docx_data), base + "." + ext) if docx_data else None,
		"values": json.loads(row.filled_values or "{}"),
	}
	copies.append(entry)
	row.verified_copies = json.dumps(copies, separators=(",", ":"), ensure_ascii=False)
	row.filled_pdf = entry["pdf"]
	row.filled_file = entry["file"]
	doc.flags.ignore_permissions = True
	doc.save()
	frappe.db.commit()
	return {"status": "success", "row": row.as_dict(), "copy": number}


@frappe.whitelist()
def store_uc_combined_pdf(docname, pdf_data):
	"""One PDF of every document of the request, in order: the "UC Prepared by R&D
	Office" file the PI prints and signs."""
	doc = _uc_for_staff(docname)
	stamp = now_datetime().strftime("%Y%m%d-%H%M%S")
	url = _store(f"Project_Registration/{doc.project_no or 'unknown'}/UC/{doc.name}/combined/UC-{doc.name}-{stamp}.pdf",
		_decode(pdf_data), f"UC-{doc.name}.pdf")
	doc.db_set("staff_prepared_uc", url)
	frappe.db.commit()
	return {"status": "success", "staff_prepared_uc": url}


@frappe.whitelist()
def docx_to_pdf(file_name, file_data):
	"""PDF route A (design §13.2): LibreOffice turns the filled file into a PDF identical
	to it. {"status": "unavailable"} when LibreOffice is off or not installed, so the
	browser makes the PDF instead (route B)."""
	_require_staff()
	if (frappe.conf.get("uc_pdf_engine") or "auto") == "browser" or not _soffice():
		return {"status": "unavailable"}
	pdf, _name, note = convert_legacy(_decode(file_data), _safe_file_name(file_name), target="pdf")
	if not pdf:
		return {"status": "unavailable", "message": note}
	import base64

	return {"status": "success", "pdf": base64.b64encode(pdf).decode()}


def documents_block_forward(doc):
	"""Why the UC Request may not go to the PI yet, or None. Every chosen document must be
	verified. A request with no documents is only blocked once site config
	uc_documents_required is set, so requests already in the workflow keep moving."""
	rows = doc.get("uc_documents") or []
	if not rows:
		return _("Add the documents to fill (Documents to Fill) before forwarding.") if frappe.conf.get("uc_documents_required") else None
	pending = [r.document_title for r in rows if r.fill_status != "Verified" or not r.filled_pdf]
	if pending:
		return _("Verify every document before forwarding to the PI. Not verified yet: {0}").format(", ".join(pending))
	return None


# ---------------------------------------------------------------- viewing files


PREVIEW_OFFICE = {"doc", "docx", "xls", "xlsx", "odt", "ods", "rtf"}


@frappe.whitelist()
def preview_file(file_url):
	"""A Word / Excel file (as stored in MinIO) converted to PDF for viewing in the browser
	without downloading. Same access rule as the file route: any logged-in user.
	{"status": "unavailable"} when LibreOffice is not installed (the browser then shows a
	.docx itself, or offers the download)."""
	key = _key_from_url(file_url)
	ext = _ext(key)
	if ext not in PREVIEW_OFFICE:
		frappe.throw(_("Only Word and Excel files are converted for viewing."))
	if not _soffice():
		return {"status": "unavailable", "message": _("LibreOffice is not installed on the server.")}
	result = _service().get_file(key)
	if not result.get("status"):
		frappe.throw(_("File not found"), frappe.DoesNotExistError)
	content = result["data"]["content"]
	if len(content) > MAX_FILE_BYTES:
		return {"status": "unavailable", "message": _("The file is too large to view here.")}
	pdf, _name, note = convert_legacy(content, "preview." + ext, target="pdf")
	if not pdf:
		return {"status": "unavailable", "message": note}
	import base64

	return {"status": "success", "pdf": base64.b64encode(pdf).decode()}


# ---------------------------------------------------------------- setting up a format's fields in the library


def _clean_layout(field_mapping):
	"""The layout part of a mapping (fields + group sets), validated, as compact JSON."""
	data = json.loads(field_mapping) if isinstance(field_mapping, str) else (field_mapping or {})
	if not isinstance(data, dict) or not isinstance(data.get("fields"), list):
		frappe.throw(_("The layout must have a list of fields."))
	for f in data["fields"]:
		if not isinstance(f, dict) or not f.get("id") or not isinstance(f.get("anchor"), dict) or not isinstance(f.get("source"), dict):
			frappe.throw(_("The layout has a field without an id, a place or a source."))
	layout = {"version": 1, "fields": data["fields"], "groupSets": data.get("groupSets") or []}
	return json.dumps(layout, separators=(",", ":"), ensure_ascii=False)


@frappe.whitelist()
def get_format_layout(name):
	"""A library format's file and saved field layout, for setting up its fields and for a
	UC document that was added before the layout existed."""
	fmt = frappe.db.get_value(
		DOCTYPE, name,
		["name", "title", "version", "status", "format_kind", "file_url", "working_file_url", "field_mapping", "mapped_by", "mapped_on"],
		as_dict=True,
	)
	if not fmt:
		frappe.throw(_("Format not found"), frappe.DoesNotExistError)
	return {"status": "success", "format": fmt}


@frappe.whitelist()
def save_format_layout(name, field_mapping):
	"""Save a field layout straight to a library format (Set up fields in the library):
	where each value goes and what fills it. The format becomes Ready, so every UC that
	picks it fills automatically. An empty layout makes it File only again."""
	_require_staff()
	fmt = frappe.get_doc(DOCTYPE, name)
	if fmt.status == "Retired":
		frappe.throw(_("{0} is retired; its layout can't be changed.").format(fmt.title))
	layout = _clean_layout(field_mapping)
	has_fields = bool(json.loads(layout)["fields"])
	fmt.db_set({
		"field_mapping": layout if has_fields else None,
		"status": "Ready" if has_fields else "File only",
		"mapped_by": frappe.session.user if has_fields else None,
		"mapped_on": now_datetime() if has_fields else None,
	})
	frappe.db.commit()
	return {"status": "success", "format": frappe.db.get_value(DOCTYPE, name, LIST_FIELDS, as_dict=True)}
