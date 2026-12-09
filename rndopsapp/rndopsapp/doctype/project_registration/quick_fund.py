# Copyright (c) 2026, rndops and contributors
"""
"Money already received" flow for Consultancy Category E / T projects.

When the PI ticks `money_recieved` on Project Registration, the Fund Sanction and
Fund Received forms are filled inside the registration's Budget Breakup tab:

1. Every registration save stores them as DRAFT Fund Sanction / Fund Received
   documents linked to the project (save_quick_fund_drafts).
2. Final submit refuses to go ahead unless both drafts are complete
   (validate_quick_fund_ready).
3. When the project reaches Approved and has been published to Kafka, the draft
   sanction is published and moved straight to 'Sanction Approved', then the draft
   Fund Received is published and moved straight to PENDING_APPROVAL — no separate
   R&D approval for either (process_quick_fund_on_approval).
"""

import json
import time

import frappe
from frappe import _
from frappe.utils import cint, flt, nowdate

QUICK_FUND_CATEGORIES = ("Category E", "Category T")
FR_WORKFLOW = "fund_received_with_kafka"
# State where a Fund Received is published to Accounts (normally reached by R&D's Forward).
FR_PUBLISHED_STATE = "PENDING_APPROVAL"
# Pause between publishing the sanction and the Fund Received (site_config: quick_fund_received_delay_seconds).
FR_PUBLISH_DELAY_SECONDS = 10
YEAR_KEYS = (
	"first_year_budget", "second_year_budget", "third_year_budget",
	"fourth_year_budget", "fifth_year_budget", "sixth_year_budget",
)


def is_quick_fund_eligible(doc):
	return doc.get("project_type") == "Consultancy" and (
		doc.get("consultancy_category") or ""
	).startswith(QUICK_FUND_CATEGORIES)


def is_quick_fund_enabled(doc):
	return bool(frappe.utils.cint(doc.get("money_recieved"))) and is_quick_fund_eligible(doc)


def _draft_sanction_name(project_name):
	return frappe.db.get_value(
		"Fund Sanction",
		{"project_proposal": project_name, "docstatus": 0},
		"name",
		order_by="creation desc",
	)


def _draft_fund_received_name(project_name):
	return frappe.db.get_value(
		"Fund Received",
		{
			"prjreg_title": project_name,
			"docstatus": 0,
			"workflow_state": ["in", ["Draft", "", None]],
		},
		"name",
		order_by="creation desc",
	)


def _parse(value):
	if isinstance(value, str):
		return frappe.parse_json(value) if value.strip() else {}
	return value or {}


def _sanction_rows(rows):
	out = []
	for row in rows or []:
		if row.get("is_total_row") or not (row.get("account_head") or "").strip():
			continue
		new_row = {"account_head": row.get("account_head").strip()}
		for key in YEAR_KEYS:
			new_row[key] = flt(row.get(key))
		new_row["total_proposal_of_heads"] = sum(new_row[key] for key in YEAR_KEYS)
		out.append(new_row)
	return out


def _save_sanction_draft(project, sanction):
	rows = _sanction_rows(sanction.get("sanctioned_budget_breakup"))
	letter_no = (sanction.get("sanctioned_letter_no") or "").strip()
	name = _draft_sanction_name(project.name)

	if letter_no:
		dup_filters = {"sanctioned_letter_no": letter_no}
		if name:
			dup_filters["name"] = ["!=", name]
		duplicate = frappe.db.get_value("Fund Sanction", dup_filters, "name")
		if duplicate:
			frappe.throw(
				_("Sanctioned Letter No '{0}' is already used in Fund Sanction {1}. It must be unique.").format(
					letter_no, duplicate
				),
				title=_("Duplicate Sanctioned Letter No"),
			)

	values = {
		"project_proposal": project.name,
		"refnum_prj_num": project.name,
		"project_type_linked": project.get("project_type"),
		"sanctioned_letter_no": letter_no,
		"sanctioned_letter_date": sanction.get("sanctioned_letter_date") or None,
		"total_sanctioned_amount": sum(r["total_proposal_of_heads"] for r in rows),
	}
	if name:
		fs = frappe.get_doc("Fund Sanction", name)
		fs.update(values)
		fs.set("sanctioned_budget_breakup", [])
	else:
		fs = frappe.get_doc({
			"doctype": "Fund Sanction",
			"workflow_state": "Draft",
			"sanction_workflow_status": "Draft",
			**values,
		})
	for row in rows:
		fs.append("sanctioned_budget_breakup", row)

	# Same relaxed save as save_fund_sanction_data: drafts may be incomplete.
	fs.flags.ignore_validate = True
	fs.flags.ignore_mandatory = True
	fs.flags.ignore_links = True
	fs.save(ignore_permissions=True)
	return fs.name


def _save_fund_received_draft(project, received, sanction_name):
	from rndopsapp.rndopsapp.doctype.fund_received.fund_received import (
		save_fund_received,
		update_fund_received,
	)

	# Fund Received has mandatory fields (amount, bank, and per-row number/date/amount);
	# a half-filled section is kept on the form until it can be saved.
	transactions = [
		t for t in (received.get("fund_transactions") or [])
		if (t.get("transaction_number") or "").strip() and t.get("transaction_date") and flt(t.get("amount")) > 0
	]
	breakup = [
		b for b in (received.get("received_amt_breakup") or [])
		if (b.get("account_head") or "").strip()
	]
	if flt(received.get("fund_received_amt")) <= 0 or not (received.get("bank_account") or "").strip():
		return _draft_fund_received_name(project.name)

	payload = {
		"prjreg_title": project.name,
		"sanction_ref_no": sanction_name,
		"fund_received_amt": flt(received.get("fund_received_amt")),
		"bank_account": received.get("bank_account").strip(),
		"gst_invoice_issued": received.get("gst_invoice_issued") or "",
		"invoice_no": received.get("invoice_no") or "",
		"fund_transactions": transactions,
		"received_amt_breakup": [
			{"account_head": b["account_head"].strip(), "amount_received": flt(b.get("amount_received"))}
			for b in breakup
		],
	}
	if received.get("document_upload_name") and received.get("document_upload_data"):
		payload["document_upload_name"] = received["document_upload_name"]
		payload["document_upload_data"] = received["document_upload_data"]

	# New attachments go to MinIO; without its site config the upload fails with an opaque TypeError.
	# Save the rest of the draft and leave the files out.
	has_new_files = payload.get("document_upload_data") or any(t.get("file_data") for t in transactions)
	if has_new_files and not (frappe.conf.get("minio_endpoint") and frappe.conf.get("minio_bucket")):
		payload.pop("document_upload_name", None)
		payload.pop("document_upload_data", None)
		payload["fund_transactions"] = [
			{k: v for k, v in t.items() if k not in ("file_data", "file_name")} for t in transactions
		]
		frappe.msgprint(
			_("File storage (MinIO) is not configured on this site, so the Fund Received attachments "
			  "were not uploaded. The rest of the draft was saved."),
			title=_("Attachments not saved"),
			indicator="orange",
		)

	name = _draft_fund_received_name(project.name)
	if not name:
		return save_fund_received(json.dumps(payload), prjreg_title=project.name, project_reg=project.name).get("docname")

	update_fund_received(name, json.dumps(payload), project_reg=project.name)
	# update_fund_received rebuilds the transaction rows and only keeps attachments
	# uploaded in this call; restore already-stored ones the form sent back by URL.
	kept = {
		(t.get("transaction_number") or "").strip(): t["attachment"]
		for t in transactions
		if t.get("attachment") and not t.get("file_data")
	}
	if kept:
		for row in frappe.get_all(
			"Project Fund Transaction",
			filters={"parent": name, "parenttype": "Fund Received"},
			fields=["name", "transaction_number", "attachment"],
		):
			url = kept.get((row.transaction_number or "").strip())
			if url and not row.attachment:
				frappe.db.set_value("Project Fund Transaction", row.name, "attachment", url, update_modified=False)
	return name


def _delete_quick_fund_drafts(project_name):
	fr = _draft_fund_received_name(project_name)
	if fr:
		frappe.delete_doc("Fund Received", fr, ignore_permissions=True, force=True)
	fs = _draft_sanction_name(project_name)
	if fs and frappe.db.get_value("Fund Sanction", fs, "workflow_state") in ("Draft", "", None):
		frappe.delete_doc("Fund Sanction", fs, ignore_permissions=True, force=True)


def save_quick_fund_drafts(project_name, quick_fund):
	"""Create / update / remove the draft Fund Sanction and Fund Received for a project."""
	quick_fund = _parse(quick_fund)
	project = frappe.get_doc("Project Registration", project_name)

	if not is_quick_fund_enabled(project):
		_delete_quick_fund_drafts(project.name)
		frappe.db.commit()
		return {}

	sanction_name = _save_sanction_draft(project, _parse(quick_fund.get("sanction")))
	received_name = _save_fund_received_draft(project, _parse(quick_fund.get("received")), sanction_name)
	frappe.db.commit()
	return {"sanction": sanction_name, "received": received_name}


@frappe.whitelist()
def get_quick_fund_drafts(docname):
	"""Draft Fund Sanction / Fund Received of a project, for the registration form."""
	if not docname or not frappe.db.exists("Project Registration", docname):
		return {}
	frappe.get_doc("Project Registration", docname).check_permission("read")

	result = {}
	fs = _draft_sanction_name(docname) or frappe.db.get_value(
		"Fund Sanction", {"project_proposal": docname, "docstatus": ["!=", 2]}, "name"
	)
	if fs:
		result["sanction"] = frappe.get_doc("Fund Sanction", fs).as_dict()
	fr = _draft_fund_received_name(docname) or frappe.db.get_value(
		"Fund Received", {"prjreg_title": docname, "docstatus": ["!=", 2]}, "name"
	)
	if fr:
		result["received"] = frappe.get_doc("Fund Received", fr).as_dict()
	return result


def validate_quick_fund_ready(project_name):
	"""Final submit gate: both drafts must exist and add up."""
	project = frappe.get_doc("Project Registration", project_name)
	if not is_quick_fund_enabled(project):
		return

	errors = []
	fs_name = _draft_sanction_name(project.name)
	fs = frappe.get_doc("Fund Sanction", fs_name) if fs_name else None
	if not fs:
		errors.append(_("Fund Sanction details are missing."))
	else:
		if not (fs.sanctioned_letter_no or "").strip():
			errors.append(_("Sanctioned Letter No is required."))
		if not fs.sanctioned_letter_date:
			errors.append(_("Sanctioned Letter Date is required."))
		if flt(fs.total_sanctioned_amount) <= 0:
			errors.append(_("Sanctioned budget breakup must total more than zero."))

	fr_name = _draft_fund_received_name(project.name)
	fr = frappe.get_doc("Fund Received", fr_name) if fr_name else None
	if not fr:
		errors.append(_("Fund Received details are missing (amount, bank account and transactions)."))
	else:
		received = flt(fr.fund_received_amt, 2)
		transactions = flt(sum(flt(t.amount) for t in fr.fund_transactions), 2)
		breakup = flt(sum(flt(b.amount_received) for b in fr.received_amt_breakup), 2)
		if not fr.fund_transactions:
			errors.append(_("Add at least one Fund Received transaction."))
		if abs(transactions - received) >= 0.01:
			errors.append(_("Transaction Details total {0}, but the Fund Received Amount is {1}.").format(transactions, received))
		if abs(breakup - received) >= 0.01:
			errors.append(_("Received Budget Breakup totals {0}, but the Fund Received Amount is {1}.").format(breakup, received))
		if fs and received - flt(fs.total_sanctioned_amount) > 0.01:
			errors.append(_("Fund Received Amount {0} is more than the sanctioned amount {1}.").format(received, flt(fs.total_sanctioned_amount)))

	if errors:
		frappe.throw("<br>".join(errors), title=_("Money Received details incomplete"))


def process_quick_fund_on_approval(doc):
	"""
	Runs after the project is approved, published and committed. Never raises: on any
	failure the drafts stay as they are and the PI continues through the normal pages.
	"""
	from rndopsapp.rndopsapp.kafka.config import TOPIC_FUND_RECEIVED
	from rndopsapp.rndopsapp.kafka.producer import publish_fund_received
	from rndopsapp.rndopsapp.doctype.fund_sanction.fund_sanction import (
		TOPIC_SANCTION,
		publish_sanction,
		record_publish_state,
	)
	from rndopsapp.rndopsapp.doctype.project_registration.project_registration import notify_mattermost

	if not is_quick_fund_enabled(doc):
		return

	def _fail(step, err):
		frappe.log_error(frappe.get_traceback(), f"Money Received flow failed ({step}): {doc.name}")
		notify_mattermost(
			f"⚠️ Money Received flow failed at '{step}' for {doc.name} ({type(err).__name__}: {err}). "
			"Project stays approved; drafts were left for the PI to complete manually.",
			urgent=True,
		)
		frappe.msgprint(
			_("Project approved, but the {0} could not be completed automatically. It has been left as a draft on the project.").format(step),
			indicator="orange",
		)

	# --- 1. Fund Sanction: publish, then Sanction Approved ---
	fs_name = _draft_sanction_name(doc.name)
	if not fs_name:
		_fail("Fund Sanction", Exception("No draft Fund Sanction found"))
		return
	try:
		fs = frappe.get_doc("Fund Sanction", fs_name)
		previous_state = fs.workflow_state or "Draft"
		record_publish_state("Fund Sanction", fs.name, TOPIC_SANCTION, previous_state, "Sanction Approved")
		if not publish_sanction(fs):
			raise Exception("Kafka publish returned False")

		# Same state/docstatus update perform_fund_sanction_action applies on approval
		update_fields = {
			"workflow_state": "Sanction Approved",
			"sanction_workflow_status": "Sanction Approved",
			"workflow_status": "Sanction Approved",
		}
		if frappe.db.exists("Workflow", "fund_sanction_workflow"):
			workflow = frappe.get_doc("Workflow", "fund_sanction_workflow")
			state_doc = next((s for s in workflow.states if s.state == "Sanction Approved"), None)
			if state_doc:
				update_fields["docstatus"] = int(state_doc.doc_status or 0)
		frappe.db.set_value("Fund Sanction", fs.name, update_fields, update_modified=True)
		fs.add_comment("Workflow", _("Sanction Approved (money already received at registration)"))
		frappe.db.commit()
	except Exception as e:
		frappe.db.rollback()
		_fail("Fund Sanction", e)
		return

	# --- 2. Fund Received: publish, then PENDING_APPROVAL (skips Submit + R&D Forward) ---
	# Accounts consumes each topic on its own and looks the sanction up by sanctionLetterNo, so a
	# Fund Received that lands right behind its sanction is rejected ("ProjectSanctionDetails not
	# found"). Accounts sends no sanction confirmation, so give its sanction consumer a head start.
	time.sleep(cint(frappe.conf.get("quick_fund_received_delay_seconds") or FR_PUBLISH_DELAY_SECONDS))
	fr_name = _draft_fund_received_name(doc.name)
	if not fr_name:
		_fail("Fund Received", Exception("No draft Fund Received found"))
		return
	try:
		frappe.db.set_value("Fund Received", fr_name, "sanction_ref_no", fs.name, update_modified=False)
		fr = frappe.get_doc("Fund Received", fr_name)
		record_publish_state(
			"Fund Received", fr.name, TOPIC_FUND_RECEIVED, fr.workflow_state or "Draft", FR_PUBLISHED_STATE
		)
		if not publish_fund_received(fr):
			raise Exception("Kafka publish returned False")

		update_fields = {"workflow_state": FR_PUBLISHED_STATE}
		state_doc = next(
			(s for s in frappe.get_doc("Workflow", FR_WORKFLOW).states if s.state == FR_PUBLISHED_STATE),
			None,
		)
		if state_doc:
			update_fields["docstatus"] = int(state_doc.doc_status or 0)
		frappe.db.set_value("Fund Received", fr.name, update_fields, update_modified=True)
		fr.add_comment("Workflow", _("Published (money already received at registration)"))
		frappe.db.commit()
	except Exception as e:
		frappe.db.rollback()
		_fail("Fund Received", e)
		return

	frappe.msgprint(
		_("Fund Sanction {0} approved and Fund Received {1} published.").format(fs.name, fr_name),
		indicator="green",
	)


@frappe.whitelist()
def resend_quick_fund_events(project_name, delay_seconds=None):
	"""
	Re-publish the approved Fund Sanction, wait, then re-publish the Fund Received — for when
	Accounts rejected the Fund Received because the sanction was not stored yet.
	"""
	from rndopsapp.rndopsapp.kafka.producer import publish_fund_received
	from rndopsapp.rndopsapp.doctype.fund_sanction.fund_sanction import publish_sanction

	frappe.only_for(("System Manager", "staff, RnD"))
	project = frappe.get_doc("Project Registration", project_name)
	if not is_quick_fund_enabled(project):
		frappe.throw(_("{0} is not a Money Received project.").format(project_name))

	fs_name = frappe.db.get_value(
		"Fund Sanction", {"project_proposal": project_name, "workflow_state": "Sanction Approved"}, "name"
	)
	fr_name = frappe.db.get_value(
		"Fund Received", {"prjreg_title": project_name, "workflow_state": FR_PUBLISHED_STATE}, "name"
	)
	if not fs_name or not fr_name:
		frappe.throw(_("Needs an approved Fund Sanction and a Fund Received at {0}.").format(FR_PUBLISHED_STATE))

	if not publish_sanction(frappe.get_doc("Fund Sanction", fs_name)):
		frappe.throw(_("Could not publish Fund Sanction {0}.").format(fs_name))
	time.sleep(cint(delay_seconds or frappe.conf.get("quick_fund_received_delay_seconds") or FR_PUBLISH_DELAY_SECONDS))
	if not publish_fund_received(frappe.get_doc("Fund Received", fr_name)):
		frappe.throw(_("Could not publish Fund Received {0}.").format(fr_name))
	return {"sanction": fs_name, "received": fr_name}
