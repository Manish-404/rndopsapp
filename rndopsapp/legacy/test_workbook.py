"""What the legacy Excel parser must never do quietly: lose an error, a row, a column or a sheet.

Every workbook here is invented and built in memory; no site or legacy file server is needed.
"""

import struct
import unittest
from io import BytesIO
from unittest.mock import patch

import frappe
import openpyxl

from rndopsapp.legacy import api, details_workbook, my_api
from rndopsapp.legacy.workbook import parse_workbook

EXTENSIONS = (".xls", ".xlsx")


class Error(str):
	"""Marks a value to be written as an Excel error cell rather than as text."""


BLANK = object()  # a stored but empty cell, as left behind by formatting

XLS_ERROR_CODES = {
	"#NULL!": 0,
	"#DIV/0!": 7,
	"#VALUE!": 15,
	"#REF!": 23,
	"#NAME?": 29,
	"#NUM!": 36,
	"#N/A": 42,
}


def _record(code, data=b""):
	return struct.pack("<HH", code, len(data)) + data


def _bof(kind):
	return _record(0x0809, struct.pack("<HHHHII", 0x0600, kind, 0, 0, 0, 0))


def _xls_cell(row, col, value):
	position = struct.pack("<HHH", row, col, 0)
	if value is BLANK:
		return _record(0x0201, position)
	if isinstance(value, Error):
		return _record(0x0205, position + struct.pack("<BB", XLS_ERROR_CODES[value], 1))
	if isinstance(value, str):
		return _record(0x0204, position + struct.pack("<HB", len(value), 0) + value.encode("latin-1"))
	return _record(0x0203, position + struct.pack("<d", value))


def _make_xls(sheets):
	"""A minimal BIFF8 stream; xlwt is not in the bench environment."""
	bodies = [
		_bof(0x0010)
		+ b"".join(_xls_cell(row, col, value) for (row, col), value in sorted(cells.items()))
		+ _record(0x000A)
		for cells in sheets.values()
	]

	def globals_stream(offsets):
		bounds = b"".join(
			_record(0x0085, struct.pack("<IBBBB", offset, 0, 0, len(name), 0) + name.encode("latin-1"))
			for name, offset in zip(sheets, offsets, strict=True)
		)
		return _bof(0x0005) + bounds + _record(0x000A)

	offsets = []
	position = len(globals_stream([0] * len(sheets)))
	for body in bodies:
		offsets.append(position)
		position += len(body)

	return globals_stream(offsets) + b"".join(bodies)


def _make_xlsx(sheets):
	book = openpyxl.Workbook()
	book.remove(book.active)
	for name, cells in sheets.items():
		sheet = book.create_sheet(name)
		for (row, col), value in cells.items():
			cell = sheet.cell(row=row + 1, column=col + 1)
			if value is BLANK:
				cell.number_format = "0.00"
				continue
			cell.value = str(value) if isinstance(value, str) else value
			if isinstance(value, str):
				cell.data_type = "e" if isinstance(value, Error) else "s"
	buffer = BytesIO()
	book.save(buffer)
	return buffer.getvalue()


def _make(extension, sheets):
	return _make_xls(sheets) if extension == ".xls" else _make_xlsx(sheets)


def _ledger(extra=None):
	cells = {(0, 0): "Head", (0, 1): "Amount", (1, 0): "Equipment", (1, 1): 1500}
	cells.update(extra or {})
	return {"Ledger": cells}


class TestLegacyWorkbook(unittest.TestCase):
	@classmethod
	def setUpClass(cls):
		# Whitelisted functions look at frappe.local.flags, which plain unittest never sets up.
		if not hasattr(frappe.local, "flags"):
			frappe.local.flags = frappe._dict()

	def parse(self, extension, sheets, **kwargs):
		return parse_workbook(_make(extension, sheets), f"invented{extension}", **kwargs)

	def first_sheet(self, extension, extra=None, **kwargs):
		return self.parse(extension, _ledger(extra), **kwargs)["sheets"][0]

	def test_error_cell_in_amount_column(self):
		for extension in EXTENSIONS:
			for error in XLS_ERROR_CODES:
				with self.subTest(extension=extension, error=error):
					sheet = self.first_sheet(extension, {(2, 1): Error(error)})
					self.assertEqual(sheet["rows"][2][1], f"#ERR:{error}")

	def test_text_that_looks_like_an_error_is_left_alone(self):
		for extension in EXTENSIONS:
			with self.subTest(extension=extension):
				sheet = self.first_sheet(extension, {(2, 1): "#REF!"})
				self.assertEqual(sheet["rows"][2][1], "#REF!")

	def test_data_within_limits_is_not_truncated(self):
		for extension in EXTENSIONS:
			with self.subTest(extension=extension):
				sheet = self.first_sheet(extension, {(499, 39): 1})
				self.assertFalse(sheet["truncated"])
				self.assertEqual(len(sheet["rows"]), 500)
				self.assertEqual(sheet["column_count"], 40)

	def test_data_beyond_limits_sets_truncated(self):
		cases = {
			"row 501": {(500, 1): 99},
			"blank row 501, data further down": {(500, 1): BLANK, (900, 1): 99},
			"column 41": {(1, 40): 99},
			"column far to the right of a late row": {(300, 120): "note"},
			"error cell in row 501": {(500, 1): Error("#REF!")},
			"error cell in column 41": {(1, 40): Error("#DIV/0!")},
		}
		for extension in EXTENSIONS:
			for label, extra in cases.items():
				with self.subTest(extension=extension, case=label):
					sheet = self.first_sheet(extension, extra)
					self.assertTrue(sheet["truncated"])
					self.assertLessEqual(len(sheet["rows"]), 500)
					self.assertLessEqual(sheet["column_count"], 40)

	def test_only_blank_cells_beyond_limits(self):
		extra = {(500, 1): BLANK, (900, 1): "   ", (1, 40): BLANK, (2, 45): "", (700, 60): BLANK}
		for extension in EXTENSIONS:
			with self.subTest(extension=extension):
				sheet = self.first_sheet(extension, extra)
				self.assertFalse(sheet["truncated"])
				self.assertEqual(len(sheet["rows"]), 2)

	def test_a_smaller_max_rows_also_reports_truncation(self):
		for extension in EXTENSIONS:
			with self.subTest(extension=extension):
				sheet = self.first_sheet(extension, {(9, 1): 5}, max_rows=3)
				self.assertTrue(sheet["truncated"])
				self.assertEqual(len(sheet["rows"]), 2)

	def test_twenty_one_sheets(self):
		sheets = {f"S{number}": {(0, 0): number} for number in range(21)}
		for extension in EXTENSIONS:
			with self.subTest(extension=extension):
				result = self.parse(extension, sheets)
				self.assertEqual(len(result["sheets"]), 20)
				self.assertEqual(result["sheet_count"], 21)

	def test_xlsx_that_understates_its_own_size(self):
		import re
		import zipfile

		source = BytesIO(_make_xlsx(_ledger({(600, 1): 99, (1, 40): 7})))
		target = BytesIO()
		with zipfile.ZipFile(source) as read, zipfile.ZipFile(target, "w") as write:
			for item in read.infolist():
				data = read.read(item)
				if item.filename.startswith("xl/worksheets/"):
					data = re.sub(rb'<dimension ref="[^"]*"', b'<dimension ref="A1:B2"', data)
				write.writestr(item, data)

		sheet = parse_workbook(target.getvalue(), "invented.xlsx")["sheets"][0]
		self.assertTrue(sheet["truncated"])

	def test_both_endpoints_return_the_same_shape(self):
		row = frappe._dict(file_name="invented.xls", source_system="Proman", rel_path="a/invented.xls")
		raw = _make_xls(_ledger({(2, 1): Error("#REF!")}))

		with (
			patch.object(api, "_check_project_permission"),
			patch.object(api, "_resolve_file", return_value=row),
			patch.object(api, "_read", return_value=raw),
		):
			project = api.get_legacy_file_data("PRJ-TEST", row.rel_path)

		with (
			patch.object(my_api, "_resolve_own_file", return_value=row),
			patch.object(my_api, "read_file", return_value=raw),
		):
			mine = my_api.get_my_legacy_file_data("Proman", row.rel_path)

		self.assertEqual(project, mine)
		self.assertEqual(set(mine), {"file_name", "source_system", "size", "sheets", "sheet_count"})
		self.assertEqual(mine["sheet_count"], 1)
		self.assertEqual(mine["sheets"][0]["rows"][2][1], "#ERR:#REF!")

	def test_workbook_hints_ignore_error_cells(self):
		raw = _make_xls({"Ledger": {(0, 0): 1, (0, 1): "01-01-2020", (0, 2): Error("#NAME?")}})
		with patch.object(api, "read_file", return_value=raw):
			hints = details_workbook._workbook_hints(
				"Proman", [{"file_name": "invented.xls", "rel_path": "a/invented.xls"}]
			)
		self.assertIsNone(hints["client"])


if __name__ == "__main__":
	unittest.main()
