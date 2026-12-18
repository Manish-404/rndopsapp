# Copyright (c) 2026, rndops and Contributors
# See license.txt

import frappe
from frappe.tests.utils import FrappeTestCase


class TestProjectStaffDetails(FrappeTestCase):
	def make_details(self, **values):
		return frappe.get_doc({"doctype": "Project Staff Details", **values})

	def test_bad_date_year_is_rejected_on_save(self):
		doc = self.make_details(ps_joining_date="0216-10-17")
		with self.assertRaises(frappe.ValidationError):
			doc.insert(ignore_permissions=True, ignore_mandatory=True)

	def test_bad_tenure_date_blocks_parent_save(self):
		doc = self.make_details(table_ymed=[{"pstd_joining_date": "0216-10-17"}])
		with self.assertRaises(frappe.ValidationError):
			doc.insert(ignore_permissions=True, ignore_mandatory=True)

	def test_valid_and_empty_dates_save(self):
		for values in (
			{"ps_joining_date": "2026-10-17"},
			{"ps_joining_date": ""},
		):
			self.make_details(**values).insert(ignore_permissions=True, ignore_mandatory=True)
