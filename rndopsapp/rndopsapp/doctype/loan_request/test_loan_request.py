# Copyright (c) 2026, rndops and Contributors
# See license.txt

from unittest.mock import patch

import frappe
from frappe.tests.utils import FrappeTestCase

from rndopsapp import static_config
from rndopsapp.rndopsapp import put_back_action
from rndopsapp.rndopsapp.doctype.loan_request import loan_applicant as la
from rndopsapp.rndopsapp.doctype.loan_request import loan_request as lr
from rndopsapp.rndopsapp.kafka.producer.loan_request.mapper import LoanRequestMapper

PI = "loan-pi@example.com"
COPI = "loan-copi@example.com"
OTHER = "loan-other@example.com"
STAFF = "loan-staff@example.com"
PROJECT = "TEST-LOAN-PROJECT"
IDF = "IDF (Institute Development Fund)"
PDF = "PDF (Professional Development Fund)"


class TestLoanRequest(FrappeTestCase):
	def setUp(self):
		rollback = frappe.db.rollback
		self.addCleanup(rollback)
		self.addCleanup(frappe.set_user, "Administrator")
		for target in (
			patch.object(frappe.db, "commit"),
			# The handlers roll back on error, which would drop the fixtures.
			patch.object(frappe.db, "rollback"),
			patch.object(la, "pdf_balance", return_value=50000.0),
			patch.object(static_config, "COPI_PDF_LOAN_ENABLED", True),
		):
			target.start()
			self.addCleanup(target.stop)

		frappe.set_user("Administrator")
		for email, employee_id, roles in (
			(PI, "9001", ["Permanent Employee", "All_ProRnd_User"]),
			(COPI, "9002", ["Permanent Employee", "All_ProRnd_User"]),
			(OTHER, "9003", ["Permanent Employee", "All_ProRnd_User"]),
			(STAFF, "9004", ["staff, RnD", "All_ProRnd_User"]),
		):
			user = frappe.get_doc({"doctype": "User", "email": email, "first_name": email.split("@")[0]})
			user.update({"name": email, "full_name": email.split("@")[0], "enabled": 1, "employee_id": employee_id})
			user.db_insert()
			for role in roles:
				frappe.get_doc({
					"doctype": "Has Role", "role": role,
					"parent": email, "parenttype": "User", "parentfield": "roles",
				}).db_insert()

		project = frappe.new_doc("Project Registration")
		project.update({
			"name": PROJECT, "project_no": "NO-LOAN-1", "project_title": "Loan test",
			"workflow_state": "Approved", "owner": PI, "pi_webmail": PI,
		})
		project.db_insert()
		frappe.get_doc({
			"doctype": "Project Co-Investigator", "copi_email": COPI,
			"parent": PROJECT, "parenttype": "Project Registration", "parentfield": "co_investigator_table",
		}).db_insert()

		self.head = frappe.get_all("Budget Head", pluck="name", limit=1)[0]

	def save(self, user, loan_type=IDF, amount=1000, **extra):
		frappe.set_user(user)
		return lr.save_loan_request({
			"project_name": PROJECT, "project_number": "NO-LOAN-1", "applicant_webmail": user,
			"loan_account_type": loan_type, "agreement_no_1": 1, "agreement_no_2": 1,
			"account_head_fund_breakup": [{"budget_head": self.head, "account_head_amount": amount}],
			**extra,
		})

	def submitted(self, user, **kwargs):
		saved = self.save(user, **kwargs)
		self.assertEqual(saved["status"], "success", saved)
		result = lr.submit_loan_request(saved["docname"])
		self.assertEqual(result["status"], "success", result)
		return saved["docname"]

	def act(self, user, name, action):
		frappe.set_user(user)
		return lr.perform_loan_request_action(name, action)

	def state(self, name):
		return frappe.db.get_value("Loan Request", name, "workflow_state")

	# ── who can apply ────────────────────────────────────────────────────────

	def test_pi_loan_goes_straight_to_staff(self):
		name = self.submitted(PI)
		self.assertEqual(self.state(name), "Pending Staff Approval")
		doc = frappe.get_doc("Loan Request", name)
		self.assertEqual((doc.applied_as, doc.lender_employee_id), ("PI", None))

	def test_copi_loan_goes_to_the_pi(self):
		name = self.submitted(COPI)
		self.assertEqual(self.state(name), "Pending PI Approval")
		doc = frappe.get_doc("Loan Request", name)
		self.assertEqual((doc.applied_as, doc.project_pi), ("Co-PI", PI))

	def test_outsider_is_refused(self):
		self.assertEqual(self.save(OTHER)["status"], "error")
		self.assertFalse(la.get_applicant_context("NO-LOAN-1")["allowed"])

	def test_copi_cannot_pose_as_the_pi(self):
		saved = self.save(COPI, applicant_webmail=PI, applied_as="PI", project_pi=COPI)
		doc = frappe.get_doc("Loan Request", saved["docname"])
		self.assertEqual((doc.applied_as, doc.project_pi, doc.applicant_webmail), ("Co-PI", PI, COPI))

	def test_outsider_cannot_edit_or_submit_a_draft(self):
		name = self.save(COPI)["docname"]
		self.assertEqual(self.save(OTHER, name=name)["status"], "error")
		self.assertEqual(lr.submit_loan_request(name)["status"], "error")
		self.assertEqual(self.state(name) or "Draft", "Draft")

	# ── PI stage ─────────────────────────────────────────────────────────────

	def test_only_the_project_pi_can_act(self):
		name = self.submitted(COPI)
		for user in (COPI, OTHER, STAFF):
			self.assertEqual(self.act(user, name, "Forward")["status"], "error", user)
			self.assertEqual(lr.get_loan_request_workflow_actions(name), [], user)
		self.assertEqual(self.state(name), "Pending PI Approval")

		frappe.set_user(PI)
		self.assertEqual(set(lr.get_loan_request_workflow_actions(name)), {"Forward", "Put Back", "Reject"})
		self.assertEqual(self.act(PI, name, "Forward")["status"], "success")
		self.assertEqual(self.state(name), "Pending Staff Approval")

	def test_pi_can_reject_or_put_back(self):
		name = self.submitted(COPI)
		self.assertEqual(self.act(PI, name, "Reject")["status"], "success")
		self.assertEqual(self.state(name), "Rejected")

		name = self.submitted(COPI)
		self.assertEqual(self.act(PI, name, "Put Back")["status"], "success")
		self.assertEqual(self.state(name), "Draft")
		self.assertEqual(self.save(COPI, name=name, amount=500)["status"], "success")

	def test_loan_is_in_the_pis_inbox_only(self):
		from rndopsapp.rndopsapp.doctype.module_registry.module_registry import get_pending_application
		from rndopsapp.rndopsapp.email.pending_action.resolver import resolve_pending_assignee

		name = self.submitted(COPI)
		for user, listed in ((PI, True), (OTHER, False), (COPI, False)):
			frappe.set_user(user)
			names = [r["name"] for r in get_pending_application()["results"]]
			self.assertEqual(name in names, listed, user)
		doc = frappe.get_doc("Loan Request", name)
		self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)

	# ── after submission ─────────────────────────────────────────────────────

	def test_amount_is_locked_after_submission(self):
		name = self.submitted(COPI)
		self.assertEqual(self.save(COPI, name=name, amount=99999)["status"], "info")
		# The same edit through Frappe's own document endpoint.
		doc = frappe.get_doc("Loan Request", name)
		doc.account_head_fund_breakup[0].account_head_amount = 99999
		self.assertRaises(frappe.ValidationError, doc.save)

	def test_put_back_follows_the_route_taken(self):
		copi_loan, pi_loan = self.submitted(COPI), self.submitted(PI)
		self.act(PI, copi_loan, "Forward")
		get = put_back_action.get_put_back_document_states
		self.assertEqual(get("Loan Request", copi_loan)["states"], ["Pending PI Approval", "Draft"])
		self.assertEqual(get("Loan Request", pi_loan)["states"], ["Draft"])
		frappe.set_user(STAFF)
		result = put_back_action.set_put_back_workflow_state("Loan Request", pi_loan, "Approved", STAFF)
		self.assertEqual(result["status"], "error")

	# ── whose PDF ────────────────────────────────────────────────────────────

	def payload(self, name):
		return LoanRequestMapper.map_to_event(frappe.get_doc("Loan Request", name)).to_kafka_payload()["data"]

	def test_message_names_the_lender_for_a_copi_pdf_loan_only(self):
		data = self.payload(self.submitted(COPI, loan_type=PDF))
		self.assertEqual((data["lenderEmployeeId"], data["projectNumber"]), ("9002", "NO-LOAN-1"))
		self.assertNotIn("lenderEmployeeId", self.payload(self.submitted(PI, loan_type=PDF)))
		self.assertNotIn("lenderEmployeeId", self.payload(self.submitted(COPI, loan_type=IDF)))

	def test_lender_must_have_the_balance_at_every_step(self):
		saved = self.save(COPI, loan_type=PDF, amount=50001)
		self.assertEqual(lr.submit_loan_request(saved["docname"])["status"], "error")

		name = self.submitted(COPI, loan_type=PDF, amount=50000)
		with patch.object(la, "pdf_balance", return_value=10.0):
			self.assertEqual(self.act(PI, name, "Forward")["status"], "error")
		with patch.object(la, "pdf_balance", side_effect=ConnectionError):
			self.assertEqual(self.act(PI, name, "Forward")["status"], "error")
			self.assertEqual(self.state(name), "Pending PI Approval")
			# A loan can always be turned down, even with Accounts unreachable.
			self.assertEqual(self.act(PI, name, "Reject")["status"], "success")

	def test_copi_pdf_loan_is_refused_until_switched_on(self):
		with patch.object(static_config, "COPI_PDF_LOAN_ENABLED", False):
			self.assertEqual(self.save(COPI, loan_type=PDF)["status"], "error")
			self.assertEqual(self.save(COPI, loan_type=IDF)["status"], "success")
			self.assertEqual(self.save(PI, loan_type=PDF)["status"], "success")

	# ── full route ───────────────────────────────────────────────────────────

	def test_copi_pdf_loan_to_approval(self):
		name = self.submitted(COPI, loan_type=PDF)
		self.act(PI, name, "Forward")
		frappe.set_user("Administrator")
		published = "rndopsapp.rndopsapp.kafka.producer.loan_request.publish_loan_request"
		with patch(published, return_value=True) as publish:
			for action in ("Forward", "Forward", "Approve"):
				self.assertEqual(lr.perform_loan_request_action(name, action)["status"], "success", action)
			result = lr.perform_loan_request_action(name, "Deposit Loan", bmr="M1", bmr_date="2026-12-30")
		self.assertEqual(result["status"], "success", result)
		self.assertEqual(self.state(name), "Approved")
		self.assertEqual(publish.call_args.args[0].lender_employee_id, "9002")
