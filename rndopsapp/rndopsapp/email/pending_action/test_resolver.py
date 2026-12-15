"""
Pending Action Email — resolver tests.

No real email is ever sent or simulated-sent from these tests: resolver.py
only resolves an address, it never publishes anything. `doc` is faked with
frappe._dict wherever resolver.py only reads fields off it (every branch
except Cancellation Request, which also reads its *referenced* document
straight from the database) -- real fixtures are only created for the things
resolver.py actually queries: Users (enabled/disabled, piheadmentor_user_id,
roles) and one Department_prornd row.

Run on a development site only (creates and deletes temporary users/records).
"""

from unittest.mock import patch

import frappe
from frappe.tests.utils import FrappeTestCase

from rndopsapp.rndopsapp.email.pending_action.resolver import (
	OWNER_PUT_BACK_STATES,
	resolve_pending_assignee,
	resolve_put_back_recipient,
)

TEST_PREFIX = "rd_test_pae_"
HEAD = f"{TEST_PREFIX}head@example.com"
PI = f"{TEST_PREFIX}pi@example.com"
DISABLED_PI = f"{TEST_PREFIX}disabled_pi@example.com"
STAFF_OWNER = f"{TEST_PREFIX}staff_owner@example.com"
PLAIN_OWNER = f"{TEST_PREFIX}plain_owner@example.com"
TEST_DEPT = "RD-TEST-PAE-DEPT"

USERS = {
	HEAD: {"roles": []},
	PI: {"roles": []},
	DISABLED_PI: {"roles": [], "enabled": 0},
	STAFF_OWNER: {"roles": ["project staff"], "piheadmentor_user_id": PI},
	PLAIN_OWNER: {"roles": [], "piheadmentor_user_id": PI},
}


def _fake(doctype, **fields):
	d = frappe._dict(fields)
	d["doctype"] = doctype
	d.setdefault("name", f"{TEST_PREFIX}DOC-1")
	return d


class TestPendingActionResolver(FrappeTestCase):
	@classmethod
	def setUpClass(cls):
		super().setUpClass()
		cls._cleanup()
		for email, cfg in USERS.items():
			user = frappe.get_doc(
				{
					"doctype": "User",
					"email": email,
					"first_name": email.split("@")[0],
					"send_welcome_email": 0,
					"user_type": "System User",
					"enabled": cfg.get("enabled", 1),
					"roles": [{"role": r} for r in cfg.get("roles", [])],
				}
			)
			user.flags.no_welcome_mail = True
			user.insert(ignore_permissions=True)
			if cfg.get("piheadmentor_user_id"):
				frappe.db.set_value("User", email, "piheadmentor_user_id", cfg["piheadmentor_user_id"])
		frappe.get_doc(
			{
				"doctype": "Department_prornd",
				"dept_id": TEST_DEPT,
				"dept_name": TEST_DEPT,
				"dept_initials": "PAE",
				"dept_head": HEAD,
			}
		).insert(ignore_permissions=True)
		frappe.db.commit()

	@classmethod
	def tearDownClass(cls):
		frappe.set_user("Administrator")
		cls._cleanup()
		super().tearDownClass()

	@classmethod
	def _cleanup(cls):
		frappe.db.rollback()
		frappe.db.delete("Department_prornd", {"dept_name": TEST_DEPT})
		for email in USERS:
			frappe.db.delete("Sessions", {"user": email})
			if frappe.db.exists("User", email):
				frappe.delete_doc("User", email, force=True, ignore_permissions=True)
		frappe.db.commit()

	# ------------------------------------------------------------------
	# Critical requirement: role-wide stages NEVER resolve to anyone,
	# regardless of what fields the document happens to carry.
	# ------------------------------------------------------------------

	def test_role_wide_states_never_resolve(self):
		role_wide_states = [
			"Pending Staff Approval",
			"Pending HoS Approval",
			"Pending Associate Dean",
			"Pending Associate Dean Approval",
			"Pending Dean Approval",
			"Pending Director Approval",
			"Pending Registrar Verification",
			"Pending Misc. Staff Approval",
			"PENDING_APPROVAL",
			"Pending PO Generation",
			"Pending @Academics",
			"Pending Staff Verification",
			"Draft",
		]
		doc = _fake(
			"Project Registration",
			head_approver=HEAD,
			mentor_user_id=PI,
			pi_webmail=PI,
			owner=PI,
		)
		for state in role_wide_states:
			self.assertIsNone(
				resolve_pending_assignee(doc, state),
				f"role-wide state '{state}' must never resolve to a single recipient",
			)

	def test_unknown_doctype_state_pair_resolves_to_none(self):
		doc = _fake("Some Unmapped Doctype", owner=PI)
		self.assertIsNone(resolve_pending_assignee(doc, "Pending Other PI"))

	# ------------------------------------------------------------------
	# Pending Head Approval
	# ------------------------------------------------------------------

	def test_head_approval_named_field(self):
		doc = _fake("Project Registration", head_approver=HEAD)
		self.assertEqual(resolve_pending_assignee(doc, "Pending Head Approval"), HEAD)

	def test_head_approval_blank_field(self):
		doc = _fake("Project Registration", head_approver="")
		self.assertIsNone(resolve_pending_assignee(doc, "Pending Head Approval"))

	def test_head_approval_disabled_user_not_resolved(self):
		doc = _fake("Project Registration", head_approver=DISABLED_PI)
        # disabled user must never be returned as a valid recipient
		self.assertIsNone(resolve_pending_assignee(doc, "Pending Head Approval"))

	def test_travel_head_approval_override(self):
		doc = _fake("Travel", travel_head_approver_id=HEAD, department_travel=None)
		self.assertEqual(resolve_pending_assignee(doc, "Pending Head Approval"), HEAD)

	def test_travel_head_approval_falls_back_to_dept_head(self):
		doc = _fake("Travel", travel_head_approver_id=None, department_travel=TEST_DEPT)
		self.assertEqual(resolve_pending_assignee(doc, "Pending Head Approval"), HEAD)

	def test_travel_head_approval_no_dept_match_resolves_none(self):
		doc = _fake("Travel", travel_head_approver_id=None, department_travel="Nonexistent Dept")
		self.assertIsNone(resolve_pending_assignee(doc, "Pending Head Approval"))

	def test_head_approval_gap_doctypes_resolve_none(self):
		# Direct Purchase / ICSS / Top Up Fellowship have no HEAD_FIELD_MAP entry
		# -- documented as an open gap (plan §3), never emailed as-is.
		for dt in ("Direct Purchase", "Indent Cum Sanction Sheet", "Top Up Fellowship"):
			doc = _fake(dt, head_approver=HEAD, department_travel=TEST_DEPT)
			self.assertIsNone(resolve_pending_assignee(doc, "Pending Head Approval"))

	# ------------------------------------------------------------------
	# Pending Other PI / Mentor / PI Verification -- generic SPECIFIC_APPROVER_MAP
	# ------------------------------------------------------------------

	def test_other_pi_named_field(self):
		cases = [
			("Travel", "travel_other_pi_id", "Pending Other PI"),
			("Indent General Form", "igf_other_pi_id", "Pending Other PI"),
			("Indent Cum Sanction Sheet", "icss_other_pi_id", "Pending Other PI"),
			("Rate Contract", "other_pi_email", "Pending Other PI"),
			("Direct Purchase", "dp_other_pi_id", "Pending Other PI"),
		]
		for dt, field, state in cases:
			doc = _fake(dt, **{field: PI})
			self.assertEqual(resolve_pending_assignee(doc, state), PI, f"{dt}.{field}")

	def test_other_pi_wrong_state_does_not_resolve(self):
		doc = _fake("Travel", travel_other_pi_id=PI)
		self.assertIsNone(resolve_pending_assignee(doc, "Pending Dean Approval"))

	def test_project_registration_mentor(self):
		doc = _fake("Project Registration", mentor_user_id=PI)
		self.assertEqual(resolve_pending_assignee(doc, "Pending Mentor Approval"), PI)

	def test_uc_request_pi_verification(self):
		doc = _fake("UC Request", pi_webmail=PI)
		self.assertEqual(resolve_pending_assignee(doc, "Pending PI Verification"), PI)

	def test_project_registration_needs_correction(self):
		doc = _fake("Project Registration", pi_webmail=PI)
		self.assertEqual(resolve_pending_assignee(doc, "Needs Correction (PE)"), PI)
		self.assertEqual(resolve_pending_assignee(doc, "Needs Correction (HOD)"), PI)

	# ------------------------------------------------------------------
	# Pending PI Approval -- the messiest one, several rules by doctype
	# ------------------------------------------------------------------

	def test_leave_module_pi_approval(self):
		doc = _fake("Leave Module", pi=PI)
		self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)

	def test_reimbursement_named_field_wins_over_fallback(self):
		doc = _fake("Reimbursement", reimbursement_for_id=PI, owner=STAFF_OWNER)
		self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)

	def test_reimbursement_project_staff_fallback(self):
		doc = _fake("Reimbursement", reimbursement_for_id=None, owner=STAFF_OWNER)
		self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)

	def test_reimbursement_non_staff_owner_no_field_resolves_none(self):
		doc = _fake("Reimbursement", reimbursement_for_id=None, owner=PLAIN_OWNER)
		self.assertIsNone(resolve_pending_assignee(doc, "Pending PI Approval"))

	def test_project_staff_extension_resignation_owner_pi(self):
		for dt in ("Project Staff Extension", "Project Staff Resignation"):
			doc = _fake(dt, owner=STAFF_OWNER)
			self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)

	def test_igf_icss_direct_purchase_project_staff_fallback_only(self):
		for dt in ("Indent General Form", "Indent Cum Sanction Sheet", "Direct Purchase"):
			doc = _fake(dt, owner=STAFF_OWNER)
			self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)
			doc2 = _fake(dt, owner=PLAIN_OWNER)
			self.assertIsNone(resolve_pending_assignee(doc2, "Pending PI Approval"))

	def test_travel_project_staff_no_project_pi_approval(self):
		doc = _fake("Travel", owner=STAFF_OWNER, travel_project_number=None)
		self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)

	def test_travel_with_project_number_does_not_use_staff_fallback(self):
		# _project_staff_pi only applies when there is NO project on the doc yet.
		doc = _fake("Travel", owner=STAFF_OWNER, travel_project_number="PROJ-1")
		self.assertIsNone(resolve_pending_assignee(doc, "Pending PI Approval"))

	def test_ta_da_settlement_pi_approval(self):
		doc = _fake("TA DA Settlement", webmail_id=STAFF_OWNER, owner=STAFF_OWNER, ta_da_travel_application=None)
		self.assertEqual(resolve_pending_assignee(doc, "Pending PI Approval"), PI)

	# ------------------------------------------------------------------
	# Cancellation Request -- reads the *referenced* document from the DB
	# ------------------------------------------------------------------

	def _patched_reference(self, ref_name, ref_fields):
		"""Context manager: frappe.db.exists/get_value report `ref_name` as a
		real "Travel" document carrying `ref_fields`, without creating one."""
		real_exists = frappe.db.exists
		real_get_value = frappe.db.get_value

		def fake_exists(dt, name=None, *a, **k):
			if dt == "Travel" and name == ref_name:
				return True
			return real_exists(dt, name, *a, **k)

		def fake_get_value(*args, **kwargs):
			if args[:3] == ("Travel", ref_name, "*"):
				return frappe._dict(ref_fields)
			return real_get_value(*args, **kwargs)

		return (
			patch.object(frappe.db, "exists", side_effect=fake_exists),
			patch.object(frappe.db, "get_value", side_effect=fake_get_value),
		)

	def test_cancellation_request_head_approval(self):
		p1, p2 = self._patched_reference(
			"RD-TEST-PAE-REF-1",
			{"department_travel": TEST_DEPT, "pi_webmail": None, "pi_id": None, "owner": PI},
		)
		with p1, p2:
			doc = _fake("Cancellation Request", reference_doctype="Travel", reference_name="RD-TEST-PAE-REF-1")
			self.assertEqual(resolve_pending_assignee(doc, "Pending Head Approval"), HEAD)

	def test_cancellation_request_other_pi_single_candidate(self):
		p1, p2 = self._patched_reference(
			"RD-TEST-PAE-REF-2", {"travel_other_pi_id": PI, "igf_other_pi_id": None}
		)
		with p1, p2:
			doc = _fake("Cancellation Request", reference_doctype="Travel", reference_name="RD-TEST-PAE-REF-2")
			self.assertEqual(resolve_pending_assignee(doc, "Pending Other PI"), PI)

	def test_cancellation_request_ambiguous_resolves_none(self):
		p1, p2 = self._patched_reference(
			"RD-TEST-PAE-REF-3", {"travel_other_pi_id": PI, "igf_other_pi_id": HEAD}
		)
		with p1, p2:
			doc = _fake("Cancellation Request", reference_doctype="Travel", reference_name="RD-TEST-PAE-REF-3")
			self.assertIsNone(resolve_pending_assignee(doc, "Pending Other PI"))

	def test_cancellation_request_missing_reference_resolves_none(self):
		doc = _fake("Cancellation Request", reference_doctype="Travel", reference_name="RD-TEST-PAE-MISSING")
		self.assertIsNone(resolve_pending_assignee(doc, "Pending Head Approval"))

	# ------------------------------------------------------------------
	# Put Back
	# ------------------------------------------------------------------

	def test_put_back_to_draft_notifies_owner(self):
		doc = _fake("Travel", owner=PI)
		self.assertIn("Draft", OWNER_PUT_BACK_STATES)
		self.assertEqual(resolve_put_back_recipient(doc, "Draft"), PI)

	def test_put_back_to_literal_put_back_state_notifies_owner(self):
		doc = _fake("Indent General Form", owner=PI)
		self.assertEqual(resolve_put_back_recipient(doc, "Put Back"), PI)

	def test_put_back_to_pending_stage_notifies_new_approver(self):
		doc = _fake("Project Registration", head_approver=HEAD, owner=PI)
		self.assertEqual(resolve_put_back_recipient(doc, "Pending Head Approval"), HEAD)

	def test_put_back_to_unresolvable_pending_stage_notifies_nobody(self):
		doc = _fake("Direct Purchase", owner=PI)
		self.assertIsNone(resolve_put_back_recipient(doc, "Pending Head Approval"))

	# ------------------------------------------------------------------
	# Recipient validity (Administrator / Guest / disabled)
	# ------------------------------------------------------------------

	def test_administrator_and_guest_never_resolved(self):
		for system_user in ("Administrator", "Guest"):
			doc = _fake("Project Registration", head_approver=system_user)
			self.assertIsNone(resolve_pending_assignee(doc, "Pending Head Approval"))
