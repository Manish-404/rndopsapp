import frappe

from rndopsapp.patchs.create_uc_request_workflow import (
	STATE_CA_OFFLINE,
	STATE_REGISTRAR_DEAN_OFFLINE,
	execute as create_workflow,
)


def execute():
	"""Rebuild the UC Request workflow for the offline Registrar / CA audit
	flow (see create_uc_request_workflow) and move requests out of the
	states it drops."""
	if not frappe.db.exists("DocType", "UC Request"):
		return

	create_workflow()

	audited = "IF(uc_type = 'Audited UC', %s, %s)"
	# The old Registrar step sat between HoS and Dean for Audited UCs only
	frappe.db.sql(
		f"""UPDATE `tabUC Request` SET workflow_state = {audited}
		WHERE workflow_state = 'Pending Registrar Verification'""",
		("Pending Dean Approval", STATE_REGISTRAR_DEAN_OFFLINE),
	)
	# Approved by the Dean: Audited UCs now still go for the offline CA audit,
	# the rest are with the Registrar / Dean offline. Both end with Staff
	# uploading the signed copy and notifying the applicant.
	frappe.db.sql(
		f"""UPDATE `tabUC Request` SET workflow_state = {audited}
		WHERE workflow_state = 'Approved'""",
		(STATE_CA_OFFLINE, STATE_REGISTRAR_DEAN_OFFLINE),
	)
	# Non-audited requests the HoS had already forwarded to the Dean online
	frappe.db.sql(
		"""UPDATE `tabUC Request` SET workflow_state = %s
		WHERE workflow_state = 'Pending Dean Approval' AND uc_type != 'Audited UC'""",
		(STATE_REGISTRAR_DEAN_OFFLINE,),
	)
	frappe.db.commit()
