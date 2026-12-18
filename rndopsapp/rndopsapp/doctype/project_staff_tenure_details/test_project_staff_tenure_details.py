# Copyright (c) 2026, rndops and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestProjectStaffTenureDetails(FrappeTestCase):
	def test_bad_date_year_is_rejected(self):
		doc = frappe.get_doc({
			"doctype": "Project Staff Tenure Details",
			"pstd_joining_date": "0216-10-17",
		})
		with self.assertRaises(frappe.ValidationError):
			doc.validate()

	def test_valid_and_empty_dates_pass(self):
		for value in ("2026-10-17", ""):
			doc = frappe.get_doc({
				"doctype": "Project Staff Tenure Details",
				"pstd_joining_date": value,
			})
			doc.validate()
