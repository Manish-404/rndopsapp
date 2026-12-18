# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe import _
from rndopsapp.rndopsapp.date_validation import validate_date_year


class ProjectStaffTenureDetails(Document):
	def validate(self):
		validate_date_year(self.pstd_joining_date, _("Tenure Joining Date"))
		validate_date_year(self.pstd_term_completion_date, _("Tenure Term Completion Date"))
