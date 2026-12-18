"""Shared validation for dates entered in Project Staff records."""

import frappe
from frappe import _
from frappe.utils import getdate


def validate_date_year(value, label, min_year=2000, max_year=2100):
	"""Reject populated dates whose year is outside the supported range."""
	if value in (None, ""):
		return

	date_value = getdate(value)
	if not min_year <= date_value.year <= max_year:
		frappe.throw(
			_("{0}: year must be between {1} and {2} (got {3}). Enter the year as 4 digits, e.g. 17-10-2026.").format(
				_(label), min_year, max_year, f"{date_value.year:04d}"
			)
		)
