"""Turns a legacy Excel file into plain JSON rows the frontend can render as a table.

Practically all legacy files are BIFF `.xls`, which no browser can preview and
openpyxl cannot open -- those go through xlrd. The handful of `.xlsx` files go
through openpyxl. Both are already in the bench environment.

The frontend adds these rows up into money totals, so nothing may go missing quietly:
an Excel error is sent as "#ERR:<error>", a sheet says `truncated` when any non-blank
cell was left out, and `sheet_count` shows when whole sheets were.
"""

import datetime
import os
from io import BytesIO

MAX_SHEETS = 20
MAX_ROWS = 500
MAX_COLS = 40
ERROR_PREFIX = "#ERR:"


def _blank(row):
	return all(cell is None or str(cell).strip() == "" for cell in row)


def _trim(rows):
	while rows and _blank(rows[-1]):
		rows.pop()
	return rows


def _cut(full_rows, max_rows):
	"""Cut a sheet to the limits and report whether any non-blank cell was left out."""
	kept = []
	truncated = False

	for index, row in enumerate(full_rows):
		if index < max_rows:
			kept.append(row[:MAX_COLS])
			dropped = row[MAX_COLS:]
		else:
			dropped = row
		truncated = truncated or not _blank(dropped)
		# Nothing further down can change the answer once something is known to be cut.
		if truncated and index >= max_rows - 1:
			break

	return _trim(kept), truncated


def _xls_value(cell, datemode):
	import xlrd

	if cell.ctype == xlrd.XL_CELL_EMPTY or cell.ctype == xlrd.XL_CELL_BLANK:
		return None
	if cell.ctype == xlrd.XL_CELL_ERROR:
		return ERROR_PREFIX + xlrd.error_text_from_code.get(cell.value, "#UNKNOWN!")
	if cell.ctype == xlrd.XL_CELL_BOOLEAN:
		return bool(cell.value)
	if cell.ctype == xlrd.XL_CELL_DATE:
		try:
			parts = xlrd.xldate_as_tuple(cell.value, datemode)
		except Exception:
			return cell.value
		if parts[:3] == (0, 0, 0):
			return datetime.time(*parts[3:]).isoformat()
		return datetime.datetime(*parts).isoformat(sep=" ")
	if cell.ctype == xlrd.XL_CELL_NUMBER and float(cell.value).is_integer():
		return int(cell.value)
	return cell.value


def _parse_xls(raw, max_rows):
	import xlrd

	book = xlrd.open_workbook(file_contents=raw)
	sheets = []

	for sheet in book.sheets()[:MAX_SHEETS]:
		# A generator, because sheet.nrows can report the full 65536-row grid on these files.
		full_rows = (
			[_xls_value(cell, book.datemode) for cell in sheet.row(index)] for index in range(sheet.nrows)
		)
		rows, truncated = _cut(full_rows, max_rows)
		sheets.append({"name": sheet.name, "rows": rows, "truncated": truncated})

	return sheets, book.nsheets


def _xlsx_value(cell):
	value = cell.value
	# Only the cell type tells a real error apart from text that merely reads "#REF!".
	if cell.data_type == "e":
		return ERROR_PREFIX + str(value)
	if isinstance(value, (datetime.datetime, datetime.date, datetime.time)):
		return value.isoformat(sep=" ") if isinstance(value, datetime.datetime) else value.isoformat()
	return value


def _parse_xlsx(raw, max_rows):
	import openpyxl

	book = openpyxl.load_workbook(BytesIO(raw), read_only=True, data_only=True)
	sheets = []

	try:
		for sheet in book.worksheets[:MAX_SHEETS]:
			# The size a file declares for a sheet can be smaller than its contents, and
			# openpyxl would stop there. Read every cell that is actually stored.
			sheet.reset_dimensions()
			full_rows = ([_xlsx_value(cell) for cell in row] for row in sheet.iter_rows())
			rows, truncated = _cut(full_rows, max_rows)
			rows = [row + [None] * (MAX_COLS - len(row)) for row in rows]
			sheets.append({"name": sheet.title, "rows": rows, "truncated": truncated})
		sheet_count = len(book.worksheets)
	finally:
		book.close()

	return sheets, sheet_count


def parse_workbook(raw, file_name, max_rows=MAX_ROWS):
	"""Return {sheets: [{name, rows, truncated, column_count}], sheet_count}.

	`sheets` holds at most MAX_SHEETS; `sheet_count` counts every worksheet in the file.
	"""
	extension = os.path.splitext(file_name)[1].lower()
	parse = _parse_xls if extension == ".xls" else _parse_xlsx
	sheets, sheet_count = parse(raw, max_rows)

	# Pad every row to the widest one so the frontend can render a rectangular table.
	for sheet in sheets:
		width = max((len(row) for row in sheet["rows"]), default=0)
		sheet["rows"] = [row + [None] * (width - len(row)) for row in sheet["rows"]]
		sheet["column_count"] = width

	return {"sheets": sheets, "sheet_count": sheet_count}
