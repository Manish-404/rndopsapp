# Copyright (c) 2026, rndops and Contributors
# See license.txt

import json
from unittest import mock

import frappe
from frappe.tests.utils import FrappeTestCase

from rndopsapp.rndopsapp.kafka.dlq_detail_api import get_dlq_message_details


class TestDlqDetailApi(FrappeTestCase):
	def setUp(self):
		frappe.set_user("Administrator")
		self.app_id = frappe.generate_hash(length=18)
		self.reference_name = "DLQ-DETAIL-TEST-" + frappe.generate_hash(length=8)
		self.payload = {
			"eventType": "ACCOUNT_HEAD_COMMIT",
			"data": {
				"frapAppId": self.app_id,
				"projectNumber": "PDF524",
				"commitAmount": -21879,
				"accountHeadId": 3,
			},
		}
		frappe.get_doc({
			"doctype": "Kafka Commit Staging",
			"reference_doctype": "Miscellaneous Commit",
			"reference_name": self.reference_name,
			"status": "FAILED",
			"error_message": "Rejected by downstream ledger consumer",
			"payload": json.dumps({
				"frap_app_id": self.app_id,
				"project_name": "PDF524",
				"commit_amount": -21879,
				"account_head_id": 3,
			}),
		}).insert(ignore_permissions=True)
		frappe.get_doc({
			"doctype": "Kafka Event DLQ Log",
			"source_topic": "account-head-commit-events-dlq",
			"event_type": "ACCOUNT_HEAD_COMMIT",
			"reference_doctype": "Miscellaneous Commit",
			"reference_name": self.reference_name,
			"project_number": "PDF524",
			"raw_payload": json.dumps(self.payload),
		}).insert(ignore_permissions=True)
		frappe.get_doc({
			"doctype": "Kafka Payment DLQ Log",
			"project_number": "PDF524",
			"account_head_id": 3,
			"error_type": "VALIDATION_ERROR",
			"error_message": "transactionCommitNumber is required",
			"reference_doctype": "AccountHeadPayment",
			"reference_name": "AHP-DLQ-TEST",
			"original_topic": "account-head-payment-events",
			"dlq_topic": "account-head-payment-events-dlq",
			"raw_payload": "{}",
		}).insert(ignore_permissions=True)
		frappe.get_doc({
			"doctype": "Kafka Publish Data Log",
			"project_number": "PDF524",
			"topic": "overhead-commit-events",
			"event_type": "ACCOUNT_HEAD_COMMIT",
			"status": "SUCCESS",
			"reference_name": self.reference_name,
			"partition": 1,
			"offset": "67",
			"payload": json.dumps({"frap_app_id": self.app_id, "commit_amount": -21879}),
		}).insert(ignore_permissions=True)
		self.error_log = frappe.get_doc({
			"doctype": "Error Log",
			"method": "Account Head Commit DLQ Consumer Error",
			"error": f"commitAmount must be greater than 0 for Frappe app {self.app_id}",
		}).insert(ignore_permissions=True)
		# Error Log writes are not rolled back by the Frappe test transaction.
		self.addCleanup(lambda: frappe.db.sql("delete from `tabError Log` where name = %s", self.error_log.name))

	def test_returns_staging_dlq_payload_and_matching_error_log(self):
		result = get_dlq_message_details(self.app_id)
		self.assertTrue(result["found"])
		self.assertEqual(len(result["staging"]), 1)
		self.assertEqual(result["staging"][0]["reference_name"], self.reference_name)
		self.assertEqual(len(result["dlq_messages"]), 1)
		self.assertEqual(json.loads(result["dlq_messages"][0]["raw_payload"]), self.payload)
		self.assertEqual(len(result["error_logs"]), 1)
		self.assertIn(self.app_id, result["error_logs"][0]["error"])
		journey = {step["step"]: step for step in result["journey"]}
		self.assertEqual(journey["published"]["message"], "overhead-commit-events · partition 1 · offset 67")
		self.assertTrue(journey["received_by_accounts"]["inferred"])
		self.assertEqual(journey["rejected_by_ledger"]["message"], "commitAmount must be greater than 0 for Frappe app " + self.app_id)
		self.assertEqual(result["payment_journey"][0]["message"], "transactionCommitNumber is required")

	def test_can_omit_raw_payload_and_requires_an_app_id(self):
		result = get_dlq_message_details(self.app_id, include_payload=0)
		self.assertIsNone(result["staging"][0]["payload"])
		self.assertIsNone(result["dlq_messages"][0]["raw_payload"])
		self.assertIsNone(result["error_logs"][0]["error"])
		with self.assertRaises(frappe.ValidationError):
			get_dlq_message_details("")

	def test_only_system_manager_can_read_dlq_details(self):
		with mock.patch.object(frappe, "get_roles", return_value=[]), mock.patch.object(
			frappe, "has_permission", return_value=False
		):
			with self.assertRaises(frappe.PermissionError):
				get_dlq_message_details(self.app_id)

	def test_source_document_read_permission_allows_frontend_user(self):
		with mock.patch.object(frappe, "get_roles", return_value=[]), mock.patch.object(
			frappe, "has_permission", return_value=True
		):
			result = get_dlq_message_details(self.app_id)
		self.assertTrue(result["found"])
