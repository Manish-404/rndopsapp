# Copyright (c) 2026, rndops and Contributors
# See license.txt

import frappe
from frappe import ValidationError
from frappe.tests.utils import FrappeTestCase


class TestProjectStaffExtension(FrappeTestCase):
	def make_extension(self, **values):
		return frappe.get_doc({"doctype": "Project Staff Extension", **values})

	def test_bad_date_year_is_rejected_on_save(self):
		doc = self.make_extension(ex_final_new_joining_date="0216-10-17")
		with self.assertRaisesRegex(
			ValidationError,
			r"Final New Term Start Date: year must be between 2000 and 2100 \(got 0216\)",
		):
			doc.insert(ignore_permissions=True, ignore_mandatory=True)

	def test_valid_and_empty_dates_save(self):
		for values in (
			{"ex_final_new_joining_date": "2026-10-17"},
			{"ex_final_new_joining_date": ""},
		):
			self.make_extension(**values).insert(ignore_permissions=True, ignore_mandatory=True)

	def test_bad_final_date_after_submit_is_rejected(self):
		doc = self.make_extension(ex_final_new_joining_date="2026-10-17")
		doc.insert(ignore_permissions=True, ignore_mandatory=True)
		# Set up a submitted record without invoking workflow-specific
		# before_submit eligibility checks; this test targets Frappe's
		# update-after-submit lifecycle hook.
		frappe.db.set_value(doc.doctype, doc.name, "docstatus", 1)
		doc = frappe.get_doc(doc.doctype, doc.name)
		doc.ex_final_new_joining_date = "0216-10-17"
		with self.assertRaises(ValidationError):
			doc.save(ignore_permissions=True)
