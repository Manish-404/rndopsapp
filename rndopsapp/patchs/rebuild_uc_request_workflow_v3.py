import frappe

from rndopsapp.patchs.create_uc_request_workflow import (
	STATE_CA_OFFLINE,
	STATE_REGISTRAR_DEAN_OFFLINE,
	STATE_SEND_NOTIFICATION,
	execute as create_workflow,
)


def execute():
	"""Rebuild the UC Request workflow with the Pending Send Notification step
	(uploading the signed copy now moves the request out of the offline state)
	and move requests whose signed copy is already uploaded into it."""
	if not frappe.db.exists("DocType", "UC Request"):
		return

	create_workflow()

	frappe.db.sql(
		"""UPDATE `tabUC Request` SET workflow_state = %s
		WHERE workflow_state IN %s AND docstatus = 0
		AND IFNULL(registrar_signed_uc, '') != ''""",
		(STATE_SEND_NOTIFICATION, (STATE_REGISTRAR_DEAN_OFFLINE, STATE_CA_OFFLINE)),
	)
	frappe.db.commit()
