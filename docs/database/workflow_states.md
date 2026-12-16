# Workflow states of every form

Generated from the active Workflow records. A form's current state is in the `workflow_state` column of its table `tab<DocType>`.
To count forms by state: `SELECT workflow_state, COUNT(*) FROM `tab<DocType>` GROUP BY workflow_state`.

Active workflows: 32

## Index

- Acc Head to Head Fund Transfer (`h2h_workflow`)
- Advance Settlement (`Advance Settlement Workflow`)
- Cancellation Request (`Cancellation Request Workflow`)
- Direct Purchase (`Direct_Purchase_Workflow`)
- Disbursal of Consultancy (`Disbursal_Consultancy_Workflow_Through_Rest_API`)
- Disbursal of Honorarium (`Disbursal_Honorarium_Workflow_Through_Rest_API`)
- Fund Received (`fund_received_with_kafka`)
- Fund Sanction (`fund_sanction_workflow`)
- Indent Cum Sanction Sheet (`indent_cum_sanction_sheet_workflow`)
- Indent General Form (`Indent General Workflow`)
- Leave Module (`leave_module_workflow`)
- Loan Request (`loan_workflow_without_copi`)
- Loan Settlement (`loan_settlement_workflow`)
- Miscellaneous Commit (`Miscellaneous_Commit_Workflow`)
- Proforma_Invoice (`porforma_invoice`)
- Project Proposal (`Endorsement Workflow`)
- Project Registration (`pending_approval_prjReg`)
- Project Staff Details (`project_staff_joining_workflow`)
- Project Staff Extension (`Project Staff Extension`)
- Project Staff Resignation (`project_staff_resignation_workflow`)
- proprietary_purchase (`proprietary_purchase Workflow`)
- Rate Contract (`Rate_contract_workflow`)
- Recruitment Adhoc Contractual (`recruitment_work_flow`)
- Reimbursement (`Reimbursement`)
- repair_replacement (`repair_replacement Workflow`)
- Selection Committee Report (`Selection Committee Report Workflow`)
- standerdized_purchase (`standerdized_purchase Workflow`)
- TA DA Settlement (`TA_DA_settlement_workflow`)
- Temporary Advance (`Temp_Adv_Workflow_Through_Rest_API`)
- Top Up Fellowship (`topup_fellowship_workflow`)
- Travel (`Travel_Workflow`)
- UC Request (`uc_request_workflow`)

## Acc Head to Head Fund Transfer

Workflow `h2h_workflow`; table `tabAcc Head to Head Fund Transfer`; rows: 6

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 0 |
| Pending Staff Approval | Draft | staff, RnD | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 1 |
| Approved | Submitted | Administrator | 5 |
| Rejected | Draft | Administrator | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## Advance Settlement

Workflow `Advance Settlement Workflow`; table `tabAdvance Settlement`; rows: 7

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 2 |
| Draft | Draft | Independent Researcher | 2 |
| Pending Staff Approval | Draft | staff, RnD | 3 |
| Needs Correction (PE) | Draft | Permanent Employee | 0 |
| Needs Correction (PS) | Draft | project staff | 0 |
| Needs Correction (IR) | Draft | Independent Researcher | 0 |
| Approved | Draft | System Manager | 2 |
| Rejected | Draft | System Manager | 0 |
| Pending PI Approval | Draft | Permanent Employee | 0 |
| Pending Mentor Approval | Draft | Mentor | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Pending Staff Approval | Verify (With Hardcopy) | Approved | staff, RnD |
| Pending Mentor Approval | Approve | Pending Staff Approval | Mentor |
| Pending PI Approval | Reject | Rejected | Permanent Employee |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Staff Approval | Put Back | Needs Correction (PE) | staff, RnD |
| Pending Staff Approval | Put Back | Needs Correction (IR) | staff, RnD |

## Cancellation Request

Workflow `Cancellation Request Workflow`; table `tabCancellation Request`; rows: 87

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All | 3 |
| Pending Mentor Approval | Draft | Mentor | 0 |
| Pending Other PI | Draft | Other PI | 4 |
| Pending Head Approval | Draft | head_approver_1 | 0 |
| Pending Staff Approval | Draft | staff, RnD | 31 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Draft | System Manager | 36 |
| Rejected | Draft | System Manager | 0 |

States found in data but not in the workflow: Pending Misc. Staff Approval (2), Pending PI Approval (7), Pending PO Generation (1), POGenerated (2), Sanction Approved (1)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Mentor Approval | All |
| Draft | Submit | Pending Other PI | All |
| Draft | Submit | Pending Head Approval | All |
| Draft | Submit | Pending Staff Approval | All |
| Draft | Submit | Pending HoS Approval | All |
| Draft | Submit | Pending Dean Approval | All |
| Pending Mentor Approval | Approve | Approved | Mentor |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Other PI | Approve | Approved | Other PI |
| Pending Other PI | Reject | Rejected | Other PI |
| Pending Head Approval | Approve | Pending Staff Approval | head_approver_1 |
| Pending Head Approval | Approve | Approved | head_approver_1 |
| Pending Head Approval | Reject | Rejected | head_approver_1 |
| Pending Staff Approval | Approve | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Approve | Approved | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Approve | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Approve | Approved | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## Direct Purchase

Workflow `Direct_Purchase_Workflow`; table `tabDirect Purchase`; rows: 226

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 15 |
| Pending PI Approval | Draft | Permanent Employee | 0 |
| Pending Mentor Approval | Draft | Mentor | 0 |
| Pending Staff Approval | Draft | staff, RnD | 1 |
| Pending Head Approval | Draft | head_approver_1 | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 4 |
| Approved | Draft | Administrator | 10 |
| Pending Staff Verification | Draft | Administrator | 10 |
| RDP-11 Generated | Draft | Administrator | 0 |
| RDP-11 Verified | Draft | Administrator | 1 |
| Sanction Sheet Generated | Draft | Administrator | 4 |
| Sanction Sheet Printed | Draft | Administrator | 15 |
| Sanction Approved | Draft | Administrator | 19 |
| POGenerated | Submitted | Administrator | 127 |
| Rejected | Cancelled | Administrator | 1 |
| Pending Director Approval | Draft | Director | 0 |
| Pending Other PI | Draft | Permanent Employee | 1 |
| PO Adjustment | Submitted | staff, RnD | 1 |

States found in data but not in the workflow: Cancelled (17)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending Head Approval | Inspired Faculty |
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending PI Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending Mentor Approval | Forward | Pending Staff Approval | Mentor |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Put Back | Draft | staff, RnD |
| Approved | Submit P-11 | Pending Staff Verification | Permanent Employee |
| Pending Staff Verification | Verify Hardcopy | RDP-11 Verified | staff, RnD |
| RDP-11 Verified | Generate Sanction Sheet | Sanction Sheet Generated | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Sanction Sheet Generated | Mark Print Taken | Sanction Sheet Printed | Permanent Employee |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Sanction Sheet Printed | Verify Sanction Sheet | Sanction Approved | staff, RnD |
| Pending Dean Approval | Forward | Pending Director Approval | Dean, RnD |
| Sanction Approved | Generate PO | POGenerated | staff, RnD |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Director Approval | Approve | Approved | Director |
| Draft | Submit | Pending Other PI | Independent Researcher |
| Draft | Submit | Pending Other PI | Inspired Faculty |
| Draft | Submit | Pending Other PI | Permanent Employee |
| Draft | Submit | Pending Other PI | head_approver_1 |
| Draft | Submit | Pending Other PI | project staff |
| Pending Other PI | Forward | Pending Staff Approval | Permanent Employee |
| Pending Other PI | Put Back | Draft | Permanent Employee |
| Pending Other PI | Forward | Pending Staff Approval | head_approver_1 |
| Pending Other PI | Put Back | Draft | head_approver_1 |
| POGenerated | PO Adjustment | PO Adjustment | staff, RnD |

## Disbursal of Consultancy

Workflow `Disbursal_Consultancy_Workflow_Through_Rest_API`; table `tabDisbursal of Consultancy`; rows: 46

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 6 |
| Pending PI Approval | Draft | All_ProRnd_User | 10 |
| Pending Staff Approval | Draft | staff, RnD | 3 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 1 |
| Pending Dean Approval | Draft | Dean, RnD | 1 |
| Approved | Submitted | Administrator | 24 |
| Rejected | Submitted | Administrator | 1 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending PI Approval | Independent Researcher |
| Draft | Submit | Pending PI Approval | Inspire Faculty |
| Pending PI Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending PI Approval | Put Back | Draft | Permanent Employee |
| Pending PI Approval | Reject | Rejected | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Put Back | Pending PI Approval | staff, RnD |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending Dean Approval | Put Back | Pending Staff Approval | Dean, RnD |
| Pending Dean Approval | Put Back | Pending PI Approval | Dean, RnD |
| Pending Dean Approval | Put Back | Draft | Dean, RnD |

## Disbursal of Honorarium

Workflow `Disbursal_Honorarium_Workflow_Through_Rest_API`; table `tabDisbursal of Honorarium`; rows: 101

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 2 |
| Pending PI Approval | Draft | Permanent Employee | 0 |
| Pending Staff Approval | Draft | staff, RnD | 3 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 1 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Submitted | Administrator | 91 |
| Rejected | Submitted | Administrator | 0 |
| Pending Director Approval | Draft | Dean, RnD | 0 |

States found in data but not in the workflow: Cancelled (4)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending Dean Approval | Forward | Pending Director Approval | Dean, RnD |
| Pending Director Approval | Approve | Approved | Dean, RnD |
| Pending Director Approval | Reject | Rejected | Dean, RnD |

## Fund Received

Workflow `fund_received_with_kafka`; table `tabFund Received`; rows: 564

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 15 |
| Draft | Draft | Independent Researcher | 15 |
| Draft | Draft | project staff | 15 |
| Pending Misc. Staff Approval | Draft | RnD Miscellaneous | 39 |
| PENDING_APPROVAL | Draft | System Manager | 13 |
| Pending Misc. Staff Approval(Deposit Slip Pending) | Draft | RnD Miscellaneous | 7 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 3 |
| Approved | Submitted | RnD Accounts | 428 |
| Fund Received | Submitted | System Manager | 48 |
| Pending Rectification | Draft | staff, RnD | 4 |
| Pending Reconciliation | Draft | System Manager | 0 |
| Rejected | Draft | System Manager | 7 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Misc. Staff Approval | Permanent Employee |
| Draft | Submit | Pending Misc. Staff Approval | Independent Researcher |
| Draft | Submit | Pending Misc. Staff Approval | project staff |
| Pending Misc. Staff Approval | Forward | PENDING_APPROVAL | RnD Miscellaneous |
| Pending Misc. Staff Approval | Put Back | Draft | RnD Miscellaneous |
| PENDING_APPROVAL | Approve | Pending Misc. Staff Approval(Deposit Slip Pending) | System Manager |
| PENDING_APPROVAL | Put Back | Pending Misc. Staff Approval | RnD Administration |
| Pending Misc. Staff Approval(Deposit Slip Pending) | Generate Deposit Slip | Pending HoS Approval | RnD Miscellaneous |
| Pending Misc. Staff Approval(Deposit Slip Pending) | Put Back | PENDING_APPROVAL | RnD Miscellaneous |
| Pending HoS Approval | Approve | Approved | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending Misc. Staff Approval(Deposit Slip Pending) | Hos, RnD (Head of Section, RnD) |
| Approved | Verify | Fund Received | RnD Accounts |
| Pending Rectification | Forward | PENDING_APPROVAL | staff, RnD |

## Fund Sanction

Workflow `fund_sanction_workflow`; table `tabFund Sanction`; rows: 620

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 24 |
| Draft | Draft | Independent Researcher | 24 |
| Draft | Draft | project staff | 24 |
| Pending Staff Approval | Submitted | staff, RnD | 6 |
| Pending HoS Approval | Submitted | Hos, RnD (Head of Section, RnD) | 2 |
| Pending Dean Approval | Submitted | Dean, RnD | 1 |
| Needs Correction (PE) | Submitted | Permanent Employee | 1 |
| Needs Correction (IR) | Submitted | Independent Researcher | 0 |
| Needs Correction (PS) | Submitted | project staff | 0 |
| Sanction Approved | Submitted | System Manager | 585 |
| Rejected | Cancelled | System Manager | 1 |
| PendIng Fund Submission | Submitted | Dean, RnD | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Staff Approval | Independent Researcher |
| Draft | Submit | Pending Staff Approval | project staff |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Put Back | Needs Correction (PE) | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Sanction Approved | Dean, RnD |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Needs Correction (PE) | Resubmit | Pending Staff Approval | Permanent Employee |
| Needs Correction (IR) | Resubmit | Pending Staff Approval | Independent Researcher |
| Needs Correction (PS) | Resubmit | Pending Staff Approval | project staff |
| Sanction Approved | Add Fund | PendIng Fund Submission | Dean, RnD |

## Indent Cum Sanction Sheet

Workflow `indent_cum_sanction_sheet_workflow`; table `tabIndent Cum Sanction Sheet`; rows: 178

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 38 |
| Pending PI Approval | Submitted | Permanent Employee | 0 |
| Pending Mentor Approval | Submitted | Mentor | 0 |
| Pending Other PI | Submitted | Other PI | 6 |
| Pending Head Approval | Submitted | head_approver_1 | 0 |
| Pending Staff Approval | Submitted | staff, RnD | 4 |
| Pending HoS Approval | Submitted | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Submitted | Ado_RnD | 0 |
| Approved | Submitted | Administrator | 0 |
| Pending Dean Approval | Submitted | Dean, RnD | 1 |
| Pending PO Generation | Submitted | staff, RnD | 13 |
| PO Generated | Submitted | staff, RnD | 115 |
| PO Delivered | Submitted | Administrator | 0 |
| Rejected | Cancelled | Administrator | 0 |
| Put Back | Submitted | All_ProRnd_User | 0 |
| Pending Director Approval | Submitted | Dean, RnD | 0 |

States found in data but not in the workflow: Cancelled (1)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | All_ProRnd_User |
| Draft | Submit | Pending Mentor Approval | All_ProRnd_User |
| Draft | Submit | Pending Other PI | All_ProRnd_User |
| Draft | Submit | Pending Head Approval | All_ProRnd_User |
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending PI Approval | Forward | Pending Other PI | Permanent Employee |
| Pending PI Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending PI Approval | Reject | Rejected | Permanent Employee |
| Pending Mentor Approval | Forward | Pending Head Approval | Mentor |
| Pending Mentor Approval | Forward | Pending Staff Approval | Mentor |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Other PI | Forward | Pending Head Approval | Other PI |
| Pending Other PI | Forward | Pending Staff Approval | Other PI |
| Pending Other PI | Reject | Rejected | Other PI |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Pending Head Approval | Reject | Rejected | head_approver_1 |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Forward | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Approve | Pending PO Generation | Ado_RnD |
| Pending Associate Dean | Reject | Rejected | Ado_RnD |
| Pending Dean Approval | Approve | Pending PO Generation | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending PO Generation | Generate PO | PO Generated | staff, RnD |
| Pending Staff Approval | Put Back | Pending PI Approval | staff, RnD |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending Associate Dean | Put Back | Pending HoS Approval | Associate Dean, RND |
| Pending Director Approval | Approve | Pending PO Generation | Dean, RnD |
| Pending Director Approval | Reject | Rejected | Dean, RnD |
| Pending Director Approval | Put Back | Pending HoS Approval | Dean, RnD |

## Indent General Form

Workflow `Indent General Workflow`; table `tabIndent General Form`; rows: 27

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 4 |
| Draft | Draft | head_approver_1 | 4 |
| Pending Staff Approval | Draft | staff, RnD | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Submitted | Administrator | 22 |
| Rejected | Draft | Permanent Employee | 1 |
| Put Back | Draft | All_ProRnd_User | 0 |
| Pending Director Approval | Draft | Dean, RnD | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Forward | Pending Director Approval | Dean, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Rejected | Edit | Draft | Permanent Employee |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending Director Approval | Approve | Approved | Dean, RnD |

## Leave Module

Workflow `leave_module_workflow`; table `tabLeave Module`; rows: 185

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | project staff | 23 |
| Draft | Draft | Inspired Faculty | 23 |
| Draft | Draft | Independent Researcher | 23 |
| Draft | Draft | staff, RnD | 23 |
| Pending PI Approval | Draft | Permanent Employee | 22 |
| Pending Mentor Approval | Draft | Permanent Employee | 2 |
| Pending Staff Approval | Draft | RnD HR | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 12 |
| Pending Associate Dean Approval | Draft | Ado_RnD | 0 |
| Approved | Submitted | Administrator | 125 |
| Rejected | Draft | Administrator | 1 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending Mentor Approval | Inspired Faculty |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending Staff Approval | staff, RnD |
| Draft | Submit | Pending HoS Approval | staff, RnD |
| Draft | Submit | Pending HoS Approval | staff, RnD |
| Pending PI Approval | Approve | Approved | Permanent Employee |
| Pending PI Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending PI Approval | Put Back | Draft | Permanent Employee |
| Pending PI Approval | Reject | Rejected | Permanent Employee |
| Pending Mentor Approval | Approve | Approved | Permanent Employee |
| Pending Mentor Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending Mentor Approval | Put Back | Draft | Permanent Employee |
| Pending Mentor Approval | Reject | Rejected | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | RnD HR |
| Pending Staff Approval | Put Back | Pending PI Approval | RnD HR |
| Pending HoS Approval | Forward | Pending Associate Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Forward | Pending PI Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Forward | Pending Associate Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean Approval | Approve | Approved | Ado_RnD |
| Pending Associate Dean Approval | Put Back | Pending HoS Approval | Ado_RnD |
| Pending Associate Dean Approval | Reject | Rejected | Ado_RnD |

## Loan Request

Workflow `loan_workflow_without_copi`; table `tabLoan Request`; rows: 15

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 2 |
| Pending PI Approval | Submitted | Permanent Employee | 0 |
| Pending Staff Approval | Submitted | staff, RnD | 0 |
| Pending HoS Approval | Submitted | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Submitted | Dean, RnD | 0 |
| Pending Associate Dean | Submitted | Ado_RnD | 0 |
| Approved | Cancelled | Administrator | 11 |
| Rejected | Submitted | Administrator | 0 |
| Put Back | Submitted | All_ProRnd_User | 0 |
| Pending @ Staff (Deposit Loan) | Submitted | staff, RnD | 0 |

States found in data but not in the workflow: Cancelled (1)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Pending @ Staff (Deposit Loan) | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending @ Staff (Deposit Loan) | Deposit Loan | Approved | staff, RnD |

## Loan Settlement

Workflow `loan_settlement_workflow`; table `tabLoan Settlement`; rows: 27

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Pending Staff Processing | Draft | staff, RnD | 23 |
| Processed | Draft | staff, RnD | 4 |
| Rejected | Draft | staff, RnD | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Pending Staff Processing | Process | Processed | staff, RnD |
| Pending Staff Processing | Reject | Rejected | staff, RnD |

## Miscellaneous Commit

Workflow `Miscellaneous_Commit_Workflow`; table `tabMiscellaneous Commit`; rows: 358

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 1 |
| Pending Staff Approval | Draft | staff, RnD | 1 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 4 |
| Approved | Submitted | Administrator | 351 |
| Rejected | Submitted | Administrator | 1 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## Proforma_Invoice

Workflow `porforma_invoice`; table `tabProforma_Invoice`; rows: 12

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 1 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 1 |
| Approved | Draft | Administrator | 10 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending HoS Approval | Permanent Employee |
| Pending HoS Approval | Approve | Approved | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Draft | Hos, RnD (Head of Section, RnD) |

## Project Proposal

Workflow `Endorsement Workflow`; table `tabProject Proposal`; rows: 0

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Draft | System Manager | 0 |
| Rejected | Draft | System Manager | 0 |
| Put Back | Draft | All_ProRnd_User | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit for Endorsement | Pending Dean Approval | Permanent Employee |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending Dean Approval | Put Back | Put Back | Dean, RnD |
| Put Back | Resubmit for Endorsement | Pending Dean Approval | System Manager |

## Project Registration

Workflow `pending_approval_prjReg`; table `tabProject Registration`; rows: 1167

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 8 |
| Draft | Draft | Independent Researcher | 8 |
| Draft | Draft | project staff | 8 |
| Draft | Draft | head_approver_1 | 8 |
| Pending Mentor Approval | Submitted | Mentor | 0 |
| Pending Head Approval | Submitted | head_approver_1 | 54 |
| Pending Staff Approval | Submitted | staff, RnD | 29 |
| Pending HoS Approval | Submitted | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Submitted | Dean, RnD | 2 |
| Needs Correction (PE) | Submitted | Permanent Employee | 8 |
| Needs Correction (IR) | Submitted | Independent Researcher | 0 |
| Needs Correction (PS) | Submitted | project staff | 0 |
| needNeeds Correction (Head) | Submitted | head_approver_1 | 0 |
| Approved | Submitted | System Manager | 1000 |
| Rejected | Cancelled | System Manager | 0 |
| Endorsement Approved | Submitted | All_ProRnd_User | 58 |
| Endorsement Draft | Draft | System Manager | 0 |
| Endorsement Pending at Dean | Draft | Dean, RnD | 1 |
| Pending PI Approval | Draft | Permanent Employee | 0 |

States found in data but not in the workflow: Cancelled (7)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Head Approval | Permanent Employee |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending Head Approval | project staff |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending Mentor Approval | Forward | Pending Staff Approval | Mentor |
| Pending Mentor Approval | Put Back | Needs Correction (IR) | Mentor |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Pending Head Approval | Put Back | Needs Correction (PE) | head_approver_1 |
| Pending Head Approval | Reject | Rejected | head_approver_1 |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Put Back | Pending Head Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Needs Correction (PE) | Resubmit | Pending Head Approval | Permanent Employee |
| Needs Correction (IR) | Resubmit | Pending Mentor Approval | Independent Researcher |
| Needs Correction (PS) | Resubmit | Pending Head Approval | project staff |
| needNeeds Correction (Head) | Resubmit | Pending Staff Approval | head_approver_1 |
| Endorsement Draft | Submit Endorsement | Pending Dean Approval | System Manager |
| Endorsement Pending at Dean | Approve | Endorsement Approved | Dean, RnD |
| Endorsement Approved | Submit | Pending Head Approval | Permanent Employee |
| Pending Dean Approval | Put Back to Staff | Pending Staff Approval | Dean, RnD |
| Pending Dean Approval | Put Back to Head | Pending Head Approval | Dean, RnD |
| Pending Dean Approval | Put Back to PI | Needs Correction (PE) | Dean, RnD |
| Pending HoS Approval | Put Back to Head | Pending Head Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back to PI | Needs Correction (PE) | Hos, RnD (Head of Section, RnD) |
| Pending Staff Approval | Put Back to PI | Needs Correction (PE) | staff, RnD |
| Pending Head Approval | Put Back to PI | Needs Correction (PE) | head_approver_1 |
| Draft | Submit | Pending Mentor Approval | Inspired Faculty |
| Draft | Submit | Pending Mentor Approval | Inspire Faculty |

## Project Staff Details

Workflow `project_staff_joining_workflow`; table `tabProject Staff Details`; rows: 265

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | staff, RnD | 2 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean Approval | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Draft | Administrator | 263 |
| Rejected | Draft | Dean, RnD | 0 |
| Put Back | Draft | All_ProRnd_User | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Associate Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean Approval | Approve | Approved | Ado_RnD |

## Project Staff Extension

Workflow `Project Staff Extension`; table `tabProject Staff Extension`; rows: 35

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | project staff | 0 |
| Pending PI Approval | Submitted | Permanent Employee | 3 |
| Pending Staff Approval | Submitted | staff, RnD | 3 |
| Pending HoS Approval | Submitted | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean Approval | Submitted | Ado_RnD | 0 |
| Approved | Submitted | Administrator | 27 |
| Rejected | Cancelled | Administrator | 0 |

States found in data but not in the workflow: Completed (2)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Pending PI Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Associate Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean Approval | Approve | Approved | Ado_RnD |
| Pending Associate Dean Approval | Reject | Rejected | Ado_RnD |

## Project Staff Resignation

Workflow `project_staff_resignation_workflow`; table `tabProject Staff Resignation`; rows: 11

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | project staff | 0 |
| Pending PI Approval | Draft | Permanent Employee | 0 |
| Pending Staff Approval | Draft | staff, RnD | 2 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 2 |
| Approved | Submitted | Administrator | 7 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Pending PI Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending PI Approval | Put Back | Draft | Permanent Employee |
| Pending PI Approval | Put Back | Draft | Independent Researcher |
| Pending PI Approval | Put Back | Draft | Inspired Faculty |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Put Back | Pending PI Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |

## proprietary_purchase

Workflow `proprietary_purchase Workflow`; table `tabproprietary_purchase`; rows: 14

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | project staff | 0 |
| Pending PI Approval | Draft | Principal Investigator | 0 |
| Pending Other PI | Draft | Other PI | 0 |
| Pending Mentor Approval | Draft | Mentor | 0 |
| Pending HoD Approval | Draft | HoD (Head of Department) | 0 |
| Pending Staff Approval | Draft | staff, RnD | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Associate Dean, RND | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Pending Director Approval | Draft | Director | 0 |
| Approved | Submitted | staff, RnD | 0 |
| Rejected | Cancelled | staff, RnD | 0 |

States found in data but not in the workflow: Pending PO Generation (2), PO Generated (12)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending HoD Approval | Inspire Faculty |
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Other PI | Permanent Employee |
| Pending PI Approval | Approve | Pending Staff Approval | Principal Investigator |
| Pending PI Approval | Approve | Pending Other PI | Principal Investigator |
| Pending PI Approval | Reject | Rejected | Principal Investigator |
| Pending Mentor Approval | Approve | Pending HoD Approval | Mentor |
| Pending Mentor Approval | Approve | Pending Other PI | Mentor |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Other PI | Approve | Pending Staff Approval | Principal Investigator |
| Pending Other PI | Reject | Rejected | Principal Investigator |
| Pending HoD Approval | Approve | Pending Staff Approval | HoD (Head of Department) |
| Pending HoD Approval | Reject | Rejected | HoD (Head of Department) |
| Pending Staff Approval | Approve | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Approve | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Approve | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Approve | Approved | Associate Dean, RND |
| Pending Associate Dean | Reject | Rejected | Associate Dean, RND |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## Rate Contract

Workflow `Rate_contract_workflow`; table `tabRate Contract`; rows: 121

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 8 |
| Pending PI Approval | Draft | Permanent Employee | 0 |
| Pending Mentor Approval | Draft | All_ProRnd_User | 0 |
| Pending Head Approval | Draft | head_approver_1 | 0 |
| Pending Other PI | Draft | Other PI | 5 |
| Pending Staff Approval | Draft | staff, RnD | 7 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 1 |
| Approved | Draft | Administrator | 0 |
| Rejected | Draft | Administrator | 0 |

States found in data but not in the workflow: Pending PO Generation (11), PO Generated (89)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Pending PI Approval | Forward | Pending Staff Approval | All_ProRnd_User |
| Pending PI Approval | Forward | Pending Other PI | All_ProRnd_User |
| Pending Other PI | Forward | Pending Staff Approval | All_ProRnd_User |
| Draft | Submit | Pending Other PI | All_ProRnd_User |
| Draft | Submit | Pending Mentor Approval | All_ProRnd_User |
| Pending Mentor Approval | Forward | Pending Staff Approval | All_ProRnd_User |
| Pending Staff Approval | Forward | Pending HoS Approval | RnD Miscellaneous |
| Draft | Submit | Pending Head Approval | All_ProRnd_User |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Draft | Submit | Pending Other PI | All_ProRnd_User |
| Draft | Submit | Pending Staff Approval | All_ProRnd_User |
| Draft | Submit | Pending Other PI | All_ProRnd_User |
| Pending Mentor Approval | Forward | Pending Staff Approval | Mentor |
| Pending Head Approval | Forward | Pending Other PI | head_approver_1 |
| Pending Other PI | Forward | Pending Head Approval | All_ProRnd_User |
| Pending HoS Approval | Forward | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Approve | Approved | Ado_RnD |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending PI Approval | Reject | Rejected | Permanent Employee |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Head Approval | Reject | Rejected | head_approver_1 |
| Pending Other PI | Reject | Rejected | Other PI |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Reject | Rejected | Ado_RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending PI Approval | Put Back | Draft | Permanent Employee |
| Pending Mentor Approval | Put Back | Draft | Mentor |
| Pending Head Approval | Put Back | Draft | head_approver_1 |
| Pending Other PI | Put Back | Pending PI Approval | Other PI |
| Pending Other PI | Put Back | Pending Mentor Approval | Other PI |
| Pending Other PI | Put Back | Pending Head Approval | Other PI |
| Pending Other PI | Put Back | Draft | Other PI |
| Pending Head Approval | Put Back | Pending Other PI | head_approver_1 |
| Pending Staff Approval | Put Back | Pending Head Approval | staff, RnD |
| Pending Staff Approval | Put Back | Pending Other PI | staff, RnD |
| Pending Staff Approval | Put Back | Pending PI Approval | staff, RnD |
| Pending Staff Approval | Put Back | Pending Mentor Approval | staff, RnD |
| Pending Staff Approval | Put Back | Pending Head Approval | staff, RnD |
| Pending Staff Approval | Put Back | Draft | staff, RnD |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Put Back | Pending HoS Approval | Ado_RnD |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |

## Recruitment Adhoc Contractual

Workflow `recruitment_work_flow`; table `tabRecruitment Adhoc Contractual`; rows: 123

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 5 |
| Pending Head Approval | Submitted | head_approver_1 | 5 |
| Pending Staff Approval | Submitted | staff, RnD | 2 |
| Pending HoS Approval | Submitted | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Submitted | Ado_RnD | 0 |
| Pending Dean Approval | Submitted | Dean, RnD | 0 |
| Approved | Submitted | Administrator | 104 |
| Rejected | Cancelled | Administrator | 0 |
| Put Back | Draft | All_ProRnd_User | 0 |
| Pending PI Approval | Submitted | Permanent Employee | 6 |

States found in data but not in the workflow: Cancelled (1)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Head Approval | Permanent Employee |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Pending Head Approval | Put Back | Pending PI Approval | head_approver_1 |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Forward | Pending Dean Approval | Ado_RnD |
| Pending Associate Dean | Put Back | Pending HoS Approval | Ado_RnD |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Put Back | Pending Associate Dean | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending PI Approval | Submit | Pending Head Approval | Permanent Employee |

## Reimbursement

Workflow `Reimbursement`; table `tabReimbursement`; rows: 397

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 19 |
| Draft | Draft | Independent Researcher | 19 |
| Pending Staff Approval | Draft | staff, RnD | 68 |
| Needs Correction (PE) | Draft | Permanent Employee | 0 |
| Needs Correction (PS) | Draft | project staff | 0 |
| Needs Correction (IR) | Draft | Independent Researcher | 0 |
| Approved | Draft | System Manager | 306 |
| Rejected | Draft | System Manager | 0 |
| Pending PI Approval | Draft | Permanent Employee | 3 |
| Pending Mentor Approval | Draft | Mentor | 0 |

States found in data but not in the workflow: Cancelled (1)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending PI Approval | Permanent Employee |
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending PI Approval | Independent Researcher |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending Staff Approval | Verify (With Hardcopy) | Approved | staff, RnD |
| Pending Mentor Approval | Approve | Pending Staff Approval | Mentor |
| Pending PI Approval | Reject | Rejected | Permanent Employee |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Staff Approval | Put Back | Needs Correction (PE) | staff, RnD |
| Pending Staff Approval | Put Back | Needs Correction (IR) | staff, RnD |
| Pending PI Approval | Approve | Pending Staff Approval | Permanent Employee |
| Pending PI Approval | Put Back | Needs Correction (PE) | Permanent Employee |
| Pending PI Approval | Approve | Pending Staff Approval | head_approver_1 |
| Pending PI Approval | Put Back | Draft | head_approver_1 |
| Pending PI Approval | Reject | Rejected | head_approver_1 |

## repair_replacement

Workflow `repair_replacement Workflow`; table `tabrepair_replacement`; rows: 1

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | project staff | 0 |
| Pending PI Approval | Draft | Principal Investigator | 0 |
| Pending Other PI | Draft | Other PI | 1 |
| Pending Mentor Approval | Draft | Mentor | 0 |
| Pending HoD Approval | Draft | HoD (Head of Department) | 0 |
| Pending Staff Approval | Draft | staff, RnD | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Associate Dean, RND | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Pending Director Approval | Draft | Director | 0 |
| Approved | Submitted | staff, RnD | 0 |
| Rejected | Cancelled | staff, RnD | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending HoD Approval | Inspire Faculty |
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Other PI | Permanent Employee |
| Pending PI Approval | Approve | Pending Staff Approval | Principal Investigator |
| Pending PI Approval | Approve | Pending Other PI | Principal Investigator |
| Pending PI Approval | Reject | Rejected | Principal Investigator |
| Pending Mentor Approval | Approve | Pending HoD Approval | Mentor |
| Pending Mentor Approval | Approve | Pending Other PI | Mentor |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Other PI | Approve | Pending Staff Approval | Principal Investigator |
| Pending Other PI | Reject | Rejected | Principal Investigator |
| Pending HoD Approval | Approve | Pending Staff Approval | HoD (Head of Department) |
| Pending HoD Approval | Reject | Rejected | HoD (Head of Department) |
| Pending Staff Approval | Approve | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Approve | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Approve | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Approve | Approved | Associate Dean, RND |
| Pending Associate Dean | Reject | Rejected | Associate Dean, RND |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## Selection Committee Report

Workflow `Selection Committee Report Workflow`; table `tabSelection Committee Report`; rows: 100

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 4 |
| Draft | Draft | Independent Researcher | 4 |
| Pending Staff Approval | Draft | staff, RnD | 4 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Submitted | Administrator | 91 |
| Rejected | Draft | Dean, RnD | 0 |
| Approved-Appointment Order Generation | Submitted | staff, RnD | 0 |
| Pending Director Approval | Draft | staff, RnD | 1 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Forward | Pending Dean Approval | Ado_RnD |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Staff Approval | Put Back | Draft | staff, RnD |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Put Back | Pending HoS Approval | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Approved | Approve | Approved-Appointment Order Generation | staff, RnD |
| Pending Director Approval | Approve | Approved | Dean, RnD |

## standerdized_purchase

Workflow `standerdized_purchase Workflow`; table `tabstanderdized_purchase`; rows: 15

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | project staff | 3 |
| Pending PI Approval | Draft | Principal Investigator | 0 |
| Pending Other PI | Draft | Other PI | 0 |
| Pending Mentor Approval | Draft | Mentor | 0 |
| Pending HoD Approval | Draft | HoD (Head of Department) | 0 |
| Pending Staff Approval | Draft | staff, RnD | 1 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Associate Dean, RND | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Pending Director Approval | Draft | Director | 0 |
| Approved | Submitted | staff, RnD | 0 |
| Rejected | Cancelled | staff, RnD | 0 |

States found in data but not in the workflow: Pending PO Generation (2), PO Generated (9)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending HoD Approval | Inspire Faculty |
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Other PI | Permanent Employee |
| Pending PI Approval | Approve | Pending Staff Approval | Principal Investigator |
| Pending PI Approval | Approve | Pending Other PI | Principal Investigator |
| Pending PI Approval | Reject | Rejected | Principal Investigator |
| Pending Mentor Approval | Approve | Pending HoD Approval | Mentor |
| Pending Mentor Approval | Approve | Pending Other PI | Mentor |
| Pending Mentor Approval | Reject | Rejected | Mentor |
| Pending Other PI | Approve | Pending Staff Approval | Principal Investigator |
| Pending Other PI | Reject | Rejected | Principal Investigator |
| Pending HoD Approval | Approve | Pending Staff Approval | HoD (Head of Department) |
| Pending HoD Approval | Reject | Rejected | HoD (Head of Department) |
| Pending Staff Approval | Approve | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Approve | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Approve | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Approve | Approved | Associate Dean, RND |
| Pending Associate Dean | Reject | Rejected | Associate Dean, RND |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## TA DA Settlement

Workflow `TA_DA_settlement_workflow`; table `tabTA DA Settlement`; rows: 92

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 5 |
| Pending PI Approval | Draft | Permanent Employee | 1 |
| Pending Staff Approval | Draft | staff, RnD | 15 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Draft | Administrator | 70 |
| Rejected | Submitted | Administrator | 1 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Staff Approval | Independent Researcher |
| Draft | Submit | Pending Staff Approval | Inspire Faculty |
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending PI Approval | Student |
| Pending PI Approval | Forward | Pending Staff Approval | Permanent Employee |
| Pending PI Approval | Put Back | Draft | Permanent Employee |
| Pending PI Approval | Reject | Rejected | Permanent Employee |
| Pending Staff Approval | Approve | Approved | staff, RnD |
| Pending Staff Approval | Put Back | Draft | staff, RnD |
| Pending Staff Approval | Put Back | Pending PI Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |

## Temporary Advance

Workflow `Temp_Adv_Workflow_Through_Rest_API`; table `tabTemporary Advance`; rows: 33

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 2 |
| Pending Applicant Acknowledgment | Draft | All_ProRnd_User | 0 |
| Pending PI Approval | Draft | All_ProRnd_User | 0 |
| Pending Mentor Approval | Draft | All_ProRnd_User | 0 |
| Pending Staff Approval | Draft | staff, RnD | 5 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Submitted | Administrator | 19 |
| Rejected | Submitted | Administrator | 4 |

States found in data but not in the workflow: Cancelled (3)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Forward | Pending Applicant Acknowledgment | All_ProRnd_User |
| Draft | Submit | Pending PI Approval | All_ProRnd_User |
| Draft | Forward | Pending Mentor Approval | All_ProRnd_User |
| Draft | Submit | Pending Staff Approval | Permanent Employee |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending Applicant Acknowledgment | Acknowledge | Pending PI Approval | All_ProRnd_User |
| Pending Applicant Acknowledgment | Acknowledge | Pending Mentor Approval | All_ProRnd_User |
| Pending Applicant Acknowledgment | Acknowledge | Pending Staff Approval | All_ProRnd_User |
| Pending Applicant Acknowledgment | Reject | Rejected | All_ProRnd_User |
| Pending PI Approval | Approve | Pending Staff Approval | All_ProRnd_User |
| Pending PI Approval | Reject | Rejected | All_ProRnd_User |
| Pending Mentor Approval | Approve | Pending Staff Approval | All_ProRnd_User |
| Pending Mentor Approval | Reject | Rejected | All_ProRnd_User |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Forward | Pending Associate Dean | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Approve | Approved | Ado_RnD |
| Pending Associate Dean | Reject | Rejected | Ado_RnD |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending Dean Approval | Put Back | Pending Staff Approval | Dean, RnD |
| Pending Dean Approval | Put Back | Pending PI Approval | Dean, RnD |
| Pending Dean Approval | Put Back | Draft | Dean, RnD |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Pending PI Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back | Draft | Hos, RnD (Head of Section, RnD) |
| Pending Staff Approval | Put Back | Draft | staff, RnD |
| Pending Staff Approval | Put Back | Draft | staff, RnD |

## Top Up Fellowship

Workflow `topup_fellowship_workflow`; table `tabTop Up Fellowship`; rows: 48

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 12 |
| Pending PI Approval | Draft | Permanent Employee | 0 |
| Pending Staff Approval | Draft | staff, RnD | 6 |
| Pending @Academics | Draft | staff, RnD | 0 |
| Pending Head Approval | Draft | head_approver_1 | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean Approval | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 3 |
| Approved | Submitted | Administrator | 27 |
| Rejected | Draft | Administrator | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Head Approval | Permanent Employee |
| Draft | Submit | Pending PI Approval | Student |
| Pending PI Approval | Forward | Pending Head Approval | head_approver_1 |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## Travel

Workflow `Travel_Workflow`; table `tabTravel`; rows: 196

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | All_ProRnd_User | 19 |
| Pending PI Approval | Draft | Permanent Employee | 6 |
| Pending Staff Approval | Draft | staff, RnD | 2 |
| Pending Head Approval | Draft | head_approver_1 | 7 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Associate Dean | Draft | Ado_RnD | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 3 |
| Approved | Submitted | Administrator | 154 |
| Rejected | Draft | Administrator | 0 |
| Pending Mentor Approval | Draft | Mentor | 0 |
| Pending Director Approval | Draft | Dean, RnD | 3 |
| Pending Other PI | Draft | Permanent Employee | 0 |

States found in data but not in the workflow: Cancelled (2)

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Head Approval | Permanent Employee |
| Draft | Submit | Pending PI Approval | Student |
| Draft | Submit | Pending PI Approval | project staff |
| Draft | Submit | Pending Mentor Approval | Independent Researcher |
| Draft | Submit | Pending Staff Approval | head_approver_1 |
| Pending PI Approval | Forward | Pending Head Approval | Permanent Employee |
| Pending PI Approval | Forward | Pending Head Approval | Permanent_head |
| Pending Head Approval | Forward | Pending Staff Approval | head_approver_1 |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Associate Dean | Approve | Approved | Ado_RnD |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Put Back | Pending HoS Approval | Dean, RnD |
| Pending Associate Dean | Put Back | Pending HoS Approval | Ado_RnD |
| Pending HoS Approval | Put Back | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending Staff Approval | Put Back | Pending Head Approval | staff, RnD |
| Pending Head Approval | Put Back | Pending PI Approval | head_approver_1 |
| Pending PI Approval | Put Back | Draft | Permanent Employee |
| Pending Mentor Approval | Put Back | Draft | Mentor |
| Pending Mentor Approval | Forward | Pending Head Approval | head_approver_1 |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |
| Pending Associate Dean | Reject | Rejected | Ado_RnD |
| Pending Dean Approval | Put Back to HoS | Pending HoS Approval | Dean, RnD |
| Pending Dean Approval | Put Back to Staff | Pending Staff Approval | Dean, RnD |
| Pending Dean Approval | Put Back to Head | Pending Head Approval | Dean, RnD |
| Pending Dean Approval | Put Back to PI | Pending PI Approval | Dean, RnD |
| Pending Associate Dean | Put Back to HoS | Pending HoS Approval | Ado_RnD |
| Pending Associate Dean | Put Back to Staff | Pending Staff Approval | Ado_RnD |
| Pending Associate Dean | Put Back to Head | Pending Head Approval | Ado_RnD |
| Pending Associate Dean | Put Back to PI | Pending PI Approval | Ado_RnD |
| Pending HoS Approval | Put Back to Staff | Pending Staff Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back to Head | Pending Head Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Put Back to PI | Pending PI Approval | Hos, RnD (Head of Section, RnD) |
| Pending Staff Approval | Put Back to Head | Pending Head Approval | staff, RnD |
| Pending Staff Approval | Put Back to PI | Pending PI Approval | staff, RnD |
| Pending Head Approval | Put Back to PI | Pending PI Approval | head_approver_1 |
| Pending Dean Approval | Send for Director Approval | Pending Director Approval | Dean, RnD |
| Pending Director Approval | Approve | Approved | Dean, RnD |
| Pending Director Approval | Reject | Rejected | Dean, RnD |
| Draft | Submit | Pending Other PI | Permanent Employee |
| Draft | Submit | Pending Other PI | Independent Researcher |
| Draft | Submit | Pending Other PI | Inspire Faculty |
| Pending Other PI | Forward | Pending Head Approval | Permanent Employee |
| Pending Other PI | Put Back | Draft | Permanent Employee |
| Pending Other PI | Forward | Pending Head Approval | Permanent_head |
| Pending Other PI | Put Back | Draft | Permanent_head |

## UC Request

Workflow `uc_request_workflow`; table `tabUC Request`; rows: 0

| State | Docstatus | Who can edit | Forms now |
|---|---|---|---|
| Draft | Draft | Permanent Employee | 0 |
| Pending Staff Review | Draft | staff, RnD | 0 |
| Pending PI Verification | Draft | Permanent Employee | 0 |
| Pending Staff Approval | Draft | staff, RnD | 0 |
| Pending HoS Approval | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Registrar Verification | Draft | Hos, RnD (Head of Section, RnD) | 0 |
| Pending Dean Approval | Draft | Dean, RnD | 0 |
| Approved | Submitted | Dean, RnD | 0 |
| Rejected | Draft | staff, RnD | 0 |

| From state | Action | To state | Role |
|---|---|---|---|
| Draft | Submit | Pending Staff Review | Permanent Employee |
| Pending Staff Review | Forward to PI for Verification | Pending PI Verification | staff, RnD |
| Pending Staff Review | Reject | Rejected | staff, RnD |
| Pending PI Verification | Verify & Print | Pending Staff Approval | Permanent Employee |
| Pending Staff Approval | Forward | Pending HoS Approval | staff, RnD |
| Pending Staff Approval | Reject | Rejected | staff, RnD |
| Pending HoS Approval | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Print & Send to Registrar | Pending Registrar Verification | Hos, RnD (Head of Section, RnD) |
| Pending HoS Approval | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Registrar Verification | Forward | Pending Dean Approval | Hos, RnD (Head of Section, RnD) |
| Pending Registrar Verification | Reject | Rejected | Hos, RnD (Head of Section, RnD) |
| Pending Dean Approval | Approve | Approved | Dean, RnD |
| Pending Dean Approval | Reject | Rejected | Dean, RnD |

## Which forms use each state

- **Approved**: Acc Head to Head Fund Transfer, Advance Settlement, Cancellation Request, Direct Purchase, Disbursal of Consultancy, Disbursal of Honorarium, Fund Received, Indent Cum Sanction Sheet, Indent General Form, Leave Module, Loan Request, Miscellaneous Commit, Proforma_Invoice, Project Proposal, Project Registration, Project Staff Details, Project Staff Extension, Project Staff Resignation, Rate Contract, Recruitment Adhoc Contractual, Reimbursement, Selection Committee Report, TA DA Settlement, Temporary Advance, Top Up Fellowship, Travel, UC Request, proprietary_purchase, repair_replacement, standerdized_purchase
- **Approved-Appointment Order Generation**: Selection Committee Report
- **Draft**: Acc Head to Head Fund Transfer, Advance Settlement, Cancellation Request, Direct Purchase, Disbursal of Consultancy, Disbursal of Honorarium, Fund Received, Fund Sanction, Indent Cum Sanction Sheet, Indent General Form, Leave Module, Loan Request, Miscellaneous Commit, Proforma_Invoice, Project Proposal, Project Registration, Project Staff Details, Project Staff Extension, Project Staff Resignation, Rate Contract, Recruitment Adhoc Contractual, Reimbursement, Selection Committee Report, TA DA Settlement, Temporary Advance, Top Up Fellowship, Travel, UC Request, proprietary_purchase, repair_replacement, standerdized_purchase
- **Endorsement Approved**: Project Registration
- **Endorsement Draft**: Project Registration
- **Endorsement Pending at Dean**: Project Registration
- **Fund Received**: Fund Received
- **Needs Correction (IR)**: Advance Settlement, Fund Sanction, Project Registration, Reimbursement
- **Needs Correction (PE)**: Advance Settlement, Fund Sanction, Project Registration, Reimbursement
- **Needs Correction (PS)**: Advance Settlement, Fund Sanction, Project Registration, Reimbursement
- **PENDING_APPROVAL**: Fund Received
- **PO Adjustment**: Direct Purchase
- **PO Delivered**: Indent Cum Sanction Sheet
- **PO Generated**: Indent Cum Sanction Sheet
- **POGenerated**: Direct Purchase
- **PendIng Fund Submission**: Fund Sanction
- **Pending @ Staff (Deposit Loan)**: Loan Request
- **Pending @Academics**: Top Up Fellowship
- **Pending Applicant Acknowledgment**: Temporary Advance
- **Pending Associate Dean**: Direct Purchase, Indent Cum Sanction Sheet, Loan Request, Rate Contract, Recruitment Adhoc Contractual, Selection Committee Report, TA DA Settlement, Temporary Advance, Travel, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending Associate Dean Approval**: Leave Module, Project Staff Details, Project Staff Extension, Top Up Fellowship
- **Pending Dean Approval**: Acc Head to Head Fund Transfer, Cancellation Request, Direct Purchase, Disbursal of Consultancy, Disbursal of Honorarium, Fund Sanction, Indent Cum Sanction Sheet, Indent General Form, Loan Request, Miscellaneous Commit, Project Proposal, Project Registration, Project Staff Details, Project Staff Resignation, Rate Contract, Recruitment Adhoc Contractual, Selection Committee Report, TA DA Settlement, Temporary Advance, Top Up Fellowship, Travel, UC Request, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending Director Approval**: Direct Purchase, Disbursal of Honorarium, Indent Cum Sanction Sheet, Indent General Form, Selection Committee Report, Travel, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending Head Approval**: Cancellation Request, Direct Purchase, Indent Cum Sanction Sheet, Project Registration, Rate Contract, Recruitment Adhoc Contractual, Top Up Fellowship, Travel
- **Pending HoD Approval**: proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending HoS Approval**: Acc Head to Head Fund Transfer, Cancellation Request, Direct Purchase, Disbursal of Consultancy, Disbursal of Honorarium, Fund Received, Fund Sanction, Indent Cum Sanction Sheet, Indent General Form, Leave Module, Loan Request, Miscellaneous Commit, Proforma_Invoice, Project Registration, Project Staff Details, Project Staff Extension, Project Staff Resignation, Rate Contract, Recruitment Adhoc Contractual, Selection Committee Report, TA DA Settlement, Temporary Advance, Top Up Fellowship, Travel, UC Request, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending Mentor Approval**: Advance Settlement, Cancellation Request, Direct Purchase, Indent Cum Sanction Sheet, Leave Module, Project Registration, Rate Contract, Reimbursement, Temporary Advance, Travel, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending Misc. Staff Approval**: Fund Received
- **Pending Misc. Staff Approval(Deposit Slip Pending)**: Fund Received
- **Pending Other PI**: Cancellation Request, Direct Purchase, Indent Cum Sanction Sheet, Rate Contract, Travel, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending PI Approval**: Advance Settlement, Direct Purchase, Disbursal of Consultancy, Disbursal of Honorarium, Indent Cum Sanction Sheet, Leave Module, Loan Request, Project Registration, Project Staff Extension, Project Staff Resignation, Rate Contract, Recruitment Adhoc Contractual, Reimbursement, TA DA Settlement, Temporary Advance, Top Up Fellowship, Travel, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending PI Verification**: UC Request
- **Pending PO Generation**: Indent Cum Sanction Sheet
- **Pending Reconciliation**: Fund Received
- **Pending Rectification**: Fund Received
- **Pending Registrar Verification**: UC Request
- **Pending Staff Approval**: Acc Head to Head Fund Transfer, Advance Settlement, Cancellation Request, Direct Purchase, Disbursal of Consultancy, Disbursal of Honorarium, Fund Sanction, Indent Cum Sanction Sheet, Indent General Form, Leave Module, Loan Request, Miscellaneous Commit, Project Registration, Project Staff Extension, Project Staff Resignation, Rate Contract, Recruitment Adhoc Contractual, Reimbursement, Selection Committee Report, TA DA Settlement, Temporary Advance, Top Up Fellowship, Travel, UC Request, proprietary_purchase, repair_replacement, standerdized_purchase
- **Pending Staff Processing**: Loan Settlement
- **Pending Staff Review**: UC Request
- **Pending Staff Verification**: Direct Purchase
- **Processed**: Loan Settlement
- **Put Back**: Indent Cum Sanction Sheet, Indent General Form, Loan Request, Project Proposal, Project Staff Details, Recruitment Adhoc Contractual
- **RDP-11 Generated**: Direct Purchase
- **RDP-11 Verified**: Direct Purchase
- **Rejected**: Acc Head to Head Fund Transfer, Advance Settlement, Cancellation Request, Direct Purchase, Disbursal of Consultancy, Disbursal of Honorarium, Fund Received, Fund Sanction, Indent Cum Sanction Sheet, Indent General Form, Leave Module, Loan Request, Loan Settlement, Miscellaneous Commit, Project Proposal, Project Registration, Project Staff Details, Project Staff Extension, Rate Contract, Recruitment Adhoc Contractual, Reimbursement, Selection Committee Report, TA DA Settlement, Temporary Advance, Top Up Fellowship, Travel, UC Request, proprietary_purchase, repair_replacement, standerdized_purchase
- **Sanction Approved**: Direct Purchase, Fund Sanction
- **Sanction Sheet Generated**: Direct Purchase
- **Sanction Sheet Printed**: Direct Purchase
- **needNeeds Correction (Head)**: Project Registration
