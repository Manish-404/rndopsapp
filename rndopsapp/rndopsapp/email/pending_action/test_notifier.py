"""
Pending Action Email — notifier tests.

Nothing here ever sends, or even attempts to send, a real email:
rndopsapp.rndopsapp.email.rabbitmq_client.publish_task is patched out in
every test that reaches that far, and the default settings (enabled=0,
dry_run=1) already stop the pipeline before it would be called at all --
several tests below exist specifically to prove that default holds.
frappe.enqueue is patched in the hook-level tests so they run without Redis
or an RQ worker; the queued job (dispatch_pending_action_email) is then
called directly with whatever frappe.enqueue was handed, simulating the
background worker synchronously.

Run on a development site only (creates and deletes temporary users/records,
and briefly flips the real Pending Action Email Settings singleton -- always
restored to enabled=0/dry_run=1 in tearDown).
"""

from unittest.mock import patch

import frappe
from frappe.tests.utils import FrappeTestCase

from rndopsapp.rndopsapp.email.workflow_monitor import _already_notified
from rndopsapp.rndopsapp.email.pending_action.notifier import (
	_render,
	SETTINGS_DOCTYPE,
	_make_event_key,
	_notify_pending_action_doctypes,
	_pipeline_enabled,
	clear_pending_action_doctypes_cache,
	dispatch_pending_action_email,
	notify_put_back,
	notify_state_write,
	on_workflow_state_change,
)

TEST_PREFIX = "rd_test_pae_notif_"
HEAD = f"{TEST_PREFIX}head@example.com"
OTHER_HEAD = f"{TEST_PREFIX}other_head@example.com"
PI = f"{TEST_PREFIX}pi@example.com"
DISABLED_USER = f"{TEST_PREFIX}disabled@example.com"

USERS = {
	HEAD: {},
	OTHER_HEAD: {},
	PI: {},
	DISABLED_USER: {"enabled": 0},
}

# dispatch_pending_action_email reloads "the document" by (doctype, docname)
# to check it hasn't moved on. Using the real Pending Action Email Settings
# singleton for that role costs nothing to set up (it already exists, no
# fixture needed) and genuinely has no "workflow_state" field, so
# getattr(..., "workflow_state", None) is None exactly like a freshly
# constructed frappe._dict would be -- state=None is passed in these tests
# for "the document's current state matches", any other string for
# "it has moved on since".
STAND_IN_DOCTYPE = SETTINGS_DOCTYPE
STAND_IN_NAME = SETTINGS_DOCTYPE


def _stub_get_doc(target_doctype, target_name, fake_doc):
	"""patch("frappe.get_doc", side_effect=...) that returns `fake_doc` only
	for the exact (target_doctype, target_name) pair, and the REAL
	frappe.get_doc for anything else -- notably, _get_settings()'s own
	frappe.get_single("Pending Action Email Settings") call, which is
	ALSO implemented via frappe.get_doc. A blanket mock here would silently
	hand that call the fake business document instead, making every
	settings.enabled check short-circuit to falsy regardless of what the
	test set it to (seen as "enqueue not called" failures before this
	helper existed)."""
	real_get_doc = frappe.get_doc

	def side_effect(*args, **kwargs):
		if args[:2] == (target_doctype, target_name):
			return fake_doc
		return real_get_doc(*args, **kwargs)

	return patch("frappe.get_doc", side_effect=side_effect)


def _fake(doctype, **fields):
	d = frappe._dict(fields)
	d["doctype"] = doctype
	d.setdefault("name", f"{TEST_PREFIX}DOC-1")
	d.setdefault("modified", "2026-01-01 00:00:00.000000")
	return d


class TestPendingActionNotifier(FrappeTestCase):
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
				}
			)
			user.flags.no_welcome_mail = True
			user.insert(ignore_permissions=True)
		frappe.db.commit()

	@classmethod
	def tearDownClass(cls):
		frappe.set_user("Administrator")
		cls._cleanup()
		super().tearDownClass()

	@classmethod
	def _cleanup(cls):
		frappe.db.rollback()
		for email in USERS:
			frappe.db.delete("Sessions", {"user": email})
			if frappe.db.exists("User", email):
				frappe.delete_doc("User", email, force=True, ignore_permissions=True)
		frappe.db.delete("Email Send Logs", {"reference_name": ("like", f"{TEST_PREFIX}%")})
		frappe.db.delete("Email Send Logs", {"reference_doctype": STAND_IN_DOCTYPE})
		frappe.db.commit()

	def setUp(self):
		self._cleanup_logs()
		self._set_settings(enabled=0, dry_run=1, disabled_doctypes="", rate_limit_count=500, rate_limit_window_minutes=10)

	def tearDown(self):
		self._cleanup_logs()
		# Always leave the real singleton back in its safe default state --
		# this is a shared site-wide record, not a per-test fixture.
		self._set_settings(enabled=0, dry_run=1, disabled_doctypes="", rate_limit_count=500, rate_limit_window_minutes=10)

	def _cleanup_logs(self):
		frappe.db.delete("Email Send Logs", {"reference_name": ("like", f"{TEST_PREFIX}%")})
		frappe.db.delete("Email Send Logs", {"reference_doctype": STAND_IN_DOCTYPE})
		frappe.db.commit()

	def _set_settings(self, **values):
		doc = frappe.get_single(SETTINGS_DOCTYPE)
		doc.update(values)
		doc.save(ignore_permissions=True)
		frappe.db.commit()

	def _opt_in_doctype(self, doctype):
		"""Flip Email Manager.notify_pending_action on for `doctype` -- the
		third gate _pipeline_enabled now checks alongside the Settings
		singleton -- and restore whatever was there before via addCleanup.
		Uses frappe.db.set_value (bypasses Email Manager's own on_update hook)
		so the cache is cleared explicitly here instead, exactly as an admin
		UI save would trigger it."""
		if frappe.db.exists("Email Manager", doctype):
			previous = frappe.db.get_value("Email Manager", doctype, "notify_pending_action")
			frappe.db.set_value("Email Manager", doctype, "notify_pending_action", 1)

			def _restore():
				frappe.db.set_value("Email Manager", doctype, "notify_pending_action", previous)
				frappe.db.commit()
				clear_pending_action_doctypes_cache()
		else:
			frappe.get_doc(
				{"doctype": "Email Manager", "module": doctype, "enabled": 0, "notify_pending_action": 1}
			).insert(ignore_permissions=True)

			def _restore():
				frappe.delete_doc("Email Manager", doctype, force=True, ignore_permissions=True)
				frappe.db.commit()
				clear_pending_action_doctypes_cache()

		frappe.db.commit()
		clear_pending_action_doctypes_cache()
		self.addCleanup(_restore)

	# ------------------------------------------------------------------
	# _pipeline_enabled
	# ------------------------------------------------------------------

	def test_pipeline_disabled_by_default(self):
		settings = frappe.get_single(SETTINGS_DOCTYPE)
		self.assertFalse(_pipeline_enabled(settings, "Project Registration"))

	def test_pipeline_enabled_respects_disabled_doctypes_list(self):
		self._opt_in_doctype("Project Registration")
		self._opt_in_doctype("Reimbursement")
		self._set_settings(enabled=1, disabled_doctypes="Project Registration\nTravel")
		settings = frappe.get_single(SETTINGS_DOCTYPE)
		# Settings.disabled_doctypes is an emergency opt-OUT: it wins even
		# though Project Registration is also opted in via Email Manager.
		self.assertFalse(_pipeline_enabled(settings, "Project Registration"))
		self.assertTrue(_pipeline_enabled(settings, "Reimbursement"))

	def test_pipeline_enabled_requires_email_manager_opt_in(self):
		"""The third gate: enabled=1 and not on the disabled list is NOT
		enough on its own -- Email Manager.notify_pending_action must also be
		explicitly ticked for that doctype, default state is opted OUT."""
		self._set_settings(enabled=1)
		settings = frappe.get_single(SETTINGS_DOCTYPE)
		self.assertFalse(_pipeline_enabled(settings, "Reimbursement"))
		self.assertNotIn("Reimbursement", _notify_pending_action_doctypes())

		self._opt_in_doctype("Reimbursement")
		settings = frappe.get_single(SETTINGS_DOCTYPE)
		self.assertTrue(_pipeline_enabled(settings, "Reimbursement"))

	# ------------------------------------------------------------------
	# _make_event_key
	# ------------------------------------------------------------------

	def test_event_key_deterministic_and_distinct(self):
		k1 = _make_event_key("Project Registration", "PR-1", "Pending Head Approval", HEAD, "2026-01-01")
		k2 = _make_event_key("Project Registration", "PR-1", "Pending Head Approval", HEAD, "2026-01-01")
		k3 = _make_event_key("Project Registration", "PR-1", "Pending Head Approval", HEAD, "2026-01-02")
		self.assertEqual(k1, k2)
		self.assertNotEqual(k1, k3)

	# ------------------------------------------------------------------
	# dispatch_pending_action_email -- the actual background job, called
	# directly here to simulate it without Redis/an RQ worker.
	# ------------------------------------------------------------------

	def _dispatch(self, **overrides):
		kwargs = dict(
			doctype_name=STAND_IN_DOCTYPE,
			docname=STAND_IN_NAME,
			state=None,  # matches the stand-in doc's real (nonexistent) workflow_state
			recipient=HEAD,
			trigger_source="Workflow",
			notification_type="Pending Action",
			event_key=f"{TEST_PREFIX}evt-{frappe.generate_hash(length=8)}",
			old_state="Pending Staff Approval",
			remarks=None,
		)
		kwargs.update(overrides)
		return dispatch_pending_action_email(**kwargs)

	def test_dispatch_default_settings_never_calls_publish_task(self):
		"""The whole point of 'simulate, don't send real email': with the
		pipeline's shipped defaults (enabled=0, dry_run=1), publish_task is
		never reached, and the log row says so."""
		with patch("rndopsapp.rndopsapp.email.rabbitmq_client.publish_task") as mock_publish:
			result = self._dispatch()
		mock_publish.assert_not_called()
		self.assertEqual(result["status"], "skipped")
		log = frappe.get_doc("Email Send Logs", result["log_name"])
		self.assertEqual(log.status, "Skipped")
		self.assertEqual(log.recipient_user, HEAD)
		self.assertEqual(log.notification_type, "Pending Action")

	def test_dispatch_is_idempotent_on_event_key(self):
		event_key = f"{TEST_PREFIX}evt-dup"
		with patch("rndopsapp.rndopsapp.email.rabbitmq_client.publish_task"):
			first = self._dispatch(event_key=event_key)
			second = self._dispatch(event_key=event_key)
		self.assertEqual(first["status"], "skipped")
		self.assertEqual(second["status"], "duplicate")
		count = frappe.db.count("Email Send Logs", {"event_key": event_key})
		self.assertEqual(count, 1)

	def test_dispatch_marks_superseded_when_state_moved_on(self):
		with patch("rndopsapp.rndopsapp.email.rabbitmq_client.publish_task") as mock_publish:
			result = self._dispatch(state="Pending Head Approval")  # stand-in's real state is None
		mock_publish.assert_not_called()
		log = frappe.get_doc("Email Send Logs", result["log_name"])
		self.assertEqual(log.status, "Superseded")

	def test_dispatch_skips_disabled_recipient(self):
		self._set_settings(enabled=1, dry_run=0)
		with patch("rndopsapp.rndopsapp.email.rabbitmq_client.publish_task") as mock_publish:
			result = self._dispatch(recipient=DISABLED_USER)
		mock_publish.assert_not_called()
		log = frappe.get_doc("Email Send Logs", result["log_name"])
		self.assertEqual(log.status, "Skipped")

	def test_dispatch_queues_exactly_one_recipient_when_enabled(self):
		"""enabled + not dry_run reaches publish_task -- still fully
		simulated: publish_task itself is mocked, so no RabbitMQ/Celery/SMTP
		is ever touched."""
		self._set_settings(enabled=1, dry_run=0)
		with patch(
			"rndopsapp.rndopsapp.email.rabbitmq_client.publish_task", return_value="fake-task-id"
		) as mock_publish:
			result = self._dispatch()
		mock_publish.assert_called_once()
		_, call_kwargs = mock_publish.call_args
		self.assertEqual(call_kwargs["to_addresses"], [HEAD])  # never more than one
		self.assertEqual(result["status"], "queued")
		log = frappe.get_doc("Email Send Logs", result["log_name"])
		self.assertEqual(log.status, "Pending")
		self.assertEqual(log.task_id, "fake-task-id")

	def test_dispatch_rate_limit_blocks_publish(self):
		self._set_settings(enabled=1, dry_run=0, rate_limit_count=1, rate_limit_window_minutes=10)
		with patch(
			"rndopsapp.rndopsapp.email.rabbitmq_client.publish_task", return_value="fake-task-id"
		) as mock_publish:
			first = self._dispatch(event_key=f"{TEST_PREFIX}evt-rl-1")
			second = self._dispatch(event_key=f"{TEST_PREFIX}evt-rl-2")
		self.assertEqual(first["status"], "queued")
		self.assertEqual(second["status"], "skipped")
		mock_publish.assert_called_once()
		log2 = frappe.get_doc("Email Send Logs", second["log_name"])
		self.assertIn("rate limit", (log2.final_result or "").lower())

	# ------------------------------------------------------------------
	# T1 -- on_workflow_state_change hook, via a faked doc/doc_before (no
	# real business document needed: _handle_transition only reads fields
	# off whatever it's handed).
	# ------------------------------------------------------------------

	def _enqueue_calls(self, doc, doc_before):
		doc.get_doc_before_save = lambda: doc_before
		self._opt_in_doctype(doc.doctype)
		with patch("frappe.enqueue") as mock_enqueue:
			self._set_settings(enabled=1)
			on_workflow_state_change(doc)
		return mock_enqueue.call_args_list

	def test_hook_notifies_on_new_pending_state(self):
		doc_before = _fake("Project Registration", workflow_state="Pending Staff Approval", head_approver=None)
		doc = _fake("Project Registration", workflow_state="Pending Head Approval", head_approver=HEAD)
		calls = self._enqueue_calls(doc, doc_before)
		self.assertEqual(len(calls), 1)
		self.assertEqual(calls[0].kwargs["recipient"], HEAD)
		self.assertEqual(calls[0].kwargs["notification_type"], "Pending Action")

	def test_hook_is_a_noop_for_role_wide_state(self):
		doc_before = _fake("Project Registration", workflow_state="Draft", head_approver=None)
		doc = _fake("Project Registration", workflow_state="Pending Staff Approval", head_approver=None)
		calls = self._enqueue_calls(doc, doc_before)
		self.assertEqual(calls, [])

	def test_hook_notifies_new_person_on_reassignment_same_state(self):
		doc_before = _fake("Project Registration", workflow_state="Pending Head Approval", head_approver=HEAD)
		doc = _fake("Project Registration", workflow_state="Pending Head Approval", head_approver=OTHER_HEAD)
		calls = self._enqueue_calls(doc, doc_before)
		self.assertEqual(len(calls), 1)
		self.assertEqual(calls[0].kwargs["recipient"], OTHER_HEAD)

	def test_hook_is_a_noop_when_same_state_same_recipient(self):
		doc_before = _fake("Project Registration", workflow_state="Pending Head Approval", head_approver=HEAD)
		doc = _fake("Project Registration", workflow_state="Pending Head Approval", head_approver=HEAD)
		calls = self._enqueue_calls(doc, doc_before)
		self.assertEqual(calls, [])

	def test_hook_produces_same_event_key_for_submit_double_fire(self):
		"""doc.save() during submit runs on_update then on_submit -- both see
		the same `doc` (same .modified), so both calls must key identically,
		letting dispatch's own idempotency check collapse them to one email."""
		doc_before = _fake("Project Registration", workflow_state="Pending Staff Approval", head_approver=None)
		doc = _fake("Project Registration", workflow_state="Pending Head Approval", head_approver=HEAD)
		calls_1 = self._enqueue_calls(doc, doc_before)
		calls_2 = self._enqueue_calls(doc, doc_before)
		self.assertEqual(calls_1[0].kwargs["event_key"], calls_2[0].kwargs["event_key"])

	def test_hook_disabled_pipeline_is_a_noop(self):
		self._set_settings(enabled=0)
		doc_before = _fake("Project Registration", workflow_state="Pending Staff Approval", head_approver=None)
		doc = _fake("Project Registration", workflow_state="Pending Head Approval", head_approver=HEAD)
		doc.get_doc_before_save = lambda: doc_before
		with patch("frappe.enqueue") as mock_enqueue:
			on_workflow_state_change(doc)
		mock_enqueue.assert_not_called()

	# ------------------------------------------------------------------
	# T2 -- Put Back
	# ------------------------------------------------------------------

	def test_notify_put_back_to_draft_notifies_owner(self):
		self._opt_in_doctype("Travel")
		self._set_settings(enabled=1, dry_run=0)

		# Resolution phase: frappe.get_doc is stubbed (no real business
		# document needed -- same reasoning as the resolver tests) and
		# frappe.enqueue is captured instead of actually touching Redis/RQ.
		fake_travel = _fake("Travel", owner=PI, name=STAND_IN_NAME)
		with _stub_get_doc("Travel", STAND_IN_NAME, fake_travel), patch("frappe.enqueue") as mock_enqueue:
			notify_put_back(
				"Travel",
				STAND_IN_NAME,
				from_state="Pending Head Approval",
				to_state="Draft",
				put_back_by=HEAD,
				reason="missing documents",
				audit_ref=f"{TEST_PREFIX}putback-1",
			)
		mock_enqueue.assert_called_once()
		enqueue_kwargs = mock_enqueue.call_args.kwargs
		self.assertEqual(enqueue_kwargs["recipient"], PI)
		self.assertEqual(enqueue_kwargs["notification_type"], "Returned")

		# Dispatch phase: simulate the background worker by calling it
		# directly with what the (captured, never-sent) enqueue call was
		# handed. The method path argument frappe.enqueue would have used
		# isn't part of these kwargs, so call the function directly.
		with patch(
			"rndopsapp.rndopsapp.email.rabbitmq_client.publish_task", return_value="fake-task-id"
		) as mock_publish:
			result = dispatch_pending_action_email(
				doctype_name=STAND_IN_DOCTYPE,
				docname=STAND_IN_NAME,
				# Not enqueue_kwargs["state"] ("Draft"): the dispatch phase
				# swaps in the Settings singleton as a stand-in document (see
				# STAND_IN_DOCTYPE above), whose real workflow_state is None,
				# not "Draft" -- passing "Draft" here would trip the
				# Superseded check this test isn't exercising.
				state=None,
				old_state=enqueue_kwargs["old_state"],
				recipient=enqueue_kwargs["recipient"],
				trigger_source=enqueue_kwargs["trigger_source"],
				notification_type=enqueue_kwargs["notification_type"],
				event_key=enqueue_kwargs["event_key"],
				remarks=enqueue_kwargs["remarks"],
			)
		mock_publish.assert_called_once()
		self.assertEqual(result["status"], "queued")
		log = frappe.get_doc("Email Send Logs", result["log_name"])
		self.assertEqual(log.recipient_user, PI)
		self.assertEqual(log.notification_type, "Returned")
		self.assertIn("missing documents", log.remarks or "")

	# ------------------------------------------------------------------
	# T3/T4 -- notify_state_write (direct db.set_value writes)
	# ------------------------------------------------------------------

	def test_notify_state_write_resolves_and_enqueues(self):
		self._opt_in_doctype("Project Registration")
		self._set_settings(enabled=1)
		fake_pr = _fake("Project Registration", name="PR-TEST-1", head_approver=HEAD, modified="2026-01-01")
		with _stub_get_doc("Project Registration", "PR-TEST-1", fake_pr), patch("frappe.enqueue") as mock_enqueue:
			notify_state_write(
				"Project Registration",
				"PR-TEST-1",
				new_state="Pending Head Approval",
				trigger_source="Admin Override",
			)
		mock_enqueue.assert_called_once()
		self.assertEqual(mock_enqueue.call_args.kwargs["recipient"], HEAD)
		self.assertEqual(mock_enqueue.call_args.kwargs["trigger_source"], "Admin Override")

	def test_notify_state_write_role_wide_state_is_a_noop(self):
		# Opted in via Email Manager so this test exercises resolver.py's
		# role-wide-state None, not a short-circuit on the opt-in gate itself.
		self._opt_in_doctype("Direct Purchase")
		self._set_settings(enabled=1)
		fake_dp = _fake("Direct Purchase", name="DP-TEST-1", modified="2026-01-01")
		with _stub_get_doc("Direct Purchase", "DP-TEST-1", fake_dp), patch("frappe.enqueue") as mock_enqueue:
			notify_state_write(
				"Direct Purchase",
				"DP-TEST-1",
				new_state="Pending Staff Verification",
				trigger_source="Direct Purchase Action",
			)
		mock_enqueue.assert_not_called()

	# ------------------------------------------------------------------
	# Regressions
	# ------------------------------------------------------------------

	def test_render_escapes_user_typed_values(self):
		doc = frappe.get_single(SETTINGS_DOCTYPE)
		html = _render(doc, "Draft", None, '<a href="http://evil.example">click</a>', doc)
		self.assertNotIn('<a href="http://evil.example">', html)
		self.assertIn("&lt;a href=", html)

	def test_owner_dedupe_matches_rows_without_notification_type(self):
		name = STAND_IN_NAME
		log = frappe.get_doc(
			{
				"doctype": "Email Send Logs",
				"reference_doctype": STAND_IN_DOCTYPE,
				"reference_name": name,
				"new_status": "Approved",
				"recipients": "someone@example.com",
				"subject": "dedupe test",
				"status": "Success",
			}
		).insert(ignore_permissions=True)

		for value, expected in ((None, True), ("", True), ("Pending Action", False), ("Returned", False)):
			frappe.db.set_value("Email Send Logs", log.name, "notification_type", value)
			self.assertEqual(_already_notified(STAND_IN_DOCTYPE, name, "Approved"), expected, repr(value))

	def test_rate_limit_ignores_skipped_rows(self):
		self._set_settings(enabled=1, dry_run=0, rate_limit_count=1, rate_limit_window_minutes=10)
		with patch("rndopsapp.rndopsapp.email.rabbitmq_client.publish_task", return_value="t"):
			self.assertEqual(self._dispatch(event_key=f"{TEST_PREFIX}r1")["status"], "queued")
			self.assertEqual(self._dispatch(event_key=f"{TEST_PREFIX}r2")["status"], "skipped")
			frappe.db.set_value("Email Send Logs", {"event_key": f"{TEST_PREFIX}r1"}, "status", "Skipped")
			self.assertEqual(self._dispatch(event_key=f"{TEST_PREFIX}r3")["status"], "queued")
