# Copyright (c) 2026, rndops and Contributors
# See license.txt

from unittest.mock import patch

import frappe
from frappe.tests.utils import FrappeTestCase

from rndopsapp.rndopsapp.doctype.vendor_payment.vendor_payment import (
	delete_vendor_payment,
	get_my_vendor_payments,
	get_vendor_payment,
	get_vendor_payment_fields,
	get_vendor_payment_workflow_actions,
	perform_vendor_payment_action,
	save_vendor_payment_data,
	submit_vendor_payment,
)


def _payload(**overrides):
	data = {
		"webmail_id": "Administrator",
		"acc_holder_name": "Test Vendor",
		"bank_name": "State Bank of India",
		"bank_acc_number": "123456789012",
		"ifsc_code": "sbin0001234",
		"project_number": "TEST-PRJ-001",
		"project_name": "TEST-PRJ-001",
		"account_head": "Consumable",
		"date": "2026-11-16",
		"invoice_bill_no": "INV-001",
		"name_of_vendor": "Test Vendor",
		"upload_approval_for_the_procurement_upload_pdf": "/files/approval.pdf",
		"dec1": 1,
		"dec2": 1,
		"dec3": 1,
		"dec4": 1,
		"table_icoa": [
			{"date": "2026-11-16", "vendor_name": "Test Vendor", "particulars": "Reagents", "amount": "1,250.50"},
			{"date": "2026-11-16", "vendor_name": "Test Vendor", "particulars": "Glassware", "amount": "500"},
		],
		"committee_members": [
			{"webmail_id": "a@example.com", "name1": "A", "designation": "Professor"},
			{"webmail_id": "b@example.com", "name1": "B", "designation": "Professor"},
			{"webmail_id": "c@example.com", "name1": "C", "designation": "Professor"},
		],
	}
	data.update(overrides)
	return data


def _act(name, action):
	res = perform_vendor_payment_action(name, action)
	assert res["status"] == "success", res.get("message")
	return res


class TestVendorPayment(FrappeTestCase):
	def test_fields_include_child_tables(self):
		fields = {f["fieldname"]: f for f in get_vendor_payment_fields()["fields"]}
		self.assertIn("child_fields", fields["table_icoa"])
		self.assertIn("child_fields", fields["committee_members"])

	def test_save_and_edit_draft(self):
		res = save_vendor_payment_data(_payload())
		self.assertEqual(res["status"], "success", res.get("message"))
		name = res["docname"]

		doc = get_vendor_payment(name)
		self.assertEqual(doc["workflow_state"], "Draft")
		self.assertEqual(doc["ifsc_code"], "SBIN0001234")
		self.assertAlmostEqual(doc["total_amount"], 1750.5)
		self.assertEqual(doc["total_amt"], "1750.50")
		self.assertIn("Submit", doc["next_actions"])
		self.assertIn(name, [r.name for r in get_my_vendor_payments(workflow_state="Draft")])

		res = save_vendor_payment_data({"name": name, "invoice_bill_no": "INV-002"})
		self.assertEqual(res["status"], "success", res.get("message"))
		self.assertEqual(len(res["data"]["table_icoa"]), 2)  # tables untouched when omitted

		res = save_vendor_payment_data({"name": name, "total_amt": "1", "table_icoa": [{"particulars": "Reagents", "amount": "300"}]})
		self.assertEqual(res["data"]["total_amt"], "300.00")  # recomputed, client value ignored

	def test_full_approval_chain(self):
		name = save_vendor_payment_data(_payload())["docname"]

		res = submit_vendor_payment(name)
		self.assertEqual(res["status"], "success", res.get("message"))
		self.assertNotEqual(res["workflow_state"], "Draft")

		# Walk forward from whichever approval state the submitter's role routed to.
		while frappe.db.get_value("Vendor Payment", name, "workflow_state") != "Approved":
			actions = get_vendor_payment_workflow_actions(name)
			_act(name, "Approve" if "Approve" in actions else "Forward")

		self.assertEqual(frappe.db.get_value("Vendor Payment", name, "docstatus"), 1)
		self.assertEqual(save_vendor_payment_data({"name": name, "gst_no": ""})["status"], "error")
		self.assertEqual(delete_vendor_payment(name)["status"], "error")

	def test_dean_reject(self):
		name = save_vendor_payment_data(_payload())["docname"]
		_act(name, "Submit")
		frappe.db.set_value("Vendor Payment", name, "workflow_state", "Pending Dean Approval")
		res = _act(name, "Reject")
		self.assertEqual(res["workflow_state"], "Rejected")
		self.assertEqual(save_vendor_payment_data({"name": name, "gst_no": ""})["status"], "error")

	def test_invalid_ifsc_rejected(self):
		res = save_vendor_payment_data(_payload(ifsc_code="BAD"))
		self.assertEqual(res["status"], "error")

	@patch("rndopsapp.rndopsapp.doctype.vendor_payment.vendor_payment._permanent_employee_users", return_value=["a@example.com"])
	def test_submit_requires_three_committee_members(self, _users):
		res = save_vendor_payment_data(_payload(
			table_icoa=[{"date": "2026-11-16", "vendor_name": "Test Vendor", "particulars": "Equipment", "amount": "250000"}],
			committee_members=[{"webmail_id": "a@example.com"}],
		))
		self.assertEqual(res["status"], "success", res.get("message"))
		name = res["docname"]
		res = submit_vendor_payment(name)
		self.assertEqual(res["status"], "error")
		self.assertIn("committee", res["message"].lower())
		self.assertEqual(frappe.db.get_value("Vendor Payment", name, "workflow_state"), "Draft")

	@patch("rndopsapp.rndopsapp.doctype.vendor_payment.vendor_payment._permanent_employee_users", return_value=["a@example.com"])
	def test_committee_member_must_be_permanent_employee(self, _users):
		res = save_vendor_payment_data(_payload(
			table_icoa=[{"date": "2026-11-16", "vendor_name": "Test Vendor", "particulars": "Equipment", "amount": "250000"}],
			committee_members=[{"webmail_id": "a@example.com"}, {"webmail_id": "outsider@example.com"}],
		))
		self.assertEqual(res["status"], "error")
		self.assertIn("outsider@example.com", res["message"])

	def test_committee_not_needed_up_to_two_lakh(self):
		res = save_vendor_payment_data(_payload(committee_members=[{"webmail_id": "a@example.com"}]))
		self.assertEqual(res["status"], "success", res.get("message"))
		name = res["docname"]
		self.assertEqual(frappe.get_doc("Vendor Payment", name).committee_members, [])
		res = submit_vendor_payment(name)
		self.assertEqual(res["status"], "success", res.get("message"))

	def test_delete_draft(self):
		name = save_vendor_payment_data(_payload())["docname"]
		self.assertEqual(delete_vendor_payment(name)["status"], "success")
		self.assertFalse(frappe.db.exists("Vendor Payment", name))
