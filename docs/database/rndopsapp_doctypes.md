# RnD Ops app — DocTypes, purpose and fields

Generated from the live site. Table name = `tab<DocType>`. Descriptions come from `rndopsapp/table_descriptions.json` (edit there, then regenerate).

Total DocTypes: 177

## Index

- **Utility Assignment Item** — Child table of utility assignment items; the table does not exist in the database yet.
- **fundingagency_** — Funding agency master (id, name, contact, GSTIN, type, country) used by projects and deposit slips.
- **projectregistrationbasicdetails_** — Legacy project registration basic details from the old system; currently empty.
- **Academic Student Info** — Master list of IIT Guwahati students (roll no, email, department, hostel, category) used to look up students for fellowships and project staff.
- **Acc Head to Head Fund Transfer** — H2H: moves a project's remaining funds from one budget head to another (the way to fix a wrongly chosen head). Needs approval, is checked against the live ledger balance of the source head and the sanction of the receiving head, then published to the Accounts ledger. It does not re-tag transactions already booked.
- **AccountHeadPayment** — Ledger-side payment entries against a project's account head (commit id, payment date, amount, BMR), received back from the Accounts Portal.
- **Advance Settlement** — Application to settle a Temporary Advance by listing expenditures against it; links to the Temporary Advance and project.
- **AMC** — Annual Maintenance Contract record created from an Indent Cum Sanction Sheet; stores the PO reference and equipment covered.
- **amc_po_table** — Child table of AMC/PO line items (description, end-user and location, year, period, AMC amount).
- **Announcement Pragati** — Announcements shown to users in the portal, with start/end date and the roles allowed to see them.
- **Budget Head** — Master list of budget (account) heads that expenses, commits and sanctions are charged to.
- **Cancellation Request** — Request to cancel an already-approved application of any form; tracks requester, reason and its own approval path.
- **CL Date Row** — Child table of individual Casual Leave dates (full/half day) inside a Leave Module application.
- **Commit** — Child table with no fields of its own; a placeholder used inside other forms.
- **committee_members_VP** — Child table of purchase-committee members (webmail, name, designation) on a Vendor Payment.
- **Consultancy Invoice** — Records consultancy invoices and billing details raised against a fund-received entry.
- **D Consultancy Deposit Slip** — Deposit slip for consultancy money: client, funding agency, ECS bank details and how the amount is distributed to the department, PI and institute.
- **Delegation Audit Log** — Audit trail of actions performed by a delegate on behalf of a delegator, with application, project, status and any error.
- **Department_prornd** — Department/Centre/School master with its head and initials; used in forms, overhead (DPF) distribution and approval routing.
- **Deposit slip** — Deposit slip for money received against a Fund Received entry; records ECS dates and credit distribution.
- **Deposit Slip Credit Distribution** — Child table splitting a deposit slip amount among recipients, with % of overhead and amount.
- **Deposit Slip ECS Date** — Child table of the ECS (bank credit) dates on a deposit slip.
- **Deposit Slip Project Credit** — Child table crediting part of a deposit slip to specific projects.
- **Designation_prornd** — Designation master with designation type, used by recruitment, project registration and staff forms.
- **Details Of Honorarium** — Child table of honorarium payees (name, designation, work, period, bank account) on a Disbursement of Honorarium.
- **Direct Purchase** — Direct purchase application (items, vendor/committee, project, account head) with its approval workflow and dean/director limits.
- **Disbursal Detail** — Child table of payees and amounts (bank/PFMS account, amount to disburse) on a Disbursal of Consultancy.
- **Disbursal of Consultancy** — Application to disburse consultancy money to staff/students from a completed consultancy project.
- **Disbursal of Honorarium** — Application to pay honorarium to people for work done on a project; one row per payee in honorarium_table.
- **Disbursement of Honorarium** — Older honorarium disbursement form (details of honorarium child table, total amount); currently has no records.
- **dp_po** — Purchase order generated for an approved Direct Purchase, with its items.
- **dp_po_item** — Child table of purchase order line items (item, make, model, qty, price, discount, GST).
- **DPF Credit Distribution** — Child table giving each department's % and amount (DPF share) in a deposit slip distribution.
- **E Non Routine Deposit Slip** — Deposit slip for non-routine receipts: project, client, funding agency, ECS details and DPF/PDF credit distribution.
- **Email Manager** — Config choosing, per DocType and workflow status, whether to email the pending approver and which template to use.
- **Email Manager Status** — Child table mapping a workflow status to an email notification template.
- **Email Notification Template** — Email templates (name, category, content) used for pending-action and status emails.
- **Email OTP__** — One-time passwords sent to emails for the Universal Registration login, with expiry, purpose and verified flag.
- **Email Send Logs** — Log of workflow emails sent: source document, previous/new status, recipients, subject and task id.
- **Employee ID Card** — Application for an employee ID card (employee, project, blood group, photo details) with approval workflow.
- **EmployeeClass_prornd** — Employee class master (e.g. staff categories) and the workflow path each class follows.
- **Endorsement Data** — Endorsement records tied to a project reference number.
- **Expenditure Detail** — Child table of expense lines (date, vendor, particulars, amount, attachment) on an Advance Settlement.
- **Extension Of Tenure Of Appointment** — Older form to extend a staff member's appointment tenure; currently no records (see Project Staff Extension).
- **Fund Received** — Money received into a project (reference, amount, bank/scheme, GST); workflow publishes it to the ledger via Kafka and tracks ledger status.
- **Fund Sanction** — Sanction of funds for a project (sanction letter, total and year-wise budget by account head) with its workflow.
- **honorarium_table** — Child table of honorarium payees (name, employee id, designation, work, period, bank account).
- **ICSS Indent Cum Sanction Sheet Item** — Child table of items requested (name, qty, estimated rate, discount, GST, amount) on purchase-type forms.
- **ICSS Standardized Reason Item** — Child table of reasons for a standardized purchase; currently empty.
- **ICSS_PO** — Purchase order created from an Indent Cum Sanction Sheet (PO number/date, GST, AMC PO table).
- **IGF Purchase Committee Detail** — Child table of purchase committee members on an Indent General Form.
- **IGF Purchase Item Detail** — Child table of items to buy on an Indent General Form (qty, rate, justification).
- **IGF Vendor Detail** — Child table of vendors (name, address, contact, email) on an Indent General Form.
- **IISI handle research Projects** — Marks projects handled by IISI HR staff so they are highlighted with a colour in listings.
- **Indent Cum Sanction Sheet** — ICSS: the indent and sanction request for a purchase against a project; the parent for AMC, rate contract, proprietary, standardized and repair/replacement purchases.
- **Indent General Form** — General purchase indent (items, committee, vendors, project/account head) with its approval workflow.
- **Institution Details** — Child table of institutions/employers (name, designation, department, address) on a Universal Registration.
- **invoice_number** — Child table holding invoice numbers on a Consultancy Invoice.
- **IPR Invention Disclosure** — Invention disclosure form for IPR: inventors, funding source, agreements; currently no records.
- **ipr_student_coinventor_details** — Child table of student co-inventors on an IPR disclosure.
- **Items to be purchased** — Child table of items (name, description, justification, qty, estimated rate and amount) on a Direct Purchase.
- **Kafka Commit Staging** — Commit/payment events held before publishing: stored with a payload JSON and a status (PENDING_APPROVAL, PUBLISHED, FAILED, CANCELLED); published when the application reaches its trigger state.
- **Kafka Consumer Data Log** — Copy of every Kafka message the app consumed (topic, event type, status, handler, offset) for tracing.
- **Kafka Event DLQ Log** — Messages from dead-letter topics that failed processing, with the previous workflow state and whether the document was reverted.
- **Kafka Payment DLQ Log** — Payment messages that failed in the consumers (error type/message, account head, project, DLQ topic).
- **Kafka Publish Data Log** — Copy of every message the app published to Kafka (topic, event type, key, attempts, status).
- **Kafka Publish State Log** — Per-document log of the workflow state that triggered a Kafka publish and its result.
- **Leave Data** — Per-employee leave balances (EL, CL) and class.
- **Leave Module** — Leave application (casual/earned) by project staff with dates, approvers and a workflow.
- **Ledger Note** — Free-text notes attached to a ledger transaction of a project.
- **Loan Amount Accounthead Breakup** — Child table splitting a loan request amount by account head.
- **Loan Request** — Request to take a loan between projects/funds; goes through the loan workflow with account head breakup.
- **Loan Settlement** — Settlement (repayment) of a Loan Request: type, amount, date and breakup by account head.
- **Loan Settlement Budget Breakup** — Child table with loan and return amount per account head on a Loan Settlement.
- **Local Supplier Detail** — Child table of local suppliers (name, address, discount, contact) under a Principal Supplier.
- **loginuser_** — Legacy login/user master (employee id, email, username, class) from the old system.
- **manish** — Test DocType with a single field; no business meaning.
- **Miscellaneous Commit** — Commit or De-Commit of funds against a project account head outside other forms (also used as funding source for salary); stages a Kafka commit at Submit.
- **Module Registry** — Registry of pages and the DocTypes grouped under them for the portal navigation.
- **Module Registry Item** — Child table of a Module Registry: DocType name and visibility.
- **myProjects** — List of a PI's projects (title, id, status, proposal, department).
- **NIQ** — Direct purchase notice/quotation record linked to a project and Direct Purchase reference.
- **Other Event Deposit Slip** — Deposit slip for receipts from other events (organizer, client, GSTIN, ECS, amount with GST).
- **P_11 Form** — P-11 purchase form recording quotations and recommended vendor with item table and totals.
- **p_11_item_table** — Child table of P-11/sanction items (item, make, model, qty, rate, discount, GST, total).
- **Particulars of Items Reimbursement** — Child table of bills (date, vendor, particulars, amount, upload) on a Reimbursement.
- **Particulars of Items VP** — Child table of bills on a Vendor Payment; currently empty.
- **payments** — Payment records by project and application type with BMR number and fund-availability check; currently empty.
- **PDF Credit Distribution** — Child table giving each PDF (post-doc/fellow) PI's % and amount in a deposit slip distribution.
- **Pending Action Email Settings** — Single settings doc: kill switch, dry-run mode and rate limits for pending-action email notifications.
- **Personal Experience__** — Child table of work experience entries on a Universal Registration.
- **Personal Qualification__** — Child table of education qualifications on a Universal Registration.
- **Po Commit Adjustment** — Adjusts commits on a purchase order (settlement accounts, ref details) when the PO total changes.
- **Principal Supplier** — Master of principal suppliers/agreements with their local suppliers.
- **Proforma_Invoice** — Proforma invoice for a project with approver details and PDF.
- **Project Account and Scheme Details** — Bank account/scheme details for a project (PFMS flag, account number, scheme).
- **Project Additional PI** — Child table of additional PIs on a project (email, name, department, contact).
- **Project Co-Investigator** — Child table of co-investigators on a project or proposal.
- **Project Extension** — Application to extend a project's end date.
- **Project Files** — Child table of files attached to a project registration.
- **Project Fund Transaction** — Child table of fund transactions (UTR/grant number, date, amount) on Fund Received/Sanction.
- **Project Number Generation** — Counter table used to generate the next project number by year, category and department.
- **Project Proposal** — Project proposal/endorsement form before registration, with PIs, budget and equipment.
- **Project Received Budget** — Child table of the amount received per account head on fund-received and deposit-slip forms.
- **Project Registration** — Master record of a research/consultancy project: PI, department, funding agency, sanctioned budget, status. Most other forms link to it by project number.
- **Project Sanction File** — Child table of sanction letter files on Fund Sanction.
- **Project Sanctioned Budget** — Child table giving the sanctioned budget per account head by year (1st to 6th year) and total.
- **Project Staff Details** — A project staff member (employee id, SCR id, PI, project) with joining workflow; tenure rows hold dates and salary.
- **Project Staff Extension** — Application to extend a project staff member's tenure.
- **Project Staff Resignation** — Resignation of a project staff member with date and reason; blocks further salary payments.
- **Project Staff Tenure Details** — Child table of tenure periods (joining, completion, basic salary, HRA, increments) of a Project Staff Details record.
- **Project Supporting Document** — Child table of supporting files with description and upload date.
- **Project Verification** — Verification record of an application against a project (who verified, status, remarks, IP).
- **project_fund_recive_details** — Empty child table placeholder for fund receive details.
- **project_registration_equipment_details** — Child table of equipment items (qty, unit cost) on a proposal or registration.
- **project_registration_manpower_details** — Child table of planned posts and salaries on a project registration.
- **project_sanction_details** — Older sanction details form (sanction letter number/date and year-wise budget); currently empty.
- **proposed budget breakup** — Child table of proposed budget by year; currently empty.
- **proprietary_purchase** — Proprietary-article purchase request from an ICSS with its items and workflow.
- **ProRnd Admin Access Log** — Security audit log of admin/login events (actor, event type, target user, IP). Very large.
- **ProRnd Workflow Settings** — Single settings doc with the Direct Purchase approval limits for Dean and Director.
- **Purchase Committee** — Child table of purchase-committee members (webmail, name, designation) on Direct Purchase.
- **Put Back Registry** — Record of each time an application was put back, with owner, who put it back and their roles.
- **Rate Contract** — Purchase against a rate contract with supplier, ICSS reference and item details.
- **Rate Contract Purchase Item Detail** — Child table of rate-contract items (catalogue number, rate, qty, discount, GST).
- **Recruitment Adhoc Contractual** — RAC: application to recruit adhoc/contractual project staff, with post details, selection committee and commit staging on approval.
- **Recruitment Advertisment** — Marks which RAC recruitments are published as advertisements.
- **Reimbursement** — Application to reimburse expenses incurred on a project, with bills in a child table.
- **repair_replacement** — Repair/replacement purchase request from an ICSS.
- **Research Consultancy Deposit Slip** — Deposit slip for research-consultancy receipts with credit distribution.
- **Research Deposit Slip** — Deposit slip for research project receipts, split among DPF/PDF recipients.
- **Role Delegation** — Delegation of roles from one user to another for a time window, with status and revocation.
- **Role Delegation Log** — Log of actions taken under a role delegation (endpoint, document, workflow action).
- **Role Delegation Role** — Child table of roles delegated.
- **Salary Draft** — Work-in-progress salary register of one month (one doc per YYYY-MM), saved before processing. Research and consultancy data are kept in separate JSON fields keyed by employee ID. Only stores the draft: it creates no payments, commits or Salary Staging.
- **Salary Staging** — Processed salary records of one month (doc name like 2026_november) waiting to be published to the Accounts Portal; each record in the salary_record JSON array is PENDING_PUBLISH or PUBLISHED. Created after the draft is processed, not by the draft.
- **sanction_sheet** — Sanction sheet for a purchase (file number, head of account, funds allocated, balance) with items.
- **sanction_sheet_details_of_purchase** — Details-of-purchase form linked to a sanction sheet; currently empty.
- **SCL Transaction Log** — Child table log of special casual leave credits and usage (date, type, days, reference).
- **Selection Candidate Details** — Selected candidates from a selection committee report (SCR id, candidate, post, selection status, waitlist number).
- **Selection Committee Report** — SCR: outcome of interviews for a recruitment, with project posts and selected candidates.
- **Settlement Accounts** — Child table of account heads and amounts for a PO commit adjustment.
- **special_leave_balance** — Per-employee special casual leave balance by year (credited, used, available).
- **Staff Activity Log** — One row per workflow action a staff user took on a form (user = full email ID such as mks@iitg.ac.in, doctype_name = form type, document_name, action = Submit/Approve/Forward/Reject, from_state, to_state, time in queue). Count rows or distinct document_name per user to see how many forms someone processed.
- **standerdized_purchase** — Standardized purchase request from an ICSS with its items.
- **T Testing Deposit Slip** — Testing/trial deposit slip with GST split.
- **TA DA Journey Particular** — Child table of journeys (stations, dates, mode, fare) on a TA/DA settlement.
- **TA DA Local Conveyance Particular** — Child table of local conveyance trips (date, from, to, km, fare).
- **TA DA Other Expense** — Child table of other travel expenses with proof.
- **TA DA Settlement** — Settlement of travel allowance/daily allowance against an approved Travel application.
- **TA DA Supporting Document** — Child table of supporting files for a TA/DA settlement.
- **Temporary Advance** — Application for a temporary cash advance against a project, to be settled by an Advance Settlement.
- **test read** — Scratch test DocType; ignore.
- **Top Up Fellowship** — Application for top-up fellowship for students under a project, with a student table.
- **Top Up Fellowship Student** — Child table of students (roll number, programme, period, hours/month) on a Top Up Fellowship.
- **Travel** — Travel application (project, account head, purpose, journey details) with its workflow.
- **UC Request** — Request for a Utilization Certificate for a project and funding agency.
- **Unified Project Post Details** — Child table of posts (designation, vacancies, pay, HRA, duration, qualification) on recruitment and selection reports.
- **Unified Selection Committee Member** — Child table of selection committee members on a recruitment.
- **Universal Address__** — Child table of addresses on a Universal Registration.
- **Universal Bank Details__** — Child table of bank accounts on a Universal Registration; sensitive.
- **Universal Documents__** — Child table of identity/other documents on a Universal Registration.
- **Universal Registration__** — Registration profile of an external user (person/organization) with address, qualifications and experience.
- **Universal User__** — Login identity for Universal Registration users (email, username, password hash); sensitive.
- **User Delegation** — Delegation of a user's approval work to another user, by scope (projects/applications) and validity dates.
- **Utility Access** — Child table of pages/utilities a user or class can access.
- **Utility Assignment** — Assigns utilities (pages) to a user, employee class, or role profile.
- **Vendor Payment** — Application to pay a vendor (bank details, bills, committee); currently empty.
- **Workflow Status Permission** — Config mapping workflow statuses to roles/users allowed to act.
- **Workflow Status Permission Item** — Child table of status, role, user and note rows for Workflow Status Permission.
- **addresses_** — Child table of address lines (street, city, state, country, postal code) used by the legacy staff/student master tables.
- **department_** — Legacy department master (id, name, initials) from the old registration system.
- **designation_** — Legacy designation master (id, name) from the old registration system.
- **projectstaffdetails_** — Legacy project staff personal details (name, contact, DOB) from the old system.
- **projectstaffjoiningdetails_** — Legacy project staff joining details (designation, dates, status); currently empty.
- **regularemployee_** — Legacy regular-employee master (id, name, designation, pay scale).
- **studentdetails_** — Legacy student details for project payments (PI, project, basic, HRA, hostel).

## Utility Assignment Item

Child table of utility assignment items; the table does not exist in the database yet.

- Table: `tabUtility Assignment Item`; module: assign_utilities_rndops ; child table

| Field | Label | Type | Options | Req |
|---|---|---|---|---|

## fundingagency_

Funding agency master (id, name, contact, GSTIN, type, country) used by projects and deposit slips.

- Table: `tabfundingagency_`; module: projectRegistration; rows at generation: 1707
- Links to: Country

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `funding_agency_id` | Funding Agency ID | Data |  |  |
| `funding_agency_name` | Funding Agency Name | Data |  | Y |
| `funding_agency_initials` | Initials | Data |  |  |
| `funding_agency_contact_no` | Contact Number | Data | Phone |  |
| `funding_agency_email` | Email | Data | Email |  |
| `funding_agency_website` | Website | Data |  |  |
| `origin_of_funding_agency` | Origin of Funding Agency | Select | , National, International |  |
| `gstin_of_funding_agency` | GSTIN of Funding Agency | Data |  |  |
| `funding_agency_type_1` | Type of Funding Agency | Select | , Government, Industry, Others |  |
| `specify_other_funding_agency_type` | Specify Other Funding Agency Type | Data |  |  |
| `ministry_funding_agency` | Ministry | Select | , Defence, Education, Water, Health, Others |  |
| `specify_other_ministry` | Specify Other Ministry | Data |  |  |
| `fundingagency_address` | Address | Long Text |  |  |
| `fundingagency_country` | Country | Link | Country |  |
| `fundingagency_state` | State | Data | , Andhra Pradesh  , Arunachal Pradesh  , Assam  , Bihar  , Chhattisgarh  , Goa   |  |
| `fundingagency_postalcode` | Postal Code | Data |  |  |
| `funding_agency_overhead` | Overhead Percentage % | Float |  |  |
| `funding_agency_bank_acc` | Bank Account | Data |  |  |
| `amended_from` | Amended From | Link | fundingagency_ |  |

## projectregistrationbasicdetails_

Legacy project registration basic details from the old system; currently empty.

- Table: `tabprojectregistrationbasicdetails_`; module: projectRegistration; rows at generation: 0
- Links to: fundingagency_, loginuser_

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_number` | Project Number | Data |  | Y |
| `ref_num` | Reference Number | Data |  | Y |
| `employee_id` | Employee ID | Link | loginuser_ |  |
| `initiated_employee_id` | Initiated By Employee ID | Link | loginuser_ |  |
| `name_of_registrant` | Registrant Name | Data |  |  |
| `project_registered_by` | Project Registered By | Data |  |  |
| `pi_webmail` | PI Webmail | Data | Email |  |
| `designation` | Designation | Data |  |  |
| `department_id` | Department ID | Int |  |  |
| `project_type` | Project Type | Data |  |  |
| `project_category` | Project Category | Data |  |  |
| `other_project_category_name` | Other Project Category | Data |  |  |
| `project_title` | Project Title | Text |  | Y |
| `project_objectives` | Project Objectives | Long Text |  |  |
| `project_deliverables` | Project Deliverables | Long Text |  |  |
| `project_executive_summery` | Executive Summary | Long Text |  |  |
| `pi_from_iitg` | PI from IITG | Check |  |  |
| `has_copi` | Has Co-PI | Check |  |  |
| `collaborating_institute` | Collaborating Institute | Data |  |  |
| `funding_agency_type` | Funding Agency Type | Data |  |  |
| `funding_agency` | Funding Agency | Link | fundingagency_ |  |
| `project_scheme` | Project Scheme | Data |  |  |
| `total_budget_amount` | Total Budget Amount | Float |  |  |
| `overhead_amount_percentage` | Overhead Percentage | Float |  |  |
| `overhead_amount` | Overhead Amount | Float |  |  |
| `budget_with_overhead_amount` | Budget with Overhead | Float |  |  |
| `gst` | GST | Float |  |  |
| `grand_total` | Grand Total | Float |  |  |
| `gstin_number` | GSTIN Number | Data |  |  |
| `space_required` | Space Required | Check |  |  |
| `duration_in_month` | Duration (Months) | Data |  |  |
| `duration_in_days` | Duration (Days) | Data |  |  |
| `project_implementation_location` | Implementation Location | Data |  |  |
| `clearance_required` | Clearance Required | Data |  |  |
| `clearance_ethics_committee` | Ethics Committee Clearance | Data |  |  |
| `international_travel` | International Travel Required | Check |  |  |

## Academic Student Info

Master list of IIT Guwahati students (roll no, email, department, hostel, category) used to look up students for fellowships and project staff.

- Table: `tabAcademic Student Info`; module: Rndopsapp; rows at generation: 17347

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `sname` | Student Name | Data |  | Y |
| `roll_no` | Roll No | Data |  | Y |
| `email_id` | Email Id | Data |  |  |
| `d_name` | Department Name | Data |  |  |
| `hostel_name` | Hostel Name | Data |  |  |
| `dob` | Date of Birth | Data |  |  |
| `sex` | Sex | Data |  |  |
| `category_id` | Category | Data |  |  |
| `mm` | MM (Admission Year Code) | Data |  |  |
| `nn` | NN (Programme Code) | Data |  |  |
| `oo` | OO (Frappe Department Id) | Data |  |  |
| `ppp` | PPP (Serial No) | Data |  |  |
| `year_diff` | Year Difference (Current Year - MM) | Int |  |  |
| `status_toggle` | Toggle | Check |  |  |

## Acc Head to Head Fund Transfer

H2H: moves a project's remaining funds from one budget head to another (the way to fix a wrongly chosen head). Needs approval, is checked against the live ledger balance of the source head and the sanction of the receiving head, then published to the Accounts ledger. It does not re-tag transactions already booked.

- Table: `tabAcc Head to Head Fund Transfer`; module: Rndopsapp; rows at generation: 6
- Workflow: `h2h_workflow`
- Links to: Budget Head, Project Registration, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Acc Head to Head Fund Transfer |  |
| `h2h_app_webmail` | Applicant Webmail | Link | User | Y |
| `h2h_app_name` | Applicant Name | Data |  |  |
| `h2h_app_designation` | Designation | Data |  |  |
| `h2h_dept` | Department | Data |  |  |
| `h2h_app_category` | Applicant Category | Data |  |  |
| `h2h_proj_code` | Project Code | Link | Project Registration | Y |
| `h2h_proj_num` | Project Number | Data |  |  |
| `h2h_proj_title` | Project Title | Small Text |  |  |
| `h2h_pi_webmail` | PI Webmail | Link | User |  |
| `h2h_transfer_from` | Account Head to Transfer From | Link | Budget Head | Y |
| `h2h_transfer_to` | Account Head to Transfer To | Link | Budget Head | Y |
| `h2h_amount` | Amount to Transfer | Currency |  | Y |
| `h2h_amount_in_words` | Amount in Words | Data |  |  |
| `h2h_justification` | Justification for Transfer | Small Text |  | Y |
| `h2h_supporting_document` | Supporting Document | Attach |  |  |
| `h2h_remarks` | Remarks | Small Text |  |  |
| `workflow_state` | Workflow State | Data |  |  |

## AccountHeadPayment

Ledger-side payment entries against a project's account head (commit id, payment date, amount, BMR), received back from the Accounts Portal.

- Table: `tabAccountHeadPayment`; module: Rndopsapp; rows at generation: 1837
- Links to: Budget Head, Project Registration

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | AccountHeadPayment |  |
| `project_ref_number` | Project Ref Number | Link | Project Registration |  |
| `commit_id` | Commit Id | Data |  |  |
| `budget_head` | Account Head | Link | Budget Head |  |
| `payment_date` | Payment Date | Date |  |  |
| `payment_particular` | Payment Particular | Data |  |  |
| `payment_reference_details` | Payment Reference Details | Data |  |  |
| `payment_amount` | Payment Amount | Currency |  |  |
| `payment_bmr` | BMR | Data |  |  |
| `payment_status` | Payment Status | Select | PENDING, PAID, REJECTED, RECTIFICATION |  |
| `bank_transaction_number` | Bank Transaction Number | Data |  |  |
| `bank_transaction_date` | Bank Transaction Date | Data |  |  |
| `accounts_payment_id` | Accounts Payment Id | Data |  |  |
| `settlement_source` | Settlement Source | Select | , OVERHEAD, PROJECT |  |
| `settlement_remarks` | Settlement Remarks | Small Text |  |  |
| `commit_status` | Commit Status | Data |  |  |
| `total_paid_amount` | Total Paid Against Commit | Currency |  |  |
| `remaining_amount` | Remaining On Commit | Currency |  |  |

## Advance Settlement

Application to settle a Temporary Advance by listing expenditures against it; links to the Temporary Advance and project.

- Table: `tabAdvance Settlement`; module: Rndopsapp; rows at generation: 7
- Workflow: `Advance Settlement Workflow`
- Links to: Project Registration, Temporary Advance
- Child tables: expenditure_details → Expenditure Detail

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Advance Settlement |  |
| `workflow_state` | Workflow State | Data |  |  |
| `temporary_advance_application` | Temporary Advance Application | Link | Temporary Advance |  |
| `project_name` | Project Name | Link | Project Registration |  |
| `project_code` | Project Code | Data |  |  |
| `account_head` | Account Head | Data |  |  |
| `amount` | Amount | Currency |  |  |
| `date_and_time_of_advance` | Date and Time of Advance | Datetime |  |  |
| `bank_account_number` | Bank Account Number | Data |  |  |
| `bank_account_holders_name` | Bank Account Holder's Name | Data |  |  |
| `please_note` | Please Note | HTML | <div class="right_body" style="text-align: justify;height: 395px;">,     <p styl |  |
| `expenditure_details` | Expenditure Details | Table | Expenditure Detail |  |
| `total_amount` | Total Amount (Rs.) | Currency |  |  |
| `comment_if_any` | Comment, If any | Data |  |  |
| `declare_1` | I have enclosed  | Check |  |  |
| `declare_2` | I have mentioned  | Check |  |  |
| `declare_3` | I have certified  | Check |  |  |

## AMC

Annual Maintenance Contract record created from an Indent Cum Sanction Sheet; stores the PO reference and equipment covered.

- Table: `tabAMC`; module: Rndopsapp; rows at generation: 7
- Links to: Indent Cum Sanction Sheet, Project Registration

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | AMC |  |
| `indent_cum_sanction_sheet_id` | Indent Cum Sanction Sheet ID | Link | Indent Cum Sanction Sheet |  |
| `project_no` | Project Number | Data |  |  |
| `project_ref` | Project Reference | Link | Project Registration |  |
| `indent_type` | Indent Type | Data |  |  |
| `amc_po_number` | Original P.O. Number/ reference | Data |  |  |
| `amc_date` | Dated | Date |  |  |
| `basic_value_bv_of_the_po` | Basic Value (BV) of the PO | Currency |  |  |
| `sub_heading` |  | HTML | <p><b>Details of Equipments to be serviced:</b></p> |  |
| `amc_name_of_equipments` | Name of the Equipments | Data |  |  |
| `amc_model_no` | Model No./ Sl. No | Data |  |  |
| `amc_date_of_installation` | Date of Installation | Date |  |  |
| `amc_duration` | Duration of AMC (in No. of Years) | Data |  |  |
| `amc_value_type` | Value of the AMC is in | Select | Value, Percentage | Y |
| `amc_value_percentage` | AMC Value (%) | Percent |  |  |
| `amc_value` | Value of the AMC (Rs) | Currency |  |  |
| `amc_computed_value` | Value of the AMC (Computed) | Currency |  |  |
| `amc_other_charges` | Add: Other Charges (Rs) | Currency |  |  |
| `amc_gst` | Add: GST | Currency |  |  |
| `amc_grand_total` | Grand Total | Currency |  |  |
| `grand_total_in_words` |  | Data |  |  |
| `html_ugvp` |  | HTML | <p><b>For AMC from Service Provider</b></p> |  |
| `amc_proposal_no` | Proposal/Quotation No : | Data |  |  |
| `amc_quotation_dated` | Dated | Date |  |  |
| `amc_service_provider` | Name of Service Provider | Data |  |  |
| `amc_contact_service` | Contact Number of Service Provider | Data |  |  |
| `amc_email_service` | Email of Service Provider | Data |  |  |
| `amc_indenter_contact` | Indenter Contact Number (10 digits only) | Data |  |  |
| `term_of_payment` | Term of payment | Select | After Completion of Work, Advance |  |
| `amc_services` | Whether the services rendered during the previous year have been satisfactory or not | Small Text |  |  |
| `amc_sub_heading_2` |  | HTML | <p><b>File Upload Section</b></p> |  |
| `amc_upload_estimate` | Upload Estimate | Attach |  |  |
| `amc_proposal` | Upload Proposal | Attach |  |  |
| `amc_upload` | Upload Original Purchase Order | Attach |  |  |
| `amc_subheadin_3` |  | HTML | <p><b>Declaration</b></p> |  |
| `amc_declaration_1` | All prices/ amounts mentioned in the form are in India Rupee (INR). | Check |  |  |
| `workflow_state` | Workflow State | Data |  |  |

## amc_po_table

Child table of AMC/PO line items (description, end-user and location, year, period, AMC amount).

- Table: `tabamc_po_table`; module: Rndopsapp ; child table; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `sl_no` | SL No. | Data |  |  |
| `description_of_items` | Description of items | Long Text |  |  |
| `end_user` | End-user &amp; Location of the item at IIT Guwahati | Data |  |  |
| `year` | Year | Data |  |  |
| `amc_from` | From | Date |  |  |
| `amc_to` | To | Date |  |  |
| `amc_amount` | AMC Amount (in INR) | Currency |  |  |

## Announcement Pragati

Announcements shown to users in the portal, with start/end date and the roles allowed to see them.

- Table: `tabAnnouncement Pragati`; module: Rndopsapp; rows at generation: 1

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `title` | Title | Data |  | Y |
| `message` | Announcement Message | Text Editor |  | Y |
| `start_date` | Start Date | Datetime |  | Y |
| `end_date` | End Date | Datetime |  | Y |
| `disabled` | Disabled | Check |  |  |
| `visible_to_roles` | Visible To Roles | Table MultiSelect | Has Role |  |

## Budget Head

Master list of budget (account) heads that expenses, commits and sanctions are charged to.

- Table: `tabBudget Head`; module: Rndopsapp; rows at generation: 62

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `budget_head` | Budget Head | Data |  |  |
| `id` | id | Int |  |  |
| `specify_the_budget_head` | Specify the Budget Head | Data |  |  |

## Cancellation Request

Request to cancel an already-approved application of any form; tracks requester, reason and its own approval path.

- Table: `tabCancellation Request`; module: Rndopsapp; rows at generation: 87
- Workflow: `Cancellation Request Workflow`
- Links to: DocType, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `reference_doctype` | Reference DocType | Link | DocType | Y |
| `reference_name` | Reference Document | Dynamic Link | reference_doctype | Y |
| `reference_owner` | Original Applicant | Link | User |  |
| `request_date` | Request Date | Datetime |  |  |
| `requested_by` | Requested By | Link | User |  |
| `status` | Status | Select | , Pending, Approved, Rejected |  |
| `cancellation_reason` | Cancellation Reason | Small Text |  | Y |
| `stop_stage` | Final Approval Stage | Data |  |  |
| `stage_path` | Approval Path | Data |  |  |
| `source_workflow` | Source Workflow (legacy) | Data |  |  |
| `workflow_state` | Workflow State | Data |  |  |
| `reference_doctype_short` | Reference DocType Short | Data |  |  |
| `amended_from` | Amended From | Link | Cancellation Request |  |

## CL Date Row

Child table of individual Casual Leave dates (full/half day) inside a Leave Module application.

- Table: `tabCL Date Row`; module: Rndopsapp ; child table; rows at generation: 97

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `cl_date` | CL Date | Date |  | Y |
| `day_type` | Half/Full Day | Select | Full Day, Forenoon, Afternoon | Y |

## Commit

Child table with no fields of its own; a placeholder used inside other forms.

- Table: `tabCommit`; module: Rndopsapp ; child table; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|

## committee_members_VP

Child table of purchase-committee members (webmail, name, designation) on a Vendor Payment.

- Table: `tabcommittee_members_VP`; module: Rndopsapp ; child table; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `webmail_id` | Webmail Id | Data |  |  |
| `name1` | Name | Data |  |  |
| `designation` | Designation | Data |  |  |

## Consultancy Invoice

Records consultancy invoices and billing details raised against a fund-received entry.

- Table: `tabConsultancy Invoice`; module: Rndopsapp; rows at generation: 1
- Child tables: invoice_no → invoice_number

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_no` | Project Number | Data |  | Y |
| `fund_received_ref` | Fund Received Ref | Data |  | Y |
| `invoice_no` | Invoice Number | Table | invoice_number | Y |

## D Consultancy Deposit Slip

Deposit slip for consultancy money: client, funding agency, ECS bank details and how the amount is distributed to the department, PI and institute.

- Table: `tabD Consultancy Deposit Slip`; module: Rndopsapp; rows at generation: 25
- Links to: Budget Head, User, fundingagency_
- Child tables: ecs_dates → Deposit Slip ECS Date, dpf_credit_distributions → DPF Credit Distribution, fund_budget_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `consultancy_title` | Project Title | Text |  |  |
| `category_d` | Category | Data |  |  |
| `principal_consultant` | Principal Investigator/Consultant | Link | User |  |
| `client` | Client | Data |  |  |
| `funding_agency` | Funding Agency | Link | fundingagency_ |  |
| `gstin_of_funding_agency` | GSTIN of Funding Agency | Data |  |  |
| `iitg_invoice_no` | IITG Invoice No.	 | Data |  |  |
| `bank` | Bank Name | Data |  |  |
| `ecs_ac_no` | ECS A/C No. | Data |  |  |
| `ecs_dates` | ECS Dates | Table | Deposit Slip ECS Date |  |
| `amount_inclusive_of_gst` | Amount Inclusive of GST | Currency |  |  |
| `igst_18_on_consultancy` | IGST @18% on Consultancy Fee | Currency |  |  |
| `cgst_9_of_consultancy_fee` | CGST @9% of Consultancy Fee | Currency |  |  |
| `sgst_9_of_consultancy_fee` | SGST @9% of Consultancy Fee | Currency |  |  |
| `income_tax_tds` | Income Tax TDS | Currency |  |  |
| `amount_after_gst_tds` | GST TDS | Currency |  |  |
| `other_deductions` | Other Deductions | Currency |  |  |
| `ammount_actually_received_in_bank` | Ammount actually received in bank account | Currency |  |  |
| `total_cost_x` | Total Cost X | Currency |  |  |
| `consultancy_charge_y` | Consultancy Charge (Y) | Currency |  |  |
| `operational_charge_z` | Operational Charge (Z) | Currency |  |  |
| `overhead_from_y_amount` | Overhead from Y (10% * Y) Amount | Currency |  |  |
| `overhead_from_z_amount` | Overhead from Z (10% * Z) Amount | Currency |  |  |
| `total_overhead_amount` | Total Overhead ((10% * Y) + (10% * Z)) Amount | Currency |  |  |
| `institute_share_amount` | Institute Share (20% * Y) Amount | Currency |  |  |
| `total_overhead_institute_share` | Overhead + Institute Share | Currency |  |  |
| `idf_percentage` | (A) IDF % age (40%) | Float |  |  |
| `idf_amount` | IDF Amount | Currency |  |  |
| `dpf_credit_distributions` | (B) DPF Credit Distribution (50%) | Table | DPF Credit Distribution |  |
| `student_welfare_amount` | (C) Student welfare Amount (5%) | Currency |  |  |
| `staff_welfare_amount` | (D) Staff welfare Amount (5%) | Currency |  |  |
| `balance_consultancy_fee` | Balance Consultancy Fee | Currency |  |  |
| `balance_operation_charge` | Balance Operation Charge | Currency |  |  |
| `total_gst` | Total GST | Currency |  |  |
| `total_amount` | Total Amount | Currency |  |  |
| `fund_received_ref` | Fund Received Ref | Data |  |  |
| `overhead_source_head` | Overhead Source Head | Link | Budget Head |  |
| `gst_source_head` | GST Source Head | Link | Budget Head |  |
| `fund_budget_breakup` | Fund Budget Breakup | Table | Project Received Budget |  |

## Delegation Audit Log

Audit trail of actions performed by a delegate on behalf of a delegator, with application, project, status and any error.

- Table: `tabDelegation Audit Log`; module: Rndopsapp; rows at generation: 0
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `actual_user` | Actual User | Link | User |  |
| `delegator_user` | Delegator User | Data |  |  |
| `delegation` | Delegation | Data |  |  |
| `application_doctype` | Application Type | Data |  |  |
| `application_name` | Application | Data |  |  |
| `project_name` | Project | Data |  |  |
| `status` | Status | Select | Success, Failed |  |
| `error` | Error | Small Text |  |  |

## Department_prornd

Department/Centre/School master with its head and initials; used in forms, overhead (DPF) distribution and approval routing.

- Table: `tabDepartment_prornd`; module: Rndopsapp; rows at generation: 81
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `dept_id` | Department Id | Data |  | Y |
| `dept_name` | Department | Data |  | Y |
| `dept_head` | Department Head | Link | User |  |
| `dept_initials` | Initials | Data |  | Y |

## Deposit slip

Deposit slip for money received against a Fund Received entry; records ECS dates and credit distribution.

- Table: `tabDeposit slip`; module: Rndopsapp; rows at generation: 1
- Links to: Fund Received, Project Registration, User, fundingagency_
- Child tables: ecs_dates → Deposit Slip ECS Date

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Deposit slip |  |
| `category` | Category | Select | , Research, Research (Consultancy), D (Consultancy), E (Non Routine), T (Testing |  |
| `fund_received_ref` | Fund Received Reference | Link | Fund Received |  |
| `project_title` | Project Title | Link | Project Registration |  |
| `principal_investigator` | Principal Investigator | Link | User |  |
| `consultancy_event_title` | Consultancy / Event Title | Data |  |  |
| `principal_consultant_organizer` | Principal Consultant / Organizer | Link | User |  |
| `client` | Client | Data |  |  |
| `funding_agency` | Funding Agency | Link | fundingagency_ |  |
| `gstin_of_funding_agency` | GSTIN of Funding Agency | Data |  |  |
| `iitg_invoice_no` | IITG Invoice No. | Data |  |  |
| `bank` | Bank | Data |  |  |
| `amount_inclusive_of_gst` | Amount Inclusive of GST | Currency |  |  |
| `ecs_acc_no` | ECS A/C No.	 | Data |  |  |
| `ecs_dates` | ECS Dates | Table | Deposit Slip ECS Date |  |
| `igst_18` | IGST @18% | Currency |  |  |
| `cgst_9` | CGST @9% | Currency |  |  |
| `sgst_9` | SGST @9% | Currency |  |  |
| `overhead_amount` | Overhead Amount | Currency |  |  |
| `amount_after_gst_tds` | Amount Received after GST TDS @ 2% | Currency |  |  |
| `total_cost_x` | Total Cost X | Currency |  |  |
| `consultancy_charge_y` | Consultancy Charge (Y) | Currency |  |  |
| `operational_charge_z` | Operational Charge (Z) | Currency |  |  |
| `overhead_from_z_multiplier` | Overhead from Z Multiplier | Float |  |  |
| `total_overhead_y_multiplier` | Total Overhead Y Multiplier | Float |  |  |
| `total_overhead_z_multiplier` | Total Overhead Z Multiplier | Float |  |  |
| `institute_share_multiplier` | Institute Share Multiplier | Float |  |  |
| `overhead_from_z_label` | Overhead from Z Label | HTML |  |  |
| `overhead_from_z_amount` | Overhead from Z Amount | Currency |  |  |
| `total_overhead_label` | Total Overhead Label | HTML |  |  |
| `total_overhead_amount` | Total Overhead Amount | Currency |  |  |
| `institute_share_label` | Institute Share Label | HTML |  |  |
| `institute_share_amount` | Institute Share Amount | Currency |  |  |
| `total_overhead_institute_share` | Overhead + Institute Share | Currency |  |  |

## Deposit Slip Credit Distribution

Child table splitting a deposit slip amount among recipients, with % of overhead and amount.

- Table: `tabDeposit Slip Credit Distribution`; module: Rndopsapp ; child table; rows at generation: 1117

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `label` | Label  | Data |  |  |
| `recipient_name` | Recipient Name (for PDF) | Date | IDF (40%), DPF (50%), Student Welfate Fund (5%), Staff Welfare Fund (5%) |  |
| `percentage_of_overhead` | % of Overhead | Float |  |  |
| `amount` | Amount  | Currency |  |  |

## Deposit Slip ECS Date

Child table of the ECS (bank credit) dates on a deposit slip.

- Table: `tabDeposit Slip ECS Date`; module: Rndopsapp ; child table; rows at generation: 499

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `ecs_date` | ECS Date | Date |  |  |

## Deposit Slip Project Credit

Child table crediting part of a deposit slip to specific projects.

- Table: `tabDeposit Slip Project Credit`; module: Rndopsapp ; child table; rows at generation: 0
- Links to: Project Registration

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_number` | Project Number | Link | Project Registration |  |
| `amount` | Amount  | Currency |  |  |

## Designation_prornd

Designation master with designation type, used by recruitment, project registration and staff forms.

- Table: `tabDesignation_prornd`; module: Rndopsapp; rows at generation: 266

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `designation_prornd` | User_Designation | Data |  | Y |
| `designation_type` | Designation Type | Select | , Project Staff, Permanent Staff, Others |  |

## Details Of Honorarium

Child table of honorarium payees (name, designation, work, period, bank account) on a Disbursement of Honorarium.

- Table: `tabDetails Of Honorarium`; module: Rndopsapp ; child table; rows at generation: 0
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `username` | Username | Link | User |  |
| `fullname` | Full Name | Data |  |  |
| `designation` | Designation | Data |  |  |
| `department` | Department | Data |  |  |
| `employee_roll_number` | Employment ID / Roll No | Data |  |  |
| `nature_of_work` | Nature Of Work | Data |  |  |
| `from_date` | From Date | Date |  |  |
| `to_date` | To Date | Date |  |  |
| `bank_acc_number` | Bank Account Number | Data |  |  |
| `ifsc_code` | IFSC Code | Data |  |  |
| `amount` | Amount ( In Rupees ) | Currency |  |  |
| `authority_approval_consent` | Approval of the Competent Authority attached Yes/No | Select | , Yes, No |  |

## Direct Purchase

Direct purchase application (items, vendor/committee, project, account head) with its approval workflow and dean/director limits.

- Table: `tabDirect Purchase`; module: Rndopsapp; rows at generation: 226
- Workflow: `Direct_Purchase_Workflow`
- Links to: Budget Head, User, Workflow State
- Child tables: table_gdxp → Items to be purchased, table_teqd → Purchase Committee

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `register_for` | If you are doing this purchase for Self or other User | Select | , Self, Other |  |
| `dp_other_pi` | Is this purchase charged to another PI's project? | Select | , Self, Other |  |
| `dp_other_pi_id` | Other PI Webmail Id | Link | User |  |
| `project_no` | Project Number | Data |  |  |
| `applicant_name` | Applicant Name | Data |  |  |
| `applicant_department` | Applicant Department | Data |  |  |
| `applicant_designation` | Applicant Designation | Data |  |  |
| `applying_for_name` | Name | Data |  |  |
| `applying_for_department` | Department | Data |  |  |
| `applying_for_designation` | Designation | Data |  |  |
| `is_foreign` | Is it Foreign Purchase? | Select | , Yes, No | Y |
| `currency` | Quoted price in Currency | Select | , USD — United States Dollar, EUR — Euro, GBP — British Pound Sterling, INR — In |  |
| `account_head` | Account Head | Link | Budget Head | Y |
| `table_gdxp` | Details of Items to be purchased | Table | Items to be purchased | Y |
| `total_estimate` | Total Estimate | Data |  |  |
| `is_sanctioned` | Were the above items sanctioned by the Funding Agency? | Select | , Yes, No | Y |
| `table_teqd` | Purchase Committee | Table | Purchase Committee |  |
| `upload_detailed_specification` | Upload Technical Specification Only | Attach |  |  |
| `comments_if_any` | Comments (If Any) | Small Text |  |  |
| `dec_1` |  For non sanctioned item, the PI will be responsible for any financial obligations that may arise. | Check |  |  |
| `dec_2` |  All prices/ amounts mentioned in the form are in India Rupee (INR).  | Check |  |  |
| `amended_from` | Amended From | Link | Direct Purchase |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Disbursal Detail

Child table of payees and amounts (bank/PFMS account, amount to disburse) on a Disbursal of Consultancy.

- Table: `tabDisbursal Detail`; module: Rndopsapp ; child table; rows at generation: 63
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `web_mail_id` | Webmail id | Link | User |  |
| `name1` | Name as per in bank account | Data |  |  |
| `disbursal_employee_student` | Employee/Student | Select | Employee, Student |  |
| `designation` | Designation | Data | Designation_prornd |  |
| `emp_id` | Emp. No./Roll No | Data |  |  |
| `disbursal_pdf_no_or_bank_account_no` | PFMS/Account Number | Data | , PDF, Bank Account |  |
| `disbursal_amount` | Amount to be Disbursed (Rs.) | Currency |  |  |

## Disbursal of Consultancy

Application to disburse consultancy money to staff/students from a completed consultancy project.

- Table: `tabDisbursal of Consultancy`; module: Rndopsapp; rows at generation: 46
- Workflow: `Disbursal_Consultancy_Workflow_Through_Rest_API`
- Links to: User, Workflow State
- Child tables: details_of_disbursal → Disbursal Detail

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Disbursal of Consultancy |  |
| `webmail_id` | Webmail ID | Link | User |  |
| `pi_name` | PI Name | Data |  |  |
| `employee_id` | Employee ID | Data |  |  |
| `disbursal_project_number` | Project Number | Data | Select, PDF |  |
| `project_title` | Project Title | Long Text |  |  |
| `date_of_registration` | Date of Registration | Date |  |  |
| `date_of_completion` | Date of Completion | Date |  |  |
| `total_amount_received` | Total Amount Received | Currency |  |  |
| `current_balance` | Current Balance | Currency |  |  |
| `details_of_disbursal` | Details of Disbursal | Table | Disbursal Detail |  |
| `total_disbursal_amount` | Total Disbursal Amount | Currency |  |  |
| `idf` | IDF (40% of Inst. Share) | Currency |  |  |
| `dpf` | DPF (50% of Inst. Share) | Currency |  |  |
| `staff_welfare_fund` | Staff Welfare Fund (5%) | Currency |  |  |
| `student_welfare_fund` | Student Welfare Fund (5%) | Currency |  |  |
| `disbursal_note` |  | HTML | <span style="color: #006600;">,                                 (PDF No.: Profes |  |
| `please_attach_a_copy_of_completion_report` | Please Attach a Copy of Completion Report | Attach |  |  |
| `disbursal_additional_documents` | Additional Documents (Max 5 file can be uploaded) | Attach |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Disbursal of Honorarium

Application to pay honorarium to people for work done on a project; one row per payee in honorarium_table.

- Table: `tabDisbursal of Honorarium`; module: Rndopsapp; rows at generation: 101
- Workflow: `Disbursal_Honorarium_Workflow_Through_Rest_API`
- Links to: Budget Head, User, Workflow State
- Child tables: table_weoy → honorarium_table

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Data |  |  |
| `reference_application_number` | Reference Application Number | Data |  |  |
| `applying_for_self_or_other` | Applying for self or other | Select | Self, Other |  |
| `project_no` | Project Number | Data |  |  |
| `project_name` | Project Name | Long Text |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `webmail_id` | Webmail Id | Link | User |  |
| `name_of_applicant` | Name of Applicant | Data |  |  |
| `designation_of_applicant` | Designation of Applicant | Data |  |  |
| `applicant_department` | Department | Data |  |  |
| `webmail_id_for` | Webmail Id | Link | User |  |
| `name_of_applicant_for` | Name of Applicant | Data |  |  |
| `designation_of_applicant_for` | Designation of Applicant | Data |  |  |
| `department_for` | Department | Data |  |  |
| `account_head` | Account Head | Link | Budget Head |  |
| `table_weoy` | Details of Honorarium | Table | honorarium_table |  |
| `total_amount` | Total Amount | Currency |  |  |
| `send_to_director` | Send for Director Approval | Check |  |  |
| `director_signed_pdf` | Director Signed PDF | Data |  |  |
| `approval_comp_authority` | If Approval of competent authority attached for each beneficiary | Select | , Yes, No |  |
| `rules` |  | HTML | <span style="color: #006600;">,                                     1. For payme |  |
| `attached_approvals` | Please attach merged copy of all approvals | Attach |  | Y |
| `additional_documents` | Additional Documents | Attach |  |  |

## Disbursement of Honorarium

Older honorarium disbursement form (details of honorarium child table, total amount); currently has no records.

- Table: `tabDisbursement of Honorarium`; module: Rndopsapp; rows at generation: 0
- Links to: Budget Head, Project Registration, User
- Child tables: honorarium_details → Details Of Honorarium

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Disbursement of Honorarium |  |
| `webmail_id` | Webmail ID | Link | User |  |
| `pi_name` | PI Name | Data |  |  |
| `emp_id` | Employee ID | Data |  |  |
| `project_number` | Project Number | Link | Project Registration |  |
| `account_head` | Account Head | Link | Budget Head |  |
| `honorarium_details` | Details of Honorarium | Table | Details Of Honorarium |  |
| `total_disbursal_amount` | Total Amount ( In Rupees ) | Currency |  |  |
| `honorarium_declaration` |  | HTML | <span style="color: #006600;">,                                     1. For payme |  |
| `honorarium_attachments` | Please Attach merged Copy of All Approvals | Attach |  |  |

## dp_po

Purchase order generated for an approved Direct Purchase, with its items.

- Table: `tabdp_po`; module: Rndopsapp; rows at generation: 210
- Links to: Direct Purchase, sanction_sheet
- Child tables: items → dp_po_item

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `direct_purchase_ref` | Direct Purchase | Link | Direct Purchase |  |
| `sanction_sheet_ref` | Sanction Sheet | Link | sanction_sheet |  |
| `vendor_name_address` | Vendor Name / Address (TO:) | Small Text |  |  |
| `po_number` | P.O. Number | Data |  |  |
| `po_date` | P.O. Date | Date |  |  |
| `quotation_ref_no` | Quotation Reference No. | Data |  |  |
| `applicant` | Applicant | Data |  |  |
| `department` | Department | Data |  |  |
| `account_head` | Account Head | Data |  |  |
| `funding_agency` | Funding Agency | Data |  |  |
| `firm_name_address` | Firm(s) | Small Text |  |  |
| `project_no` | Project No. | Data |  |  |
| `file_no` | File No. | Data |  |  |
| `grand_total` | Grand Total | Currency |  |  |
| `items` | Items | Table | dp_po_item |  |
| `amount_in_words` | Grand Total Amount in Words | Data |  |  |
| `terms_and_conditions` | Terms & Conditions | HTML Editor |  |  |
| `signee_name` | Signee Name | Data |  |  |
| `signee_designation` | Signee Designation | Data |  |  |

## dp_po_item

Child table of purchase order line items (item, make, model, qty, price, discount, GST).

- Table: `tabdp_po_item`; module: Rndopsapp ; child table; rows at generation: 568

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `item_name` | Item | Data |  |  |
| `make` | Make | Data |  |  |
| `model` | Model | Data |  |  |
| `qty` | Qty | Float |  |  |
| `unit_price` | Unit Price | Currency |  |  |
| `discount` | Discount | Currency |  |  |
| `gst` | GST | Currency |  |  |
| `total` | Total | Currency |  |  |

## DPF Credit Distribution

Child table giving each department's % and amount (DPF share) in a deposit slip distribution.

- Table: `tabDPF Credit Distribution`; module: Rndopsapp ; child table; rows at generation: 163
- Links to: Department_prornd

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `select_dpf_dept_center_school` | Select (Department/Center/School) | Link | Department_prornd |  |
| `department_id` | Department Id | Data |  |  |
| `dpf_percentage` | DPF % age | Float |  |  |
| `dpf_amount` | DPF Amount | Currency |  |  |

## E Non Routine Deposit Slip

Deposit slip for non-routine receipts: project, client, funding agency, ECS details and DPF/PDF credit distribution.

- Table: `tabE Non Routine Deposit Slip`; module: Rndopsapp; rows at generation: 282
- Links to: Budget Head, Project Registration, User
- Child tables: ecs_dates → Deposit Slip ECS Date, credit_distribution → Deposit Slip Credit Distribution, additional_project_credits → Deposit Slip Project Credit, dpf_credit_distribution_50 → DPF Credit Distribution, fund_budget_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_title` | Project Title | Link | Project Registration |  |
| `principal_investigator` | Principal Investigator/Consultant | Link | User |  |
| `category_e` | Category | Data |  |  |
| `client` | Client | Data |  |  |
| `funding_agency` | Funding Agency | Data |  |  |
| `gstin_of_funding_agency` | GSTIN of Funding Agency | Data |  |  |
| `ecs_ac_no` | ECS A/C No. | Data |  |  |
| `ecs_dates` | ECS Dates | Table | Deposit Slip ECS Date |  |
| `bank` | Bank | Data |  |  |
| `amount_inclusive_of_gst` | Amount Inclusive of GST | Currency |  |  |
| `income_tax_tds` | Income Tax TDS | Currency |  |  |
| `gst_tds_2` | GST TDS @ 2% | Currency |  |  |
| `amount_actually_received` | Amount actually received in II&SI Bank A/c | Currency |  |  |
| `cgst_9` | CGST @9% | Currency |  |  |
| `sgst_9` | SGST @9% | Currency |  |  |
| `igst_18` | IGST @18% | Currency |  |  |
| `consultancy_fee_x` | Consultancy Fee X | Currency |  |  |
| `overhead_multiplier` | Overhead Multiplier | Float |  |  |
| `overhead_label` | Overhead Label | HTML |  |  |
| `overhead_amount` | Overhead Amount | Currency |  |  |
| `credit_distribution` | Credit as follows | Table | Deposit Slip Credit Distribution |  |
| `additional_project_credits` | Additional Credits | Table | Deposit Slip Project Credit |  |
| `dpf_credit_distribution_50` | DPF Credit Distribution (50%) | Table | DPF Credit Distribution |  |
| `total_gst` | Total GST | Currency |  |  |
| `total_budget` | Total Budget | Currency |  |  |
| `fund_received_ref` | Fund Received Ref | Data |  |  |
| `overhead_source_head` | Overhead Source Head | Link | Budget Head |  |
| `gst_source_head` | GST Source Head | Link | Budget Head |  |
| `fund_budget_breakup` | Fund Budget Breakup | Table | Project Received Budget |  |

## Email Manager

Config choosing, per DocType and workflow status, whether to email the pending approver and which template to use.

- Table: `tabEmail Manager`; module: Rndopsapp; rows at generation: 3
- Links to: DocType, Email Notification Template
- Child tables: doc_status → Email Manager Status

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `module` | Module (DocType) | Link | DocType | Y |
| `enabled` | Enabled | Check |  |  |
| `notify_pending_action` | Notify Pending Approver | Check |  |  |
| `template` | Default Email Template | Link | Email Notification Template |  |
| `doc_status` | Doc Status | Table | Email Manager Status |  |

## Email Manager Status

Child table mapping a workflow status to an email notification template.

- Table: `tabEmail Manager Status`; module: Rndopsapp ; child table; rows at generation: 3
- Links to: Email Notification Template

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `status` | Workflow Status | Select |  | Y |
| `template` | Email Template | Link | Email Notification Template |  |

## Email Notification Template

Email templates (name, category, content) used for pending-action and status emails.

- Table: `tabEmail Notification Template`; module: Rndopsapp; rows at generation: 43

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `template_name` | Template Name | Data |  | Y |
| `category` | Category | Data |  |  |
| `is_active` | Active | Check |  |  |
| `content` | Template Content | Code |  |  |

## Email OTP__

One-time passwords sent to emails for the Universal Registration login, with expiry, purpose and verified flag.

- Table: `tabEmail OTP__`; module: Rndopsapp; rows at generation: 40
- Links to: Universal User__

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `email_u_r` | Email Address | Data |  | Y |
| `universal_user_u_r` | Universal User | Link | Universal User__ |  |
| `otp_u_r` | OTP | Data |  |  |
| `otp_hash_u_r` | OTP Hash | Data |  |  |
| `purpose_u_r` | Purpose | Select | , Registration, Login, Password Reset |  |
| `expiry_time_u_r` | OTP Expiry Time | Datetime |  | Y |
| `last_sent_at_u_r` | Last Sent At | Datetime |  |  |
| `is_verified_u_r` | Is Verified | Check |  |  |
| `verified_at_u_r` | Verified At | Datetime |  |  |
| `is_expired_u_r` | Is Expired | Check |  |  |
| `otp_attempts_u_r` | OTP Attempts | Int |  |  |
| `resent_count_u_r` | Resent Count | Int |  |  |
| `naming_series` | Naming Series | Select | U_R_E_OTP.##### | Y |

## Email Send Logs

Log of workflow emails sent: source document, previous/new status, recipients, subject and task id.

- Table: `tabEmail Send Logs`; module: Rndopsapp; rows at generation: 537
- Links to: DocType, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `module` | Module (DocType) | Link | DocType |  |
| `reference_doctype` | Source DocType | Link | DocType |  |
| `reference_name` | Source Document | Dynamic Link | reference_doctype |  |
| `previous_status` | Previous Status | Data |  |  |
| `new_status` | New Status | Data |  |  |
| `recipients` | Recipient(s) | Small Text |  |  |
| `subject` | Subject | Data |  |  |
| `template_reference` | Email Template Reference | Data |  |  |
| `task_id` | RabbitMQ / Celery Task ID | Data |  |  |
| `attempt_number` | Attempt Number | Int |  |  |
| `retry_count` | Retry Count | Int |  |  |
| `notification_type` | Notification Type | Select | , Status Update, Pending Action, Returned |  |
| `recipient_user` | Recipient User | Link | User |  |
| `stage` | Stage | Data |  |  |
| `trigger_source` | Trigger Source | Select | , Workflow, Put Back, Admin Override, Direct Purchase Action |  |
| `event_key` | Event Key | Data |  |  |
| `remarks` | Remarks | Small Text |  |  |
| `status` | Status | Select | Pending, Retrying, Success, Failed, Skipped, Superseded |  |
| `final_result` | Final Result | Data |  |  |
| `error_message` | Error Message | Long Text |  |  |
| `sent_at` | Sent At | Datetime |  |  |
| `last_retry_at` | Last Retry At | Datetime |  |  |

## Employee ID Card

Application for an employee ID card (employee, project, blood group, photo details) with approval workflow.

- Table: `tabEmployee ID Card`; module: Rndopsapp; rows at generation: 78
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Data |  |  |
| `email__` | Email | Link | User |  |
| `username__` | Username | Data |  |  |
| `emp_id__` | Employee ID | Data |  | Y |
| `project_number__` | Project Number | Data |  | Y |
| `full_name__` | Full Name | Data |  | Y |
| `dob__` | Date of Birth | Date |  | Y |
| `blood_group__` | Blood Group | Select | , A+, A-, B+, B-, AB+, AB-, O+, O- | Y |
| `marital_status__` | Marital Status | Select | , Single, Married, Divorced, Widowed | Y |
| `spouse_name__` | Spouse Name | Data |  |  |
| `phone__` | Phone Number | Data |  | Y |
| `emergency_phone__` | Emergency Phone | Data |  | Y |
| `designation__` | Designation | Data |  | Y |
| `department_name__` | Department Name | Data |  | Y |
| `issue_date__` | Issue Date | Date |  | Y |
| `valid_upto__` | Valid Upto | Date |  | Y |
| `present_address__` | Present Address | Small Text |  | Y |
| `permanent_address__` | Permanent Address | Small Text |  | Y |
| `photo_path__` | Photo | Attach Image |  |  |
| `sign_path__` | Signature | Attach Image |  |  |
| `amended_from` | Amended From | Link | Employee ID Card |  |

## EmployeeClass_prornd

Employee class master (e.g. staff categories) and the workflow path each class follows.

- Table: `tabEmployeeClass_prornd`; module: Rndopsapp; rows at generation: 10

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `empclass_name` | Employee Class Name | Data |  |  |
| `workflow_path` | Workflow Path | Select | HoD Path, Senior Staff Path |  |

## Endorsement Data

Endorsement records tied to a project reference number.

- Table: `tabEndorsement Data`; module: Rndopsapp; rows at generation: 106

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Endorsement Data |  |
| `project_ref_num` | Project Ref Num | Data |  |  |
| `project_no` | Project Number | Data |  |  |
| `endorsement_html` | Endorsement | Long Text |  |  |

## Expenditure Detail

Child table of expense lines (date, vendor, particulars, amount, attachment) on an Advance Settlement.

- Table: `tabExpenditure Detail`; module: Rndopsapp ; child table; rows at generation: 26

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `expenditure_date` | Date | Date |  |  |
| `vendors_name` | Vendors Name | Data |  |  |
| `particulars` | Particulars | Data |  |  |
| `amount_in_rs` | Amount (Rs.) | Currency |  |  |
| `attachments_optional` | Attachments (Optional) | Attach |  |  |

## Extension Of Tenure Of Appointment

Older form to extend a staff member's appointment tenure; currently no records (see Project Staff Extension).

- Table: `tabExtension Of Tenure Of Appointment`; module: Rndopsapp; rows at generation: 0
- Links to: Department_prornd

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Extension Of Tenure Of Appointment |  |
| `project_title` | Project name | Small Text |  |  |
| `project_number` | Project No.  | Data |  |  |
| `completion_date` | Date of Completion Of Project  | Date |  |  |
| `ps_name` | Name  | Small Text |  |  |
| `emp_id` | Employee ID  | Small Text |  |  |
| `ps_designation` | Designation  | Small Text |  |  |
| `department` | Please Select your Department | Link | Department_prornd |  |
| `doj` | Initial Date of Joining  | Small Text |  |  |
| `expiry_date` | Date of Expiry of Tenure | Small Text |  |  |
| `last_ext_date` | Date of Last Extension Applied | Small Text |  |  |
| `no_of_months_worked` | No. of month worked | Small Text |  |  |
| `ext_sought` | Period Of Extension Sought (Month)  | Int |  |  |
| `basic_pay` | Current Basic pay | Int |  |  |

## Fund Received

Money received into a project (reference, amount, bank/scheme, GST); workflow publishes it to the ledger via Kafka and tracks ledger status.

- Table: `tabFund Received`; module: Rndopsapp; rows at generation: 564
- Workflow: `fund_received_with_kafka`
- Links to: Project Registration, Workflow State
- Child tables: fund_transactions → Project Fund Transaction, received_amt_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `ledger_status` | Ledger Status | Data |  |  |
| `amended_from` | Amended From | Link | Fund Received |  |
| `prjreg_title` | Project Title | Link | Project Registration | Y |
| `fund_received_ref_number` | Fund Received Ref No. | Data |  |  |
| `sanction_ref_no` | Sanction Ref No. | Data |  |  |
| `fund_received_amt` | Fund Received Amount | Currency |  | Y |
| `bank_account` | Bank Account Number / Scheme - (Name / Number) | Data |  | Y |
| `gst_invoice_issued` | Is GST Invoice Issued? | Select | , Yes, No |  |
| `invoice_no` | Invoice Number | Data |  |  |
| `document_upload` | Upload Supporting Document | Attach |  |  |
| `fund_transactions` | Sanction Transaction Details | Table | Project Fund Transaction |  |
| `received_amt_breakup` | Budget Breakup of the Received Amount | Table | Project Received Budget |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Fund Sanction

Sanction of funds for a project (sanction letter, total and year-wise budget by account head) with its workflow.

- Table: `tabFund Sanction`; module: Rndopsapp; rows at generation: 620
- Workflow: `fund_sanction_workflow`
- Links to: Project Registration, Workflow State
- Child tables: sanctioned_budget_breakup → Project Sanctioned Budget, sanction_related_files → Project Sanction File, fund_transactions → Project Fund Transaction, received_amount_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Fund Sanction |  |
| `project_proposal` | Project Registered | Link | Project Registration | Y |
| `refnum_prj_num` | Ref Number (Project Registration) | Data |  |  |
| `sanction_workflow_status` | Workflow Status | Data |  |  |
| `workflow_status` | workflow state | Data |  |  |
| `total_sanctioned_amount` | Total sanctioned Amount (₹) | Currency |  |  |
| `sanctioned_letter_no` | Sanctioned Letter No. | Data |  | Y |
| `sanctioned_letter_date` | Date of Sanctioned Letter | Date |  |  |
| `sanctioned_budget_breakup` | Total Budget Break-up | Table | Project Sanctioned Budget |  |
| `sanction_related_files` | Upload Sanction Related Files | Table | Project Sanction File |  |
| `have_fund_details` | Have You Received Fund?  | Select | Yes, No |  |
| `project_type_linked` | Project Type | Select |  |  |
| `is_gst_invoice_issued` | is GST Invoice Issued? | Select | , Yes, No |  |
| `invoice_details` | Invoice No : | Data |  |  |
| `amount_received` | Amount Received (₹) : | Currency |  |  |
| `fund_transactions` | Transactions Detail | Table | Project Fund Transaction |  |
| `iitg_bank_account_number` | IITG Bank Account Number where amount has been transfered : | Data |  |  |
| `received_amount_breakup` | Budget Breakup of the Received Amount  | Table | Project Received Budget |  |

## honorarium_table

Child table of honorarium payees (name, employee id, designation, work, period, bank account).

- Table: `tabhonorarium_table`; module: Rndopsapp ; child table; rows at generation: 285
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `web_mail_id` | Webmail Id | Link | User |  |
| `name1` | Name | Data |  |  |
| `emp_id` | Employee Id | Data |  |  |
| `designation` | Designation | Data |  |  |
| `department_section` | Department/ Section | Data |  |  |
| `nature_of_work` | Nature of Work | Data |  |  |
| `from` | From | Date |  |  |
| `to` | To | Date |  |  |
| `bank_account_number` | Bank account Number | Data |  |  |
| `ifsc_code` | IFSC Code | Data |  |  |
| `amount` | Amount (In Rs.) | Currency |  |  |

## ICSS Indent Cum Sanction Sheet Item

Child table of items requested (name, qty, estimated rate, discount, GST, amount) on purchase-type forms.

- Table: `tabICSS Indent Cum Sanction Sheet Item`; module: Rndopsapp ; child table; rows at generation: 62

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `icss_item_name` | Item Name | Data |  |  |
| `icss_item_description` | Item Description | Long Text |  |  |
| `icss_justification` | Justification | Small Text |  |  |
| `icss_qty` | Quantity | Float |  |  |
| `icss_rate` | Estimated Rate (₹/item) | Float |  |  |
| `icss_discount_percent` | Discount (%) | Float |  |  |
| `icss_gst_percent` | GST (%) | Float |  |  |
| `icss_amount` | Estimated Amount (₹) | Currency |  |  |

## ICSS Standardized Reason Item

Child table of reasons for a standardized purchase; currently empty.

- Table: `tabICSS Standardized Reason Item`; module: Rndopsapp ; child table; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `icss_reason` | Reason | Data | <style>,     .grid .grid-row-checkbox {,         display: none !important;,      |  |

## ICSS_PO

Purchase order created from an Indent Cum Sanction Sheet (PO number/date, GST, AMC PO table).

- Table: `tabICSS_PO`; module: Rndopsapp; rows at generation: 351
- Child tables: amc_po_table → amc_po_table

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_number` | Project Number | Data |  |  |
| `icss_number` | icss_number | Data |  |  |
| `indent_type` | Indent Type | Select | , Proprietary Purchase with Proprietary certificate from the OEM, Standerdised/  |  |
| `po_number` | PO Number | Data |  |  |
| `po_date` | PO Date | Date |  |  |
| `icss_po_form` | ICSS_PO_form | HTML Editor |  |  |
| `amc_po_table` | AMC PO Table | Table | amc_po_table |  |
| `add_of_gst_` | Add of GST % | Data |  |  |
| `gst_amount` | GST Amount | Data |  |  |
| `grand_total` | Grand Total | Data |  |  |

## IGF Purchase Committee Detail

Child table of purchase committee members on an Indent General Form.

- Table: `tabIGF Purchase Committee Detail`; module: Rndopsapp ; child table; rows at generation: 90

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `igf_webmail_id` | Webmail ID | Data | User |  |
| `igf_member_name` | Name | Data |  |  |
| `igf_designation` | Designation | Select | , PI, CO-IP, Member |  |

## IGF Purchase Item Detail

Child table of items to buy on an Indent General Form (qty, rate, justification).

- Table: `tabIGF Purchase Item Detail`; module: Rndopsapp ; child table; rows at generation: 29

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `igf_item_name` | Item Name | Data |  | Y |
| `igf_item_description` | Item Description | Small Text |  |  |
| `igf_justification` | Justification | Small Text |  |  |
| `igf_quantity` | Quantity | Int |  | Y |
| `igf_estimated_rate` | Estimated Rate (price / item in Rs.) | Currency |  |  |
| `igf_estimated_amount` | Estimated Amount (total price in Rs.) | Currency |  |  |

## IGF Vendor Detail

Child table of vendors (name, address, contact, email) on an Indent General Form.

- Table: `tabIGF Vendor Detail`; module: Rndopsapp ; child table; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `igf_vendor_name` | Vendor Name | Data |  | Y |
| `igf_address_line_1` | Address Line 1 | Data |  |  |
| `igf_address_line_2` | Address Line 2 | Data |  |  |
| `igf_address_line_3` | Address Line 3 | Data |  |  |
| `igf_contact_no` | Contact No. | Data |  |  |
| `igf_email_address` | E-mail Address | Data | Email |  |

## IISI handle research Projects

Marks projects handled by IISI HR staff so they are highlighted with a colour in listings.

- Table: `tabIISI handle research Projects`; module: Rndopsapp; rows at generation: 19
- Links to: Project Registration

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_number` | Project Number | Link | Project Registration |  |
| `old_project_no` | Old Project No. | Data |  |  |
| `whome_do_you_want_to_show_this` | Whom do you want to show this? | Select | IISI HR Staff, R&D HR Staff |  |
| `select_color_to_highlight` | Select Color to Highlight | Color |  |  |
| `project_category` | Project Category | Data |  |  |
| `title` | Title | Data |  |  |
| `description` | Description | Small Text |  |  |

## Indent Cum Sanction Sheet

ICSS: the indent and sanction request for a purchase against a project; the parent for AMC, rate contract, proprietary, standardized and repair/replacement purchases.

- Table: `tabIndent Cum Sanction Sheet`; module: Rndopsapp; rows at generation: 178
- Workflow: `indent_cum_sanction_sheet_workflow`
- Links to: Budget Head, Department_prornd, Project Registration, User, Workflow State

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Indent Cum Sanction Sheet |  |
| `self_other` | Applying for | Select | , Self, Other |  |
| `icss_applicant_webmail_id` | Webmail ID | Link | User | Y |
| `icss_applicant_name` | Applicant Name | Data | User | Y |
| `icss_applicant_department__centre__section` | Applicant Department / Centre / Section | Link | Department_prornd |  |
| `icss_applicant_designation` | Applicant Designation | Data |  |  |
| `icss_applying_for_mail` | Applying for Webmail ID | Link | User |  |
| `icss_applying_for_name` | Applying for Name | Link | User |  |
| `icss_applying_for_department_centre_section` | Appplying For Department / Centre / Section | Link | Department_prornd |  |
| `icss_applying_for_designation` | Applying For Designation | Data |  |  |
| `icss_other_pi` | Is this charged to another PI's project? | Select | , Self, Other |  |
| `icss_other_pi_id` | Other PI Webmail Id | Link | User |  |
| `project_ref` | Project Reference | Link | Project Registration |  |
| `project_no` | Project Number | Data |  |  |
| `icss_account_head` | Account Head | Link | Budget Head |  |
| `icss_other_account_head` | Other Account Head (Specify) | Data |  |  |
| `icss_indent_type` | Indent Type | Select | , Proprietary Purchase with Proprietary certificate from the OEM, Standerdised/  | Y |
| `sub_doctype_reference` | Sub DocType Reference | Data |  |  |
| `send_to_director` | Send for Director Approval | Check |  |  |
| `director_approval_required` | Director Approval Required | Check |  |  |
| `director_signed_pdf` | Director Signed PDF | Attach |  |  |
| `icss_signed_po_file` | Signed PO Attachment | Attach |  |  |

## Indent General Form

General purchase indent (items, committee, vendors, project/account head) with its approval workflow.

- Table: `tabIndent General Form`; module: Rndopsapp; rows at generation: 27
- Workflow: `Indent General Workflow`
- Links to: Budget Head, Department_prornd, Project Registration, User, Workflow State
- Child tables: igf_items → IGF Purchase Item Detail, igf_committee_members → IGF Purchase Committee Detail

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Indent General Form |  |
| `igf_webmail_id` | webmail_Id | Link | User |  |
| `igf_indenter` | Indenter | Data |  |  |
| `igf_indenter_designation` | Indenter Designation | Data |  |  |
| `igf_webmail_user_id` | Webmail User ID | Data |  |  |
| `igf_employee_code` | Employee Code | Data |  |  |
| `igf_other_pi` | Is this charged to another PI's project? | Select | , Self, Other |  |
| `igf_other_pi_id` | Other PI Webmail Id | Link | User |  |
| `igf_project_title` | Project Title | Link | Project Registration |  |
| `igf_project_code` | Project Code | Data |  |  |
| `igf_account_head` | Account Head | Link | Budget Head | Y |
| `igf_department_centre_section` | Department / Centre / Section | Link | Department_prornd |  |
| `igf_items` | Details of Items to be Purchased | Table | IGF Purchase Item Detail |  |
| `igf_total_estimate` | Total Estimate | Currency |  |  |
| `igf_sanctioned_by_agency` | Were the above items sanctioned by the Funding Agency? | Select | Yes, No |  |
| `igf_committee_members` | Purchase Committee | Table | IGF Purchase Committee Detail |  |
| `igf_committee_note` |  | HTML | <p style="font-size: 12px; color: #555; margin-top: 6px;">,   <b>*Note:</b>,   I |  |
| `igf_tender_type` | Tender Type | Select | , Limited Tender, Open Tender | Y |
| `igf_number_of_bids` | Number of Bids | Select | , Single Bid (combined technical and price bids), Double Bid (separate technical |  |
| `igf_upload_detailed_specification` | Upload Detailed Specification | Attach |  |  |
| `igf_upload_vendor_list` | Upload Vendor List | Attach |  |  |
| `igf_declaration_text` | For non sanctioned item, the PI will be responsible for any financial obligations that may arise. | Check | , , <p style="font-size: 13px;">,   All prices / amounts mentioned in the form a |  |
| `igf_decl_inr_confirmation` | All prices / amounts mentioned in the form are in Indian Rupee (INR). | Check |  |  |
| `send_to_director` | Send for Director Approval | Check |  |  |
| `director_signed_pdf` | Director Signed PDF | Data |  |  |

## Institution Details

Child table of institutions/employers (name, designation, department, address) on a Universal Registration.

- Table: `tabInstitution Details`; module: Rndopsapp ; child table; rows at generation: 51

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `institution_name_u_r` | Institution Name | Data |  |  |
| `designation_u_r` | Designation | Data |  |  |
| `department_u_r` | Department | Data |  |  |
| `address_institution_u_r` | Institution Address  | Data |  |  |
| `website_link_u_r` | Institution Website Link | Data |  |  |

## invoice_number

Child table holding invoice numbers on a Consultancy Invoice.

- Table: `tabinvoice_number`; module: Rndopsapp ; child table; rows at generation: 1

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `invoice_number` | invoice number | Data |  |  |

## IPR Invention Disclosure

Invention disclosure form for IPR: inventors, funding source, agreements; currently no records.

- Table: `tabIPR Invention Disclosure`; module: Rndopsapp; rows at generation: 0
- Child tables: coinventors_detail → Project Co-Investigator

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | IPR Invention Disclosure |  |
| `ipr_header` | INVENTION DISCLOSURE FORM | HTML | ,                     <p id="heading-panel"><b>The inventor is requested to fill |  |
| `ipr_date` | Date of Submission | Date | today |  |
| `title_of_project_invention` | Title of Project / Invention | Data |  |  |
| `note_for_coinventors` |  | HTML | <p>[Note: Please include the names of all co-inventors, Co-inventors include any |  |
| `coinventors_detail` | Name of the inventors including faculty, students and staff: | Table | Project Co-Investigator |  |
| `source_of_funding` | Source of Funding | Select | , Institute Funding, Industry Funded, Government Aided, Consultancy with Contrac |  |
| `other_source_of_funding` |  | Data |  |  |
| `is_work_bound` | Is the work bound by any agreement/contract/MOU? | Select | , Yes, No |  |
| `other_is_work_bound` |  | Data |  |  |

## ipr_student_coinventor_details

Child table of student co-inventors on an IPR disclosure.

- Table: `tabipr_student_coinventor_details`; module: Rndopsapp ; child table; rows at generation: 0
- Links to: Department_prornd

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `ipr_name` | Name | Data |  |  |
| `ipr_degree` | Degree registered for | Data |  |  |
| `ipr_department` | Department | Link | Department_prornd |  |
| `ipr_st_rollnumber` | Roll No | Data |  |  |
| `ipr_st_email` | Email | Data |  |  |
| `ipr_st_home_address` | Home Address | Small Text |  |  |

## Items to be purchased

Child table of items (name, description, justification, qty, estimated rate and amount) on a Direct Purchase.

- Table: `tabItems to be purchased`; module: Rndopsapp ; child table; rows at generation: 567

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `itemname` | Item Name | Data |  |  |
| `itemdesciption` | Item Description | Long Text |  |  |
| `justification` | Justification | Long Text |  |  |
| `quantity` | Quantity | Int |  |  |
| `estimatedprice` | Estimated Rate (price / item) | Currency |  |  |
| `estimated_amount_total_price_in_rs` | Estimated Amount (total price) | Currency |  |  |

## Kafka Commit Staging

Commit/payment events held before publishing: stored with a payload JSON and a status (PENDING_APPROVAL, PUBLISHED, FAILED, CANCELLED); published when the application reaches its trigger state.

- Table: `tabKafka Commit Staging`; module: Rndopsapp; rows at generation: 1897

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `reference_doctype` | Reference DocType | Data |  | Y |
| `reference_name` | Reference Name | Data |  | Y |
| `status` | Status | Select | PENDING_APPROVAL, PUBLISHED, FAILED | Y |
| `payload` | Payload (JSON) | Code | JSON | Y |
| `error_message` | Error Message | Small Text |  |  |

## Kafka Consumer Data Log

Copy of every Kafka message the app consumed (topic, event type, status, handler, offset) for tracing.

- Table: `tabKafka Consumer Data Log`; module: Rndopsapp; rows at generation: 276

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_number` | Project Number | Data |  |  |
| `topic` | Topic | Data |  |  |
| `event_type` | Event Type | Data |  |  |
| `status` | Status | Select | SUCCESS, FAILED, SKIPPED |  |
| `reference_name` | Reference Name | Data |  |  |
| `handler` | Handler | Data |  |  |
| `is_dlq` | From DLQ Topic | Check |  |  |
| `partition` | Partition | Int |  |  |
| `offset` | Offset | Data |  |  |
| `duration_ms` | Processing Time (ms) | Int |  |  |
| `error_type` | Error Type | Data |  |  |
| `failure_reason` | Failure / Skip Reason | Small Text |  |  |
| `processing_log` | Processing Log | Code |  |  |
| `payload` | Payload | Code | JSON |  |

## Kafka Event DLQ Log

Messages from dead-letter topics that failed processing, with the previous workflow state and whether the document was reverted.

- Table: `tabKafka Event DLQ Log`; module: Rndopsapp; rows at generation: 143

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `source_topic` | Source Topic (DLQ) | Data |  |  |
| `event_type` | Event Type | Data |  |  |
| `reference_doctype` | Reference DocType | Data |  |  |
| `reference_name` | Reference Name | Data |  |  |
| `project_number` | Project Number | Data |  |  |
| `previous_workflow_state` | Previous Workflow State | Data |  |  |
| `reverted` | Reverted | Check |  |  |
| `raw_payload` | Raw Payload (JSON) | Code | JSON |  |

## Kafka Payment DLQ Log

Payment messages that failed in the consumers (error type/message, account head, project, DLQ topic).

- Table: `tabKafka Payment DLQ Log`; module: Rndopsapp; rows at generation: 916

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_number` | Project Number | Data |  |  |
| `account_head_id` | Account Head ID | Int |  |  |
| `error_type` | Error Type | Data |  |  |
| `error_message` | Error Message | Small Text |  |  |
| `reference_doctype` | Reference DocType | Data |  |  |
| `reference_name` | Reference Name | Data |  |  |
| `consumer_name` | Consumer | Data |  |  |
| `original_topic` | Original Topic | Data |  |  |
| `dlq_topic` | DLQ Topic | Data |  |  |
| `identifier_raw` | Identifier (raw) | Data |  |  |
| `failed_at` | Failed At | Data |  |  |
| `raw_payload` | Raw Payload (JSON) | Code | JSON |  |

## Kafka Publish Data Log

Copy of every message the app published to Kafka (topic, event type, key, attempts, status).

- Table: `tabKafka Publish Data Log`; module: Rndopsapp; rows at generation: 1148

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_number` | Project Number | Data |  |  |
| `topic` | Topic | Data |  |  |
| `event_type` | Event Type | Data |  |  |
| `status` | Status | Select | SUCCESS, FAILED |  |
| `reference_name` | Reference Name | Data |  |  |
| `kafka_key` | Kafka Key | Data |  |  |
| `source` | Source | Data |  |  |
| `attempts` | Attempts | Int |  |  |
| `partition` | Partition | Int |  |  |
| `offset` | Offset | Data |  |  |
| `sent_to_dlq` | Sent to DLQ | Check |  |  |
| `error_message` | Error Message | Small Text |  |  |
| `payload` | Payload | Code | JSON |  |

## Kafka Publish State Log

Per-document log of the workflow state that triggered a Kafka publish and its result.

- Table: `tabKafka Publish State Log`; module: Rndopsapp; rows at generation: 702

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `reference_doctype` | Reference DocType | Data |  | Y |
| `reference_name` | Reference Name | Data |  | Y |
| `topic` | Topic | Data |  | Y |
| `status` | Status | Select | PUBLISHED, DLQ_REVERTED | Y |
| `previous_workflow_state` | Previous Workflow State | Data |  |  |
| `published_state` | Published State | Data |  |  |
| `error_message` | Error Message | Small Text |  |  |

## Leave Data

Per-employee leave balances (EL, CL) and class.

- Table: `tabLeave Data`; module: Rndopsapp; rows at generation: 699

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `emp_username` | Employee Username | Data |  |  |
| `emp_id` | Employee ID | Data |  | Y |
| `emp_class` | Employee Class | Data |  |  |
| `department` | Department | Data |  |  |
| `el` | EL | Float |  |  |
| `cl` | CL | Float |  |  |

## Leave Module

Leave application (casual/earned) by project staff with dates, approvers and a workflow.

- Table: `tabLeave Module`; module: Rndopsapp; rows at generation: 185
- Workflow: `leave_module_workflow`
- Links to: User, Workflow State
- Child tables: cl_dates_table → CL Date Row

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `email` | Email | Link | User |  |
| `username` | Username | Data |  |  |
| `employee_name` | Staff Name | Data |  |  |
| `employee_id` | Employee Number | Data |  |  |
| `pi` | PI | Data |  |  |
| `pi_name` | PI Name | Data |  |  |
| `project_no` | Project Number | Data |  |  |
| `project_title` | Project Name | Small Text |  |  |
| `project_type` | Project Type | Data |  |  |
| `leave_type` | Nature of Leave | Select | , CL, EL, On Duty Leave | Y |
| `no_of_days` | No. of Days | Float |  |  |
| `cl_dates_table` | Select CL Dates | Table | CL Date Row |  |
| `from_date` | From Date | Date |  |  |
| `to_date` | To Date | Date |  |  |
| `station_leave_permission` | Station Leave Required? | Select | Not Required, Required |  |
| `sl_from_date` | Station Leave From | Date |  |  |
| `sl_to_date` | Station Leave To | Date |  |  |
| `reason_for_leave` | Reason For Leave | Small Text |  | Y |
| `address_on_leave` | Address On Leave | Small Text |  | Y |
| `contact_number` | Contact Number | Data |  | Y |
| `additional_remarks` | Additional Remarks, if any | Small Text |  |  |
| `onduty_leave_docs` | Upload Document | Attach |  |  |
| `amended_from` | Amended From | Link | Leave Module |  |

## Ledger Note

Free-text notes attached to a ledger transaction of a project.

- Table: `tabLedger Note`; module: Rndopsapp; rows at generation: 5
- Links to: Project Registration

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_no` | Project No | Link | Project Registration | Y |
| `transaction_id` | Transaction ID | Data |  |  |
| `reference_summary` | Reference Summary | Small Text |  |  |
| `content` | Content | Text Editor |  |  |

## Loan Amount Accounthead Breakup

Child table splitting a loan request amount by account head.

- Table: `tabLoan Amount Accounthead Breakup`; module: Rndopsapp ; child table; rows at generation: 19
- Links to: Budget Head

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `budget_head` | Account Head | Link | Budget Head |  |
| `account_head_amount` | Amount | Currency |  |  |

## Loan Request

Request to take a loan between projects/funds; goes through the loan workflow with account head breakup.

- Table: `tabLoan Request`; module: Rndopsapp; rows at generation: 15
- Workflow: `loan_workflow_without_copi`
- Links to: Project Registration, User, Workflow State
- Child tables: account_head_fund_breakup → Loan Amount Accounthead Breakup

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Loan Request |  |
| `self_other` | Applying for self or other? | Select | , Self, Other |  |
| `loan_for_webmail_id` | PI Webmail Id | Link | User |  |
| `loan_for_name` | Name | Data |  |  |
| `loan_for_department` | Department | Data |  |  |
| `loan_for_designation` | Designation | Data |  |  |
| `applicant_webmail` | Webmail Id | Link | User |  |
| `applicant_department` | Department | Data |  |  |
| `applicant_designation` | Designation | Data |  |  |
| `project_name` | Project Title | Link | Project Registration |  |
| `project_number` | Project Number | Data | Project Registration |  |
| `loan_account_type` | Loan From account Type | Select | , IDF (Institute Development Fund), PDF (Personal Development Fund), DPF (Depart |  |
| `account_head_fund_breakup` | Fund Breakup | Table | Loan Amount Accounthead Breakup |  |
| `loan_amount` | Total Loan Amount | Currency |  |  |
| `comments_if_any` | Comments, If Any | Long Text |  |  |
| `agreement_no_1` | I Agree to repay the loan upon receipt and realization of the said project funds in the R&D Section. | Check |  |  |
| `agreement_no_2` | In case of non-receipt of funds by the end of the current financial year, I authorize recovery from any dues payable to me by the institute. | Check |  |  |
| `witness_attachment` | If the Project Has CO-PI then Upload Co-PI's Witnesses (Witnesses  can be email attachment or Form No RD-M14 hardcopy signed attachment)   | Attach |  |  |
| `project_copi` | Does this Project Has Co-PI? | Select | , Yes, No |  |
| `additional_attachment` | Add Attachment , if Any | Attach |  |  |
| `bmr` | BMR | Data |  |  |
| `bmr_date` | BMR Date | Date |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Loan Settlement

Settlement (repayment) of a Loan Request: type, amount, date and breakup by account head.

- Table: `tabLoan Settlement`; module: Rndopsapp; rows at generation: 27
- Workflow: `loan_settlement_workflow`
- Links to: Fund Received, Loan Request, Project Registration, User
- Child tables: budget_breakup → Loan Settlement Budget Breakup

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `loan_reference` | Loan Request | Link | Loan Request | Y |
| `ledger_loan_number` | Ledger Loan Number | Int |  | Y |
| `project` | Project | Link | Project Registration |  |
| `project_number` | Project Number | Data |  | Y |
| `settlement_type` | Settlement Type | Select | Full, Partial | Y |
| `settlement_amount` | Settlement Amount | Currency |  | Y |
| `settlement_date` | Settlement Date | Date |  |  |
| `loan_amount_at_request` | Loan Amount (at request) | Currency |  |  |
| `outstanding_at_request` | Outstanding (at request) | Currency |  |  |
| `budget_breakup` | Head-wise Return | Table | Loan Settlement Budget Breakup |  |
| `settlement_mode` | Settlement Mode | Select | , Physical, PFMS, Offline, Online |  |
| `remarks` | Remarks | Small Text |  |  |
| `fund_received_reference` | Fund Received | Link | Fund Received |  |
| `requested_by` | Requested By | Link | User |  |
| `publish_status` | Publish Status | Select | Pending, Published, Failed |  |
| `publish_error` | Publish Error | Small Text |  |  |
| `workflow_state` | Workflow State | Data |  |  |

## Loan Settlement Budget Breakup

Child table with loan and return amount per account head on a Loan Settlement.

- Table: `tabLoan Settlement Budget Breakup`; module: Rndopsapp ; child table; rows at generation: 27
- Links to: Budget Head

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `account_head` | Account Head | Link | Budget Head |  |
| `account_head_id` | Account Head Id | Int |  |  |
| `loan_amount` | Loan Amount | Currency |  |  |
| `return_amount` | Return Amount | Currency |  |  |

## Local Supplier Detail

Child table of local suppliers (name, address, discount, contact) under a Principal Supplier.

- Table: `tabLocal Supplier Detail`; module: Rndopsapp ; child table; rows at generation: 907

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `local_supplier_name` | Local Supplier Name | Data |  | Y |
| `address` | Address | Small Text |  |  |
| `email` | Email | Data |  |  |
| `discount` | Discount | Data |  |  |
| `phone_number` | Phone Number | Phone |  |  |
| `amended_from` | Amended From | Link | Local Supplier Detail |  |

## loginuser_

Legacy login/user master (employee id, email, username, class) from the old system.

- Table: `tabloginuser_`; module: Rndopsapp

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `employee_id` | Employee ID | Data |  | Y |
| `email` | Email | Data | Email | Y |
| `username` | Username | Data |  |  |
| `status` | Active | Check |  |  |
| `employee_class` | Employee Class | Data |  |  |

## manish

Test DocType with a single field; no business meaning.

- Table: `tabmanish`; module: Rndopsapp; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `manish` | manish | Data |  |  |

## Miscellaneous Commit

Commit or De-Commit of funds against a project account head outside other forms (also used as funding source for salary); stages a Kafka commit at Submit.

- Table: `tabMiscellaneous Commit`; module: Rndopsapp; rows at generation: 358
- Workflow: `Miscellaneous_Commit_Workflow`
- Links to: Budget Head, Project Registration

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Miscellaneous Commit |  |
| `project_number` | Project Number | Link | Project Registration | Y |
| `applicant_webmail` | Web-Mail Id | Data |  | Y |
| `applicant_department` | Department | Data |  | Y |
| `applicant_designation` | Designation | Data |  | Y |
| `budget_head` | Account Head | Link | Budget Head | Y |
| `commit_decommit` | Commit / De-Commit | Select | , Commit, De-Commit | Y |
| `module` | Module | Select | , Advance Settlement, Cancellation Request, Direct Purchase, Disbursal of Consul | Y |
| `commit_amount` | Amount | Currency |  | Y |
| `commit_particular` | Particular | Data |  | Y |
| `linked_application` | Linked Application Number , If any  | Data |  |  |
| `ref_details` | Reference Details | Data |  |  |
| `workflow_state` | Workflow State | Data |  |  |

## Module Registry

Registry of pages and the DocTypes grouped under them for the portal navigation.

- Table: `tabModule Registry`; module: Rndopsapp; rows at generation: 2
- Child tables: doctype_name → Module Registry Item

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `page_name` | Page | Data |  |  |
| `doctype_name` | Doctypes | Table | Module Registry Item |  |

## Module Registry Item

Child table of a Module Registry: DocType name and visibility.

- Table: `tabModule Registry Item`; module: Rndopsapp ; child table; rows at generation: 33
- Links to: DocType

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `doctype_name` | Doctype Name | Link | DocType |  |
| `mod_vis` | Visibilty | Check |  |  |

## myProjects

List of a PI's projects (title, id, status, proposal, department).

- Table: `tabmyProjects`; module: Rndopsapp; rows at generation: 0
- Links to: Department_prornd, Project Registration, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | myProjects |  |
| `project_title` | Project Title | Data |  |  |
| `project_id` | Project ID | Data |  |  |
| `status` | Project Status | Select | Open, Completed, On Hold |  |
| `project_proposal` | Project Proposal | Link | Project Registration |  |
| `principal_investigator` | Principal Investigator | Link | User |  |
| `department` | Department | Link | Department_prornd |  |

## NIQ

Direct purchase notice/quotation record linked to a project and Direct Purchase reference.

- Table: `tabNIQ`; module: Rndopsapp; rows at generation: 9

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_no` | Project Number | Data |  |  |
| `direct_purchase_ref` | Direct Purchase Ref | Data |  |  |
| `niq_data` | niq_data | HTML Editor |  |  |

## Other Event Deposit Slip

Deposit slip for receipts from other events (organizer, client, GSTIN, ECS, amount with GST).

- Table: `tabOther Event Deposit Slip`; module: Rndopsapp; rows at generation: 4
- Links to: Budget Head, User
- Child tables: ecs_dates → Deposit Slip ECS Date, credit_distribution → Deposit Slip Credit Distribution, additional_project_credits → Deposit Slip Project Credit, fund_budget_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `event_title` | Event Title | Data |  |  |
| `principal_organizer` | Principal Organizer | Link | User |  |
| `client` | Client | Data |  |  |
| `funding_agency` | Funding Agency | Data |  |  |
| `gstin_no` | GSTIN No. | Data |  |  |
| `ecs_ac_no` | ECS A/C No. | Data |  |  |
| `ecs_dates` | ECS Dates | Table | Deposit Slip ECS Date |  |
| `bank` | Bank | Data |  |  |
| `amount_inclusive_of_gst` | Amount Inclusive of GST | Currency |  |  |
| `gst_multiplier` | GST Multiplier | Float |  |  |
| `gst_on_total_fees_label` | GST on Total Fees Label | HTML |  |  |
| `gst_amount` | GST Amount | Currency |  |  |
| `training_fee` | License Fee | Currency |  |  |
| `overhead_amount` | Overhead Amount | Currency |  |  |
| `credit_distribution` | Credit as follows | Table | Deposit Slip Credit Distribution |  |
| `additional_project_credits` | Additional Project Credits | Table | Deposit Slip Project Credit |  |
| `gst_final` | GST (Final) | Currency |  |  |
| `total` | Total | Currency |  |  |
| `fund_received_ref` | Fund Received Ref | Data |  |  |
| `overhead_source_head` | Overhead Source Head | Link | Budget Head |  |
| `gst_source_head` | GST Source Head | Link | Budget Head |  |
| `fund_budget_breakup` | Fund Budget Breakup | Table | Project Received Budget |  |

## P_11 Form

P-11 purchase form recording quotations and recommended vendor with item table and totals.

- Table: `tabP_11 Form`; module: Rndopsapp; rows at generation: 206
- Child tables: table_hsrb → p_11_item_table

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | P_11 Form |  |
| `the_purchase_committe_recommends_purchase_of_the_items_from_ms` | The Purchase committe recommends purchase of the items from M/s ( provide vendor name, address, email and contact No) | Long Text |  |  |
| `quotation_recieved_for_purchase_of_the__items_from_ms` | Quotation recieved for purchase of the  items from M/s | Data |  |  |
| `project_no` | Project No | Data |  |  |
| `app_id` | App ID | Data |  |  |
| `workflow_status` | Workflow Status | Data |  |  |
| `currency` | Quoted price in Currency | Select | , USD — United States Dollar, EUR — Euro, GBP — British Pound Sterling, INR — In |  |
| `table_hsrb` |  | Table | p_11_item_table |  |
| `total_basic_value` | Total Basic Value | Data |  |  |
| `packing_and_forwarding` | Add: Packing and Forwarding (Including GST) | Data |  |  |
| `freight` | Add: Freight | Data |  |  |
| `other_charges` | Add: Other Charges | Data |  |  |
| `grand_total` | Grand Total | Data |  |  |
| `declaration` | Purchase Committee Certificate | Check |  |  |
| `declaration_satisfied` | Personal Satisfaction Certificate | Check |  |  |
| `attachment_if_any` | Quotation Upload (.pdf) | Attach |  |  |

## p_11_item_table

Child table of P-11/sanction items (item, make, model, qty, rate, discount, GST, total).

- Table: `tabp_11_item_table`; module: Rndopsapp ; child table; rows at generation: 1014

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `item_name` | Item Name | Data |  |  |
| `item_make` | Make | Data |  |  |
| `item_model` | Model | Data |  |  |
| `item_description` | Item Description | Small Text |  |  |
| `item_quantity` | Quantity | Data |  |  |
| `item_unit_price` | Unit Rate (Price) | Data |  |  |
| `item_discount` | Discount if any(In amount) | Data |  |  |
| `item_gst` | GST (In amount) - GST Exemption is not applicable in Consultancy Projects. Verify with vendor and provide actual GST | Data |  |  |
| `dp_total_price` | Total Amount (total price) | Data |  |  |

## Particulars of Items Reimbursement

Child table of bills (date, vendor, particulars, amount, upload) on a Reimbursement.

- Table: `tabParticulars of Items Reimbursement`; module: Rndopsapp ; child table; rows at generation: 1357

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `r_date` | Date | Date |  |  |
| `vendors_name` | Vendor's Name | Data |  |  |
| `particulars` | Particulars | Data |  |  |
| `amount` | Amount | Data |  |  |
| `uploads` | Uploads | Attach |  |  |

## Particulars of Items VP

Child table of bills on a Vendor Payment; currently empty.

- Table: `tabParticulars of Items VP`; module: Rndopsapp ; child table; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `date` | Date | Date |  |  |
| `vendor_name` | Vendor's Name | Data |  |  |
| `particulars` | Particulars | Data |  |  |
| `amount` | Amount | Data |  |  |
| `attach` | Uploads | Attach |  |  |

## payments

Payment records by project and application type with BMR number and fund-availability check; currently empty.

- Table: `tabpayments`; module: Rndopsapp; rows at generation: 0
- Links to: Project Registration

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_id` | Project Id | Link | Project Registration |  |
| `applicant` | Applicant | Data |  |  |
| `application_type` | Application Type | Data |  |  |
| `bmr_no` | BMR Number | Data |  |  |
| `description` | Description | Data |  |  |
| `verify_fund_available` | Fund Availability is verified | Check |  |  |
| `button_qzwd` |  | Button |  |  |

## PDF Credit Distribution

Child table giving each PDF (post-doc/fellow) PI's % and amount in a deposit slip distribution.

- Table: `tabPDF Credit Distribution`; module: Rndopsapp ; child table; rows at generation: 158
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `select_copi_id` | Select PI for PDF distribution | Link | User |  |
| `pdf_percentage` | PDF % age | Currency |  |  |
| `pdf_amount` | PDF Amount | Currency |  |  |
| `employee_id` | Employee Id | Data |  |  |

## Pending Action Email Settings

Single settings doc: kill switch, dry-run mode and rate limits for pending-action email notifications.

- Table: `tabPending Action Email Settings`; module: Rndopsapp ; single

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `enabled` | Enabled | Check |  |  |
| `dry_run` | Dry Run (log only, never queue for sending) | Check |  |  |
| `frontend_base_url` | Frontend Base URL | Data |  |  |
| `rate_limit_count` | Max Notifications per Window | Int |  |  |
| `rate_limit_window_minutes` | Window (minutes) | Int |  |  |
| `disabled_doctypes` | Disabled DocTypes | Small Text |  |  |

## Personal Experience__

Child table of work experience entries on a Universal Registration.

- Table: `tabPersonal Experience__`; module: Rndopsapp ; child table; rows at generation: 41

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `organization_u_r` | Organization | Data |  |  |
| `employment_type_u_r` | Employment Type | Select | , Full-time, Contract, Internship, Freelance |  |
| `designation_u_r` | Designation | Data |  |  |
| `department_u_r` | Department (Optional) | Data |  |  |
| `from_date_u_r` | From Date | Date | YYYY |  |
| `to_date_u_r` | To Date  | Date |  |  |
| `total_experience_u_r` | Total Experience | Int |  |  |
| `nature_of_work__responsibilities_u_r` | Nature of Work / Responsibilities | Small Text |  |  |
| `currently_working_u_r` | Currently Working  | Check |  |  |
| `exp_certificate_u_r` | Experience Certificate | Attach |  |  |

## Personal Qualification__

Child table of education qualifications on a Universal Registration.

- Table: `tabPersonal Qualification__`; module: Rndopsapp ; child table; rows at generation: 49

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `level_u_r` | Level  | Select | , 10th, 12th, Diploma, Bachelor, Master, PhD |  |
| `course_name_u_r` | Course Name | Data |  |  |
| `specialization_u_r` |  Specialization | Data |  |  |
| `institution_u_r` | Institution | Data |  |  |
| `university_u_r` | Board/University | Data |  |  |
| `year_of_passing_u_r` | Year Passing | Int |  |  |
| `result_type_u_r` | Result Type | Select | , Percentage, CGPA, Grade |  |
| `score_u_r` | Score | Data |  |  |
| `division_u_r` | Division | Select | , 1st Division, 2nd Division, 3rd Division |  |
| `certificate_file_u_r` | Certificate | Attach |  |  |

## Po Commit Adjustment

Adjusts commits on a purchase order (settlement accounts, ref details) when the PO total changes.

- Table: `tabPo Commit Adjustment`; module: Rndopsapp; rows at generation: 4
- Links to: Budget Head, sanction_sheet
- Child tables: settlement_accounts → Settlement Accounts

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `purchase_order_number` | Purchase Order Number | Link | sanction_sheet | Y |
| `po_total_value` | PO Total Value | Currency |  |  |
| `total_committed_till_now` | Total Committed Till Now | Currency |  |  |
| `account_head` | Account Head | Link | Budget Head | Y |
| `ref_details` | Ref Details | Int |  |  |
| `particulars` | Particulars | Data |  |  |
| `other_expenses` | Other Expenses | Select | , Yes, No |  |
| `workflow_state` | Workflow State | Data |  |  |
| `amended_from` | Amended From | Link | Po Commit Adjustment |  |
| `settlement_accounts` | Settlement Accounts | Table | Settlement Accounts |  |
| `upload_attachments` | Upload Attachments | Attach |  |  |

## Principal Supplier

Master of principal suppliers/agreements with their local suppliers.

- Table: `tabPrincipal Supplier`; module: Rndopsapp; rows at generation: 114
- Child tables: local_suppliers → Local Supplier Detail

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `principal_supplier_name` | Principal Supplier | Data |  | Y |
| `addres` | Address | Small Text |  |  |
| `item_type` | Item Type | Select | , Chemicals, Glassware, Plasticware, Mixed Catalogue, Custom Services, Filtratio |  |
| `agreement_no` | Agreement No | Data |  |  |
| `email` | Email | Data |  |  |
| `status` | Status | Select | Active, Inactive |  |
| `local_suppliers` | Local Suppliers | Table | Local Supplier Detail |  |

## Proforma_Invoice

Proforma invoice for a project with approver details and PDF.

- Table: `tabProforma_Invoice`; module: Rndopsapp; rows at generation: 12
- Workflow: `porforma_invoice`
- Links to: Workflow State

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Proforma_Invoice |  |
| `project_no` | Project Number | Data |  |  |
| `invoice_content` | Invoice Content | Text Editor |  |  |
| `invoice_attachment` | Invoice PDF | Attach |  |  |
| `approver_name` | Approver Name | Data |  |  |
| `approver_email` | Approver Email | Data |  |  |
| `approver_date` | Approver Date | Datetime |  |  |
| `approver_signature` | Approver Signature | Signature |  |  |

## Project Account and Scheme Details

Bank account/scheme details for a project (PFMS flag, account number, scheme).

- Table: `tabProject Account and Scheme Details`; module: Rndopsapp; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `is_the_account_type_pfms` | Is the account type PFMS? | Select |  | Y |
| `scheme_name` | Scheme Name | Data |  |  |
| `enter_scheme_number` | Enter Scheme Number | Data |  |  |
| `account_number` | Account Number | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `existing_project_number` | Enter Existing Project Number | Data |  |  |

## Project Additional PI

Child table of additional PIs on a project (email, name, department, contact).

- Table: `tabProject Additional PI`; module: Rndopsapp ; child table; rows at generation: 84
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `pi_email` | E-mail | Link | User | Y |
| `pi_name` | Name of PI | Data |  | Y |
| `pi_designation` | Designation | Data |  |  |
| `pi_department` | Department | Data |  |  |
| `pi_address` | Institute / Address | Data |  |  |
| `pi_contact` | Contact Number | Data |  |  |

## Project Co-Investigator

Child table of co-investigators on a project or proposal.

- Table: `tabProject Co-Investigator`; module: Rndopsapp ; child table; rows at generation: 267
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `copi_email` | E-mail | Link | User | Y |
| `copi_name` | Name of PI | Data |  | Y |
| `copi_designation` | Designation | Data |  | Y |
| `copi_department` | Department | Data |  |  |
| `copi_address` | Institute/Address | Small Text |  |  |
| `copi_contact` | Contact Number | Data |  |  |

## Project Extension

Application to extend a project's end date.

- Table: `tabProject Extension`; module: Rndopsapp; rows at generation: 0
- Links to: Project Registration, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Project Extension |  |
| `project_extension_heading` | Apply Project Extension | Heading |  |  |
| `project_ref` | Select project reference number | Link | Project Registration |  |
| `email_id` | Email id | Link | User |  |
| `applicant_name` | Name of the applicant | Data |  |  |
| `prj_num` | Project Number | Data |  |  |
| `prj_end_date` | End Date of the project | Date |  |  |
| `prj_extended_till_date` | Project extended till | Date |  |  |

## Project Files

Child table of files attached to a project registration.

- Table: `tabProject Files`; module: Rndopsapp ; child table; rows at generation: 1499

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_file` | File | Attach |  |  |
| `file_description` | Description | Small Text |  |  |

## Project Fund Transaction

Child table of fund transactions (UTR/grant number, date, amount) on Fund Received/Sanction.

- Table: `tabProject Fund Transaction`; module: Rndopsapp ; child table; rows at generation: 644

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `transaction_number` | Transaction Number (UTR No)/ Grant Transac. No | Data |  | Y |
| `transaction_date` | Date | Date |  | Y |
| `amount` | Amount (₹) | Currency |  | Y |
| `attachment` | Upload File | Attach |  |  |

## Project Number Generation

Counter table used to generate the next project number by year, category and department.

- Table: `tabProject Number Generation`; module: Rndopsapp; rows at generation: 773
- Links to: Department_prornd

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `current_year1` | Current Year | Data | YY |  |
| `category` | Category | Select | , C, R, O |  |
| `project_no` | Project No. | Data |  |  |
| `select_department` | Select Department | Link | Department_prornd |  |
| `dept_initial` | Dept Initial | Data |  |  |
| `emp_id` | Emp Id | Data |  |  |
| `emp_initial` | Emp Initial | Data |  |  |

## Project Proposal

Project proposal/endorsement form before registration, with PIs, budget and equipment.

- Table: `tabProject Proposal`; module: Rndopsapp; rows at generation: 0
- Workflow: `Endorsement Workflow`
- Links to: Department_prornd, EmployeeClass_prornd, User, Workflow State, fundingagency_
- Child tables: additional_pi_table → Project Additional PI, co_investigator_table → Project Co-Investigator, proposed_budget_breakup → Project Sanctioned Budget, proposed_equipment_details → project_registration_equipment_details, proposed_manpower_details → project_registration_manpower_details

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Project Proposal |  |
| `pi_webmail` | If you are registering this project on behalf of other, please enter the email Id of the Principal Investigator | Link | User |  |
| `project_type` | Project Type | Select | , Research, Consultancy, Other | Y |
| `other_project_type_name` | *Mention the (Other Project Type) | Data |  |  |
| `project_title` | Project Title | Data |  | Y |
| `project_objective` | Objective of the Project | Text |  |  |
| `project_deliverables` | Deliverables of the Project | Text |  |  |
| `executive_summary` | Executive Summary | Text |  |  |
| `upload_proj_prop` | Upload Project Proposal | Attach |  |  |
| `funding_agen` | Select Funding Agency | Link | fundingagency_ |  |
| `funding_agency_schemes` | Name of the Research Scheme if applicable | Small Text |  |  |
| `funding_agency_type` | Select Type of Funding Agency | Data |  |  |
| `origin_of_funding_agency` | Origin of Funding | Data |  |  |
| `funding_agency_ministry` | Ministry | Data |  |  |
| `fund_agen_initials` | Funding Agency Initials | Data |  |  |
| `address_country` | Country | Data | Country |  |
| `address_street_village_locality` | Street/Locality Address | Data |  |  |
| `address_state` | State | Data |  |  |
| `address_postal_code` | Postal Code | Data |  |  |
| `implementation_department` | Department/Centre where the project will be implemented | Link | Department_prornd | Y |
| `consultancy_category` | Consultancy Category | Select | , Category D : Technology Transfer / Research Based, Category E : Non-Routine, C |  |
| `involves_international_travel` | Does this project involve international travel? | Select | , Yes, No |  |
| `project_duration_months` | Duration of the Project (in Months) | Int |  |  |
| `project_duration_days` | Number of Days | Int |  |  |
| `applicant_type` | Applicant Type Id | Link | EmployeeClass_prornd |  |
| `applicant_type_label` | Applicant type Name | Data |  |  |
| `pi_employee_id` | Employee ID of Principal Investigator : | Data |  |  |
| `principal_investigator_name` | Name of the Principal Investigator : | Data |  |  |
| `designation` | Designation | Data | User |  |
| `applicant_department` | Department of Applicant | Link | Department_prornd |  |
| `pi_userid` | Webmail of PI | Link | User |  |
| `department_head` | Department Head | Link | User |  |
| `head_approver` | Head Approver | Link | User |  |
| `is_additional_pi` | Does this project has additional PI? | Select | Yes, No | Y |
| `additional_pi_table` | Details of Additional Principal Investigator(s) | Table | Project Additional PI |  |
| `has_co_pi` | Does this project has Co-PI? | Select | Yes, No |  |
| `co_investigator_table` | Details of Additional Co-Principal Investigator(s) | Table | Project Co-Investigator |  |
| `proposed_budget_breakup` | Proposed Budget Break-up | Table | Project Sanctioned Budget |  |
| `total_first_year_budget` | Total 1st year | Currency |  |  |
| `total_second_year_budget` | Total 2nd year | Currency |  |  |
| `total_third_year_budget` | Total 3rd year | Currency |  |  |
| `total_fourth_year_budget` | Total 4th year | Currency |  |  |
| `total_fifth_year_budget` | Total 5th year | Currency |  |  |
| `grand_total_proposal` | Grand Total | Currency |  |  |
| `total_budget_amount` | Total budget amount | Currency |  |  |
| `check_project_heads` | Select the check box to fill the details of project heads | Heading |  |  |
| `equipment_checkbox` | Equipment | Check |  |  |
| `manpower_checkbox` | Manpower | Check |  |  |
| `proposed_equipment_details` | Equipment Details | Table | project_registration_equipment_details |  |
| `proposed_manpower_details` | Manpower Details | Table | project_registration_manpower_details |  |
| `needs_committee_clearance` | Does this project need clearance from any committee? | Select | , Yes, No |  |
| `committees` | Select Committees: | Select | , Ethics Committee, Biosafety Committee, Animal Ethics Committee, Other |  |
| `other_committee_specify` |  | Data |  |  |
| `ethics_committee_details` | Select Ethics Committee Clearance(s) | Select | rDNA, GMO, Transgenic Plants, Other |  |
| `ethics_other_details` | Specify Other Ethics Details | Data |  |  |
| `biosafety_category` | Biosafety Category: | Select | Category I, Category II, Category III |  |
| `declaration_html` | I Accept the above Declaration | Check |  |  |
| `workflow_status_display` | Workflow Status Display | Data |  |  |
| `endorsement_status` | Endorsement Status | Select | Draft, Pending Approval, Approved, Rejected, Put Back |  |
| `approver_signature` | Approver Signature | Signature |  |  |
| `approver_name` | Approver Name | Data |  |  |
| `approver_date` | Approver Date | Datetime |  |  |
| `edited_endorsement_content` | Edited Endorsement Content | Text Editor |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Project Received Budget

Child table of the amount received per account head on fund-received and deposit-slip forms.

- Table: `tabProject Received Budget`; module: Rndopsapp ; child table; rows at generation: 2785
- Links to: Budget Head

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `account_head` | Account Head. | Link | Budget Head | Y |
| `amount_received` | Amount Received (₹) | Currency |  | Y |
| `remarks` | Remarks | Small Text |  |  |

## Project Registration

Master record of a research/consultancy project: PI, department, funding agency, sanctioned budget, status. Most other forms link to it by project number.

- Table: `tabProject Registration`; module: Rndopsapp; rows at generation: 1167
- Workflow: `pending_approval_prjReg`
- Links to: Department_prornd, EmployeeClass_prornd, User, Workflow State, fundingagency_, myProjects
- Child tables: upload_supporting_docs → Project Files, additional_pi_table → Project Additional PI, co_investigator_table → Project Co-Investigator, proposed_budget_breakup → Project Sanctioned Budget, proposed_equipment_details → project_registration_equipment_details, proposed_manpower_details → project_registration_manpower_details, sanctioned_budget_breakup → Project Sanctioned Budget, sanction_related_files → Project Sanction File, fund_transactions → Project Fund Transaction, received_amount_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `pi_webmail` | Enter the email Id of the Principal Investigator | Link | User |  |
| `project_type` | Project Type | Select | , Research, Consultancy, Other, PDF, DPF | Y |
| `other_project_type_name` | *Mention the (Other Project Type) | Data |  |  |
| `consultancy_category` | Consultancy Category | Select | , Category D : Technology Transfer / Research Based, Category T : Routine / Test |  |
| `consultancy_gstin` | GSTIN for Agency, if Available | Data |  |  |
| `consultancy_gst_rate` | GST @ % * | Float |  |  |
| `category_d_note` |  | HTML | <div style="color:#0000ff;"><b>Consultancy Type</b><br>,                         |  |
| `cat_d_grand_total_input` | Grand Total Amount (Inclusive of GST) * | Currency |  |  |
| `cat_d_project_cost_excl_gst` | Total Project Cost (Excluding GST) | Currency |  |  |
| `cat_d_consultancy_fee_input` | Consultancy Fee/ Honorarium/ Chair Professorship Input * | Currency |  |  |
| `operational_expense_input_inc_10_oh` | Operational Expense Input (Contingency/Consumable/Equipment/Travel/Manpower, etc)  | Currency |  |  |
| `cat_d_cf_base` | Consultancy Fee/Honorarium | Currency |  |  |
| `cat_d_oe_base` | Operational Expenses | Currency |  |  |
| `cat_d_total_overhead` | Total Overhead | Currency |  |  |
| `cat_d_institute_share` | Institute Share | Currency |  |  |
| `cat_d_gst_amt` | GST Amount | Currency |  |  |
| `cat_d_grand_total_calc` | Grand Total (Calculated) | Currency |  |  |
| `category_e_note` |  | HTML | <div style="color:#0000ff;"><b>Consultancy Type</b><br>,                         |  |
| `category_t_note` |  | HTML | <div style="color:#0000ff;"><b>Consultancy Type</b><br>,                         |  |
| `cat_ef_total_amount` | Total Amount (Excluding GST) * | Currency |  |  |
| `cat_ef_honorarium` | Honorarium and other expenses (0.3 * TE) | Currency |  |  |
| `cat_ef_institute_share` | Institute Overhead/Share (0.7 * TE) | Currency |  |  |
| `cat_ef_gst` | GST Amount | Currency |  |  |
| `cat_ef_grand_total` | Grand Total | Currency |  |  |
| `project_title` | Project Title | Long Text |  | Y |
| `project_objective` | Objective of the Project | Text |  |  |
| `project_deliverables` | Deliverables of the Project | Text |  |  |
| `executive_summary` | Executive Summary | Text |  |  |
| `upload_proj_prop` | Upload Project Proposal / Invitation Letter (*If there's multiple files kindly merge them into single pdf and upload here) : | Attach |  |  |
| `my_projects` | MyProjects | Link | myProjects |  |
| `upload_supporting_docs` | Upload Supporting Docs ( Project Proposal / Invitation Letter) | Table | Project Files |  |
| `project_no` | Project No. | Data |  |  |
| `add_new_funding_agency_details` | Add New Funding Agency | Button | fundingagency_ |  |
| `funding_agen` | Select Funding Agency | Link | fundingagency_ |  |
| `add_funding_agency_button` | Add New FundingAgency | Button |  |  |
| `funding_agency_schemes` | Name of the Research Scheme if applicable | Small Text |  |  |
| `gstin_number` | GSTIN number | Data |  |  |
| `funding_agency_type` | Select Type of Funding Agency | Data |  |  |
| `origin_of_funding_agency` | Origin of Funding | Data |  |  |
| `funding_agency_ministry` | Ministry | Data |  |  |
| `fund_agen_initials` | Funding Agency Initials | Data |  |  |
| `funding_agency_id` | Funding agency id | Data |  |  |
| `address_country` | Country | Data | Country |  |
| `address_street_village_locality` | Street/Locality Address | Long Text |  |  |
| `address_state` | State | Data |  |  |
| `address_postal_code` | Postal Code | Data |  |  |
| `funding_agency_type_other` | Please specify the Other type of funding agency | Data |  |  |
| `nature_funding_agency_non_govt` | Nature of Funding Agency | Select | , Reliance, Airtel, TCS |  |
| `select_funding_agency` | Select Funding Agency | Select | , DST, DBT, CSIR, ICMR, SERB, UGC, DRDO, ISRO, AICTE |  |
| `funding_agency_other` | Please specify the Other funding agency | Data |  |  |
| `implementation_department` | Department/Centre where the project will be implemented | Link | Department_prornd | Y |
| `involves_international_travel` | Does this project involve international travel? | Select | , Yes, No |  |
| `prj_start_date` | Project Start Date (if available) | Date |  |  |
| `project_duration_months` | Duration of the Project (in Months) (Tentative Month) | Int |  |  |
| `project_duration_days` | Number of Days (Tentative Days) | Int |  |  |
| `prj_end_date` | Project End Date | Date |  |  |
| `is_the_account_type_pfms` | Is the account type PFMS? | Select | , Yes, No |  |
| `scheme_name` | Scheme Name | Data |  |  |
| `enter_scheme_number` | Enter Scheme Number | Data |  |  |
| `account_number` | Account Number | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `existing_project_number` | Enter Existing Project Number | Data |  |  |
| `amended_from` | Amended From | Link | Project Registration |  |
| `applicant_type` | Applicant Type Id | Link | EmployeeClass_prornd |  |
| `applicant_type_label` | Applicant type Name | Data |  |  |
| `pi_employee_id` | Employee ID of Principal Investigator : | Data |  |  |
| `principal_investigator_name` | Name of the Principal Investigator : | Data |  |  |
| `designation` | Designation | Data | User | Y |
| `applicant_department` | Department of Applicant | Link | Department_prornd | Y |
| `pi_userid` | Webmail of PI | Link | User |  |
| `department_head` | Department Head | Link | User |  |
| `head_approver` | Head Approver | Link | User |  |
| `mentor_user_id` | Mentor User ID | Link | User |  |
| `is_additional_pi` | Does this project has additional PI? | Select | Yes, No |  |
| `additional_pi_table` | Details of Additional Principal Investigator(s)  | Table | Project Additional PI |  |
| `has_co_pi` | Does this project has Co-PI? | Select | Yes, No |  |
| `co_investigator_table` | Details of Additional Co-Principal Investigator(s) | Table | Project Co-Investigator |  |
| `money_recieved` | Is money already recieved | Check |  |  |
| `proposed_budget_breakup` | Proposed Budget Break-up | Table | Project Sanctioned Budget |  |
| `total_first_year_budget` | Total 1st year | Currency |  |  |
| `total_second_year_budget` | Total 2nd year | Currency |  |  |
| `total_third_year_budget` | Total 3rd year | Currency |  |  |
| `total_fourth_year_budget` | Total 4th year | Currency |  |  |
| `total_fifth_year_budget` | Total 5th year | Currency |  |  |
| `grand_total_proposal` | Grand Total | Currency |  |  |
| `total_budget_amount` | Total budget amount | Currency |  |  |
| `check_project_heads` | Select the check box to fill the details of project heads | Heading |  |  |
| `equipment_checkbox` | Equipment | Check |  |  |
| `manpower_checkbox` | Manpower | Check |  |  |
| `proposed_equipment_details` | Equipment Details | Table | project_registration_equipment_details |  |
| `proposed_manpower_details` | Manpower Details | Table | project_registration_manpower_details |  |
| `overhead_percentage_research` | Overhead Percentage (%) | Percent |  |  |
| `overhead_research` | Overhead (15% of the gross amount) | Currency |  |  |
| `budget_including_overhead_research` | Budget including overhead (in Rupees) | Currency |  |  |
| `service_tax_research` | Goods & Service Tax | Currency |  |  |
| `grand_total_research` | Grand Total | Currency |  |  |
| `needs_committee_clearance` | Does this project need clearance from any committee? | Select | Yes, No |  |
| `committees` | Select Committees: | Select | , Ethics Committee, Biosafety Committee, Animal Ethics Committee, Other |  |
| `other_committee_specify` |  | Data |  |  |
| `ethics_committee_details` | Select Ethics Committee Clearance(s) | Select | rDNA, GMO, Transgenic Plants, Other |  |
| `ethics_other_details` | Specify Other Ethics Details | Data |  |  |
| `biosafety_category` | Biosafety Category: | Select | Category I, Category II, Category III |  |
| `declaration_html` | I Accept the above Declaration | Check |  |  |
| `need_endorsement_copy` | Do you need endorsement copy? | Select | Yes, No |  |
| `have_sanction_details` | Do you have Sanctioned Details? (if you have ,Which will allow you to go next step of Project Registration) | Select | Yes, No |  |
| `text_editor_zwfu` | Create your Endorsement | Text Editor |  |  |
| `total_sanctioned_amount` | Total sanctioned Amount (₹) | Currency |  |  |
| `sanctioned_letter_no` | Sanctioned Letter No. | Data |  |  |
| `sanctioned_letter_date` | Date of Sanctioned Letter | Date |  |  |
| `sanctioned_budget_breakup` | Total Budget Break-up | Table | Project Sanctioned Budget |  |
| `total_first_year_budget_1` | Total 1st year | Currency |  |  |
| `total_second_year_budget_1` | Total 2nd year | Currency |  |  |
| `total_third_year_budget_1` | Total 3rd year | Currency |  |  |
| `total_fourth_year_budget_1` | Total 4th year | Currency |  |  |
| `total_fifth_year_budget_1` | Total 5th year | Currency |  |  |
| `grand_total_proposal_1` | Grand Total | Currency |  |  |
| `sanction_related_files` | Upload Sanction Related Files | Table | Project Sanction File |  |
| `have_fund_details` | Have You Received Fund? (if you have received fund ,Which will allow you to go next step of Project Registration.) | Select | Yes, No |  |
| `is_gst_invoice_issued` | is GST Invoice Issued? | Select | , Yes, No |  |
| `invoice_details` | Invoice Details : | Data |  |  |
| `amount_received` | Amount Received (₹) : | Currency |  |  |
| `fund_transactions` | Sanction Transactions Details | Table | Project Fund Transaction |  |
| `iitg_bank_account_number` | IITG Bank Account Number where amount has been transfered : | Data |  |  |
| `received_amount_breakup` | Budget Breakup of the Received Amount  | Table | Project Received Budget |  |
| `is_pdf_project` | Is PDF Project | Check |  |  |
| `pdf_employee_id` | PDF Employee Id | Data |  |  |
| `is_overhead_project` | Is Overhead Project | Check |  |  |
| `overhead_fund_type` | Overhead Fund Type | Select | , PDF, DPF, IDF, SWF, STWF |  |
| `overhead_scope_id` | Overhead Scope Id | Data |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Project Sanction File

Child table of sanction letter files on Fund Sanction.

- Table: `tabProject Sanction File`; module: Rndopsapp ; child table; rows at generation: 710

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `sanction_file` | File | Attach |  | Y |
| `description` | Description | Long Text |  |  |

## Project Sanctioned Budget

Child table giving the sanctioned budget per account head by year (1st to 6th year) and total.

- Table: `tabProject Sanctioned Budget`; module: Rndopsapp ; child table; rows at generation: 5120

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `account_head` | Account Head | Data |  |  |
| `first_year_budget` | 1st Year | Currency |  |  |
| `second_year_budget` | 2nd Year | Currency |  |  |
| `third_year_budget` | 3rd Year | Currency |  |  |
| `fourth_year_budget` | 4th Year | Currency |  |  |
| `fifth_year_budget` | 5th Year | Currency |  |  |
| `sixth_year_budget` | 6th Year | Currency |  |  |
| `total_proposal_of_heads` | Total | Currency |  |  |
| `is_total_row` | Is Total Row | Check |  |  |

## Project Staff Details

A project staff member (employee id, SCR id, PI, project) with joining workflow; tenure rows hold dates and salary.

- Table: `tabProject Staff Details`; module: Rndopsapp; rows at generation: 265
- Workflow: `project_staff_joining_workflow`
- Child tables: table_ymed → Project Staff Tenure Details

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow Status | Data |  |  |
| `scr_id` | SCR Id | Data |  |  |
| `pi_id` | PI Id | Data |  |  |
| `application_id` | Application Id | Data |  |  |
| `project_no` | Project Number | Data |  |  |
| `ps_emp_id` | Employee Id | Data |  |  |
| `ps_first_name` | First Name | Data |  |  |
| `ps_middle_name` | Middle Name | Data |  |  |
| `ps_last_name` | Last Name | Data |  |  |
| `ps_email_id` | Email Id | Data |  |  |
| `ps_phone_number` | Phone Number | Data |  |  |
| `ps_department` | Department | Data |  |  |
| `ps_designation` | Designation | Data |  |  |
| `ps_date_of_birth` | Date of Birth | Date |  |  |
| `ps_fathers_name` | Fathers Name | Data |  |  |
| `ps_present_address` | Present Address | Small Text |  |  |
| `ps_permanent_address` | Permanent Address | Small Text |  |  |
| `erp_mail` | ERP Mail | Data |  |  |
| `ps_pan` | Permanent Account Number (PAN) | Data |  |  |
| `ps_aadhar_number` | Aadhar Number | Data |  |  |
| `bank_account_number` | Bank Account Number | Data |  |  |
| `ifsc_code` | IFSC Code | Data |  |  |
| `ps_blood_group` | Blood Group | Select | , A+, A−, B+, B−, AB+, AB−, O+, O− |  |
| `ps_gender` | Gender | Select | , Male, Female |  |
| `ps_maritial_status` | Maritial Status | Select | , Single, Married |  |
| `ps_joining_date` | Joining Date | Date |  |  |
| `ps_term_completion_date` | Term Completion Date | Date |  |  |
| `ps_basic_salary` | Basic Salary | Data |  |  |
| `ps_hra` | HRA | Data |  |  |
| `ps_ma` | Medical Allowance | Data |  |  |
| `ps_ta` | If Travel Allowance Needed | Select | , Yes, No |  |
| `ps_ta_amount` | Travel Allowance Amount | Data |  |  |
| `ps_hostel` | Hostel | Data |  |  |
| `ps_citizenship` | Citizenship | Data |  |  |
| `ps_aon` | Appointment Order Number | Data |  |  |
| `ps_mro` | Medical Report Number | Data |  |  |
| `ps_jrn` | Joining Report Number | Data |  |  |
| `ps_photo` | Photo | Attach |  |  |
| `ps_signature` | Signature | Attach |  |  |
| `ps_medical_certificate` | Medical Certificate | Attach |  |  |
| `table_ymed` | Tenure Details | Table | Project Staff Tenure Details |  |
| `amended_from` | Amended From | Link | Project Staff Details |  |

## Project Staff Extension

Application to extend a project staff member's tenure.

- Table: `tabProject Staff Extension`; module: Rndopsapp; rows at generation: 35
- Workflow: `Project Staff Extension`
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Project Staff Extension |  |
| `ex_proj_name` | Project Name  | Small Text |  |  |
| `ex_proj_no` | Project Number | Data |  |  |
| `ex_name` | Name | Data |  |  |
| `ex_emp_id` | Employee Id  | Data |  |  |
| `ex_designation` | Designation | Data |  |  |
| `department` | Department | Data |  |  |
| `ex_doj` | Date of Joining | Date |  |  |
| `ex_date_of_expiry` | Date of Expiry of Tenure | Date |  |  |
| `ex_last_ex_date` | Date of Last Extension | Date |  |  |
| `ex_no_of_mon_worked` | Number of Months worked | Data |  |  |
| `ex_no_of_days_worked` | Number of Days worked | Data |  |  |
| `ex_period` | Period Of Re-Engagement/Extension Sought (Month) | Select | , 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 |  |
| `ex_period_pi` | Period Of Re-Engagement/Extension suggested by PI (Month) | Select | , 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 |  |
| `ex_period_staff` | Period Of Re-Engagement/Extension allowed by Staff (Month) | Select | , 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11 |  |
| `ex_scr_id` | New Selection Committee Report ID | Data |  |  |
| `increment_by_pi` | Increment by PI | Data |  |  |
| `increment_by_staff` | Increment by Staff | Data |  |  |
| `ex_computed_new_joining_date` | System Suggested New Term Start Date | Date |  |  |
| `ex_computed_new_completion_date` | System Suggested New Term Completion Date | Date |  |  |
| `ex_final_new_joining_date` | Final New Term Start Date | Date |  |  |
| `ex_final_new_completion_date` | Final New Term Completion Date | Date |  |  |
| `ex_current_basic` | Current Basic Pay | Data |  |  |
| `workflow_state` | Workflow Status | Data |  |  |
| `tenure_row_created` | Tenure Row Created | Check |  |  |
| `ex_order_type` | Order Type | Data |  |  |
| `ex_order_html` | Order Content | Long Text |  |  |
| `ex_order_printed` | Order Printed | Check |  |  |
| `ex_order_printed_on` | Order Printed On | Datetime |  |  |
| `ex_order_printed_by` | Order Printed By | Link | User |  |
| `ex_order_no` | Extension Order Number | Data |  |  |

## Project Staff Resignation

Resignation of a project staff member with date and reason; blocks further salary payments.

- Table: `tabProject Staff Resignation`; module: Rndopsapp; rows at generation: 11
- Workflow: `project_staff_resignation_workflow`
- Links to: User, Workflow State

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Project Staff Resignation |  |
| `applicant_email_id` | Email Id | Link | User |  |
| `applicant_name` | Name | Data |  |  |
| `applicant_emp_id` | Employee ID | Data |  |  |
| `applicant_prj_num` | Project No. | Data |  |  |
| `applicant_designation` | Designation | Data |  |  |
| `applicant_department` | Department / Centre / Section | Data |  |  |
| `resignation_date` | Date of Resignation | Date |  |  |
| `reason` | Reason | Small Text |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Project Staff Tenure Details

Child table of tenure periods (joining, completion, basic salary, HRA, increments) of a Project Staff Details record.

- Table: `tabProject Staff Tenure Details`; module: Rndopsapp ; child table; rows at generation: 292

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `pstd_joining_date` | Joining Date | Date |  |  |
| `pstd_term_completion_date` | Term Completion Date | Date |  |  |
| `pstd_basic_salary` | Basic Salary | Data |  |  |
| `pstd_increment` | Increment | Data |  |  |
| `pstd_hra` | HRA | Data |  |  |
| `pstd_extension_sought` | Extension Sought | Data |  |  |
| `pstd_joining_number` | Joining Order Number | Data |  |  |
| `pstd_pi_extension_sought` | PI Extension Sought | Data |  |  |
| `pstd_staff_extension_sought` | Staff Extension Sought | Data |  |  |
| `pstd_scr_id` | Selection Committee Report ID | Data |  |  |
| `pstd_tentative_joining_date` | Tentative Joining Date | Date |  |  |

## Project Supporting Document

Child table of supporting files with description and upload date.

- Table: `tabProject Supporting Document`; module: Rndopsapp ; child table; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `attachment` | File Upload | Attach |  | Y |
| `description` | Description | Data |  | Y |
| `upload_date` | Upload Date | Date |  | Y |

## Project Verification

Verification record of an application against a project (who verified, status, remarks, IP).

- Table: `tabProject Verification`; module: Rndopsapp; rows at generation: 0
- Links to: DocType, Project Registration, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project` | Project | Link | Project Registration | Y |
| `application_doctype` | Application DocType | Link | DocType | Y |
| `application_name` | Application | Dynamic Link | application_doctype | Y |
| `verification_status` | Verification Status | Select | Pending, Verified, Needs Correction | Y |
| `remarks` | Remarks | Small Text |  |  |
| `verified_by` | Verified By | Link | User |  |
| `verified_on` | Verified On | Datetime |  |  |
| `ip_address` | IP Address | Data |  |  |
| `user_agent` | User Agent | Small Text |  |  |

## project_fund_recive_details

Empty child table placeholder for fund receive details.

- Table: `tabproject_fund_recive_details`; module: Rndopsapp; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|

## project_registration_equipment_details

Child table of equipment items (qty, unit cost) on a proposal or registration.

- Table: `tabproject_registration_equipment_details`; module: Rndopsapp ; child table; rows at generation: 67

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `item_name` | Item Name | Data |  | Y |
| `item_description` | Item Description | Text |  |  |
| `item_quantity` | Item Quantity | Data |  |  |
| `equip_unit_cost` | Unit Cost | Currency |  |  |
| `equip_total_unit_cost` | Total Unit Cost | Currency |  |  |

## project_registration_manpower_details

Child table of planned posts and salaries on a project registration.

- Table: `tabproject_registration_manpower_details`; module: Rndopsapp ; child table; rows at generation: 59
- Links to: Designation_prornd

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `designation_name` | Designation Name | Link | Designation_prornd | Y |
| `vacancies` | Number of Posts | Data |  |  |
| `manpower_salary` | Salary | Currency |  |  |

## project_sanction_details

Older sanction details form (sanction letter number/date and year-wise budget); currently empty.

- Table: `tabproject_sanction_details`; module: Rndopsapp; rows at generation: 0
- Child tables: sanction_budget_breakup → Project Sanctioned Budget, sanction_related_file → Project Sanction File

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | project_sanction_details |  |
| `total_sanction_amount` | Total sanctioned Amount (₹) | Currency |  |  |
| `sanction_letter_no` | Sanctioned Letter No. | Data |  |  |
| `sanction_letter_date` | Date of Sanctioned Letter | Date |  |  |
| `sanction_budget_breakup` | Total Budget Break-up | Table | Project Sanctioned Budget |  |
| `total_first_year_budget_1` | Total 1st year | Currency |  |  |
| `total_second_year_budget_1` | Total 2nd year | Currency |  |  |
| `total_third_year_budget_1` | Total 3rd year | Currency |  |  |
| `total_fourth_year_budget_1` | Total 4th year | Currency |  |  |
| `total_fifth_year_budget_1` | Total 5th year | Currency |  |  |
| `grand_total_proposal_1` | Grand Total | Currency |  |  |
| `sanction_related_file` | Upload Sanction Related Files | Table | Project Sanction File |  |
| `have_fund_detail` | Have You Received Fund? (if you have received fund ,Which will allow you to go next step of Project Registration.) | Select | Yes, No |  |

## proposed budget breakup

Child table of proposed budget by year; currently empty.

- Table: `tabproposed budget breakup`; module: Rndopsapp ; child table; rows at generation: 0
- Child tables: proposed_budget_breakup → Project Sanctioned Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `budget_of_year` | Budget year | Select | , 1st, 2nd, 3rd, 4th, 5th, 6th, 7th, 8th, 9th, 10th |  |
| `proposed_budget_breakup` | Proposed Budget breakup | Table | Project Sanctioned Budget |  |

## proprietary_purchase

Proprietary-article purchase request from an ICSS with its items and workflow.

- Table: `tabproprietary_purchase`; module: Rndopsapp; rows at generation: 14
- Workflow: `proprietary_purchase Workflow`
- Links to: Indent Cum Sanction Sheet, Project Registration, Workflow State
- Child tables: table_qanf → ICSS Indent Cum Sanction Sheet Item

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | proprietary_purchase |  |
| `indent_cum_sanction_sheet_id` | Indent Cum Sanction Sheet ID | Link | Indent Cum Sanction Sheet | Y |
| `project_no` | Project Number | Data |  |  |
| `project_ref` | Project Reference | Link | Project Registration |  |
| `indent_type` | Indent Type | Data |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `pp_manufacturer_name` | Manufacturer Name | Data |  |  |
| `table_qanf` | Details of Items to be purchased: | Table | ICSS Indent Cum Sanction Sheet Item |  |
| `pp_estimated_basic_value` | Total Estimated Basic Value | Data |  |  |
| `pp_pack_and_forward` | Add: Packing and Forwarding | Data |  |  |
| `pp_freight` | Add: Freight | Data |  |  |
| `pp_other_charges` | Add: Other Charges | Data |  |  |
| `pp_grand_total` | Grand Total | Data |  |  |
| `pp_mode_of_payment` | Mode of Payment | Data |  |  |
| `pp_delivery_period` | Delivery Period | Data |  |  |
| `pp_warranty` | Warranty | Data |  |  |
| `pp_supplier_details` | Supplier Name & Address | Long Text |  |  |
| `pp_supplier_email` | Supplier Email Id | Data |  |  |
| `pp_indenter_contact_number` | Indenter Contact Number | Data |  |  |
| `pp_sanctioned_by_funding_agency` | Were the above items sanctioned by the Funding Agency? | Select | , Yes, No |  |
| `pp_proprietary_certificate` | Upload Proprietary Certificate | Attach |  |  |
| `pp_upload_quotation` | Upload Quotation | Attach |  |  |
| `pp_dec_1` |  For non sanctioned item, the PI will be responsible for any financial obligations that may arise. | Check |  |  |
| `pp_dec_2` |  All prices/ amounts mentioned in the form are in India Rupee (INR). | Check |  |  |
| `pp_dec_3` |  Proprietary Item(s) | Check |  |  |
| `html_tfhk` |  | HTML | <p>Certified that to the best of our knowledge, the item indented is the proprie |  |

## ProRnd Admin Access Log

Security audit log of admin/login events (actor, event type, target user, IP). Very large.

- Table: `tabProRnd Admin Access Log`; module: Rndopsapp; rows at generation: 44057

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `timestamp` | Timestamp | Datetime |  | Y |
| `user` | Actor / Login Input | Data |  | Y |
| `event_type` | Event Type | Select | Login, Impersonate, Logout, Document Action | Y |
| `target_user` | Target User | Data |  |  |
| `status` | Status | Select | Success, Failed | Y |
| `action_doctype` | Doctype | Data |  |  |
| `action_docname` | Document | Data |  |  |
| `action_type` | Action | Data |  |  |
| `ip_address` | IP Address (server-verified) | Data |  |  |
| `client_reported_ip` | IP Address (client-reported, unverified) | Data |  |  |
| `user_agent` | User Agent | Data |  |  |
| `details` | Details | Small Text |  |  |

## ProRnd Workflow Settings

Single settings doc with the Direct Purchase approval limits for Dean and Director.

- Table: `tabProRnd Workflow Settings`; module: Rndopsapp ; single

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `dp_dean_limit` | Direct Purchase Dean Approval Limit | Currency |  |  |
| `dp_director_limit` | Direct Purchase Director Approval Limit | Currency |  |  |

## Purchase Committee

Child table of purchase-committee members (webmail, name, designation) on Direct Purchase.

- Table: `tabPurchase Committee`; module: Rndopsapp ; child table; rows at generation: 310
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `webmail_id` | Webmail Id | Link | User |  |
| `pc_name` | Name | Data |  |  |
| `designation` | Designation | Data |  |  |

## Put Back Registry

Record of each time an application was put back, with owner, who put it back and their roles.

- Table: `tabPut Back Registry`; module: Rndopsapp; rows at generation: 43
- Links to: DocType, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_no` | Project No | Data |  | Y |
| `reference_doctype` | Application | Link | DocType | Y |
| `reference_name` | Application Docname | Dynamic Link | reference_doctype | Y |
| `document_owner` | Form Owner | Link | User | Y |
| `owner_full_name` | Owner Full Name | Data |  |  |
| `owner_email` | Owner Email | Data |  |  |
| `put_back_by` | Put Back By | Data |  | Y |
| `session_user` | Session User | Link | User |  |
| `put_back_by_roles` | Put Back By Roles | Small Text |  |  |
| `from_state` | From State | Data |  |  |
| `to_state` | To State | Data |  |  |
| `put_back_on` | Put Back On | Datetime |  | Y |
| `reason` | Reason | Small Text |  |  |
| `is_read` | Read by Owner | Check |  |  |
| `read_on` | Read On | Datetime |  |  |

## Rate Contract

Purchase against a rate contract with supplier, ICSS reference and item details.

- Table: `tabRate Contract`; module: Rndopsapp; rows at generation: 121
- Workflow: `Rate_contract_workflow`
- Links to: Budget Head, Indent Cum Sanction Sheet, Principal Supplier, Project Registration, User, Workflow State
- Child tables: items → Rate Contract Purchase Item Detail

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Rate Contract |  |
| `indent_cum_sanction_sheet_id` | Indent Cum Sanction Sheet ID | Link | Indent Cum Sanction Sheet |  |
| `project_no` | Project Number | Data |  |  |
| `project_ref` | Project Reference | Link | Project Registration |  |
| `indent_type` | Indent Type | Data |  |  |
| `select_form_type` | Select Form Type | Select | Select, P3 (CHEMICALS/GLASSWARE/PLASTIC WARE UNDER RC), P4 (UPS, UPS BATTERY, HP |  |
| `rc_other_pi` | Is this charged to another PI's project? | Select | , Self, Other |  |
| `project_number` | Project Number | Link | Project Registration |  |
| `account_head` | Account Head | Link | Budget Head |  |
| `other_account_head` |  | Data |  |  |
| `other_pi_email` | Webmail-ID of other PI | Link | User |  |
| `name_other_pi` | Name of other PI | Data |  |  |
| `piheadmentor_user_id_other_pi` | PI/Head/Mentor User Id (Other PI) | Select |  |  |
| `emp_class_other_pi` | Employee class other pi | Data |  |  |
| `other_pi_dept` | Department | Data |  |  |
| `header_undertaking` |  | HTML | <b>INDENTER/ARC FIRM'S DETAILS &amp; UNDERTAKING BY THE INDENTER:</b> |  |
| `subheader_undertaking` |  | HTML | <p>The items as per the details, are required  for my teaching/ research (or as  |  |
| `item_type` | Item Type | Select | , Chemicals, Glassware, Plasticware, Filtration, Custom Services, Mixed Catalogu |  |
| `principal_supplier` | Principal Supplier | Link | Principal Supplier |  |
| `principal_address` | Principal Supplier Details | Small Text |  |  |
| `agreement_no` | Agreement Number | Data |  |  |
| `local_supplier` | Select Local Supplier | Data |  |  |
| `local_address` | Local Supplier Details | Small Text |  |  |
| `local_email` | Local Supplier Email | Data |  |  |
| `certify_authorized_firm` | Certified that the items are for my experiments and procured from the authorized firm only. | Check |  |  |
| `certify_current_prices` | Certified that Cat No, Page No and Prices are furnished as per CURRENT APPLICABLE PRICE LIST. | Check |  |  |
| `certify_delivery_time` | The materials are to be delivered within two weeks from the date of issue of purchase order. | Check |  |  |
| `justification` | Justification | Small Text |  |  |
| `p4_item_type` | Select P4 Item Type | Select | , UPS Batteries, HP Printer Cartridges, Gas Refilling, Copier Papers, UPS and Tr |  |
| `select_vendor` | Select Vendor | Link | Principal Supplier |  |
| `vendor_address` | Vendor Address | Small Text |  |  |
| `vendor_email` | Vendor Email | Data |  |  |
| `items` | Items | Table | Rate Contract Purchase Item Detail |  |
| `rate_contract_total` | Rate Contract Total | Currency |  |  |
| `rate_contract_packing` | Packing/Freight Etc. | Currency |  |  |
| `rate_contract_grand_total` | Grand Total | Currency |  |  |
| `amount_in_words` | Amount in Words | Small Text |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Rate Contract Purchase Item Detail

Child table of rate-contract items (catalogue number, rate, qty, discount, GST).

- Table: `tabRate Contract Purchase Item Detail`; module: Rndopsapp ; child table; rows at generation: 749

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `item_description` | Item Description | Small Text |  |  |
| `cat_no` | Cat No. | Data |  |  |
| `page_no` | Page No. | Int |  |  |
| `unit_rate` | Unit Rate | Currency |  |  |
| `quantity` | Quantity | Float |  |  |
| `discount_percentage` | Discount (%) | Percent |  |  |
| `gst_percentage` | GST (%) | Percent |  |  |
| `amount` | Amount | Currency |  |  |

## Recruitment Adhoc Contractual

RAC: application to recruit adhoc/contractual project staff, with post details, selection committee and commit staging on approval.

- Table: `tabRecruitment Adhoc Contractual`; module: Rndopsapp; rows at generation: 123
- Workflow: `recruitment_work_flow`
- Links to: Budget Head, Department_prornd, User, Workflow State
- Child tables: upfa_post_details → Unified Project Post Details, upfa_selection_committee → Unified Selection Committee Member

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Recruitment Adhoc Contractual |  |
| `upfa_appointment_type` | Type of Appointment | Select | , Adhoc, Contractual | Y |
| `webmail_id` | Webmail ID | Link | User |  |
| `head` | Head | Data |  | Y |
| `upfa_project_title` | Project Title | Long Text |  |  |
| `upfa_project_code` | Project Code | Data |  |  |
| `upfa_department` | Department | Link | Department_prornd |  |
| `upfa_project_duration` | Project Duration | Data |  |  |
| `account_head` | Account Head | Link | Budget Head |  |
| `upfa_funds_sanctioned` | Funds Sanctioned for Staff | Currency |  |  |
| `upfa_funds_received` | Funds Received for Staff | Currency |  |  |
| `upfa_interview_date` | Date of Interview | Date |  |  |
| `upfa_interview_time` | Time of Interview | Time |  |  |
| `mode_of_interview` | Mode of Interview | Select | , Online, Offline, Hybrid |  |
| `upfa_interview_venue` | Venue | Data |  |  |
| `upfa_pi_contact` | PI Contact Number | Data |  |  |
| `last_date_of_appllication` | Last Date of Appllication | Datetime |  |  |
| `walk_in` | Walk In | Select | , Yes, No |  |
| `upfa_post_details` |  | Table | Unified Project Post Details |  |
| `chairperson_webmail_id` | Chairperson Webmail | Data | Email |  |
| `chairperson_name` | Chairperson | Data |  |  |
| `upfa_selection_committee` |  Members: Minimum 3 selections should be made (PI & Convener and 2 experts). Chairperson will be selected by DoRnD.  | Table | Unified Selection Committee Member |  |
| `upfa_declaration_pi` | 	PI will be the convener of the selection committee  | Check |  |  |
| `upfa_declaration_any` |  	Any two faculty members of the institute will be expert members | Check |  |  |
| `upfa_declaration_if` | If required, as per the funding agency, external members should be part of selection committee  | Check |  |  |
| `upfa_declaration_advertisement` | Advertisement cost required for this recruitment shall be incurred from project as selected by me in this application | Check |  |  |

## Recruitment Advertisment

Marks which RAC recruitments are published as advertisements.

- Table: `tabRecruitment Advertisment`; module: Rndopsapp; rows at generation: 4
- Links to: Recruitment Adhoc Contractual

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `recruitment_adhoc_contractual` | Recruitment Adhoc Contractual | Link | Recruitment Adhoc Contractual | Y |
| `project_no` | Project No | Data |  | Y |
| `publish` | Publish | Select | Yes, No | Y |

## Reimbursement

Application to reimburse expenses incurred on a project, with bills in a child table.

- Table: `tabReimbursement`; module: Rndopsapp; rows at generation: 397
- Workflow: `Reimbursement`
- Links to: Budget Head, Project Registration, User, Workflow State
- Child tables: table_bosk → Particulars of Items Reimbursement

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `rules_content` |  | HTML | <li> Maximum Limit ₹ 100000, Not applicable for rate contract items.</li>, <li>  |  |
| `self_other` | Is this charged to another PI's project? | Select | , Self, Other |  |
| `reimb_applying_for` | Applying for self or other? | Select | , Self, Other |  |
| `reimbursement_for_id` | PI Webmail Id | Link | User |  |
| `reimbursement_for_department` | Department | Data |  |  |
| `reimbursement_for_designation` | Designation | Data |  |  |
| `applicant_webmail` | Webmail Id | Link | User |  |
| `applicant_department` | Department  | Data | Department_prornd |  |
| `applicant_designation` | Designation | Data |  |  |
| `reimb_applying_for_mail` | Applying for Webmail ID | Link | User |  |
| `reimb_applying_for_name` | Applying for Name | Data |  |  |
| `reimb_applying_for_department` | Applying For Department / Centre / Section | Data |  |  |
| `reimb_applying_for_designation` | Applying For Designation | Data |  |  |
| `account_holder_name` | Account Holder Name | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `bank_account_number` | Bank Account Number | Data |  |  |
| `ifsc_code` | IFSC Code | Data |  |  |
| `project_name` | Project Name | Link | Project Registration |  |
| `project_number` | Project Number | Data | Project Registration |  |
| `account_head` | Account Head | Link | Budget Head |  |
| `other_head` |  | Data |  |  |
| `comment` | Comment | Small Text |  |  |
| `table_bosk` | Particulars of Items | Table | Particulars of Items Reimbursement | Y |
| `dec1` | None of the items are purchased or under rate contract. | Check |  |  |
| `dec2` | The items purchased were approved by the funding agency. | Check |  |  |
| `dec3` | "I, am personally satisfied that goods purchased. | Check |  |  |
| `dec4` | I stock entered the items, and entered the stock entry details on the reverse side of the cash memo/ money receipt with my signature.  | Check |  |  |
| `amended_from` | Amended From | Link | Reimbursement |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## repair_replacement

Repair/replacement purchase request from an ICSS.

- Table: `tabrepair_replacement`; module: Rndopsapp; rows at generation: 1
- Workflow: `repair_replacement Workflow`
- Links to: Indent Cum Sanction Sheet, Project Registration, Workflow State

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | repair_replacement |  |
| `indent_cum_sanction_sheet_id` | Indent Cum Sanction Sheet ID | Link | Indent Cum Sanction Sheet |  |
| `project_no` | Project Number | Data |  |  |
| `project_ref` | Project Reference | Link | Project Registration |  |
| `indent_type` | Indent Type | Data |  |  |
| `rr_item_name` | Item Name | Data |  |  |
| `rr_po_number` | P.O. No. under which the item was purchased | Data |  |  |
| `rr_justification` | Justification/ Purpose (Please attach separate sheet if needed): | Data |  |  |
| `rr_dimmension_and_weight` | Dimention & Weight of the item/s after packing | Data |  |  |
| `rr_is_warranty` | Is Item currently under warranty period: | Select | , Yes, No |  |
| `rr_vendor_address` | Detail Address of Vendor to whom item is proposed to be sent: | Small Text |  |  |
| `rr_vendor_email` | Vendor Email Id | Data |  |  |
| `rr_indentor_contact` | Indentor Contact Number | Data |  |  |
| `rr_proposed_carrier` | Proposed Carrier | Data |  |  |
| `rr_repair_expenditure` | Repair Expenditure (Rs) | Currency |  |  |
| `rr_other_charges` | Add: Other Charges (Freight, Custom Duty, etc.) | Currency |  |  |
| `rr_grand_total` | Grand Total (Rs) | Currency |  |  |
| `rr_mode_of_payment` | Mode of Payment | Data |  |  |
| `rr_original_purchase_order` | Upload Original Purchase Order | Attach |  |  |
| `rr_upload_estimate` | Upload Estimate | Attach |  |  |
| `rr_upload_service_report` | Upload Service Report | Attach |  |  |
| `rr_dec_1` |  All prices/ amounts mentioned in the form are in India Rupee (INR). | Check |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## Research Consultancy Deposit Slip

Deposit slip for research-consultancy receipts with credit distribution.

- Table: `tabResearch Consultancy Deposit Slip`; module: Rndopsapp; rows at generation: 4
- Links to: Budget Head, Project Registration, fundingagency_
- Child tables: ecs_dates → Deposit Slip ECS Date, credit_distribution → Deposit Slip Credit Distribution, fund_budget_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_title` | Project Title | Link | Project Registration |  |
| `principal_investigator` | Principal Investigator | Data |  |  |
| `client` | Client | Data |  |  |
| `funding_agency` | Funding Agency | Link | fundingagency_ |  |
| `gstin_of_funding_agency` | GSTIN of Funding Agency | Data |  |  |
| `fund_received_ref` | Fund Received Ref | Data |  |  |
| `workflow_state` | Workflow State | Data |  |  |
| `ecs_ac_no` | ECS A/C No. | Data |  |  |
| `bank` | Bank | Data |  |  |
| `ecs_dates` | ECS Dates | Table | Deposit Slip ECS Date |  |
| `amount_inclusive_gst_capital` | Amount Inclusive of GST toward (Capital Component) | Currency |  |  |
| `igst_18_on_consultancy_fee` | IGST @18% On Consultancy Fee | Currency |  |  |
| `cgst_9` | CGST @9% on Consultancy Fee | Currency |  |  |
| `sgst_9` | SGST @9% on Consultancy Fee | Currency |  |  |
| `project_balance_after_gst` | Project Balance (Balance after Deduction of IGST) | Currency |  |  |
| `overhead_amount` | Overhead Amount 15% (inclusive) | Currency |  |  |
| `idf_amount` | IDF | Data |  |  |
| `dpf_cle_amount` | DPF/CLE | Data |  |  |
| `credit_distribution` | Credit as follows | Table | Deposit Slip Credit Distribution |  |
| `staff_welfare_amount` | Staff welfare Amount | Data |  |  |
| `student_welfare_amount` | Student welfare Amount | Data |  |  |
| `project_number` | Project Number | Data |  |  |
| `prj_amount` | Amount | Currency |  |  |
| `total_gst` | Total GST | Currency |  |  |
| `total_budget` | Total Budget | Currency |  |  |
| `overhead_source_head` | Overhead Source Head | Link | Budget Head |  |
| `gst_source_head` | GST Source Head | Link | Budget Head |  |
| `fund_budget_breakup` | Fund Budget Breakup | Table | Project Received Budget |  |

## Research Deposit Slip

Deposit slip for research project receipts, split among DPF/PDF recipients.

- Table: `tabResearch Deposit Slip`; module: Rndopsapp; rows at generation: 184
- Links to: Budget Head, Project Registration, User, fundingagency_
- Child tables: ecs_date → Deposit Slip ECS Date, dpf_credit_distributions → DPF Credit Distribution, pdf_credit_distribution → PDF Credit Distribution, fund_budget_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `principal_investigator` | Principal Investigator | Link | User | Y |
| `project_title` | Project Title | Link | Project Registration | Y |
| `funding_agency` | Funding Agency | Link | fundingagency_ |  |
| `deposit_date` | Deposit Date | Date |  | Y |
| `workflow_state` | Workflow State | Data |  |  |
| `fund_received_ref` | Fund Received Ref | Data |  |  |
| `total_amount` | Total Deposit Amount | Currency |  | Y |
| `overhead_amount` | Overhead Amount | Currency |  | Y |
| `ecs_scheme_no` | ECS / Scheme No | Data |  |  |
| `bank_name` | Bank Name | Data |  | Y |
| `account_number` | Account Number | Data |  | Y |
| `ecs_date` | ECS Date | Table | Deposit Slip ECS Date |  |
| `idf_percentage` | (A) IDF % age | Float |  |  |
| `idf_amount` | IDF Amount | Currency |  |  |
| `dpf_credit_distributions` | (B) DPF Credit Distribution | Table | DPF Credit Distribution |  |
| `pdf_credit_distribution` | (C) PDF Credit Distribution | Table | PDF Credit Distribution |  |
| `staff_welfare_fund_percent` | (D) Staff Welfare Fund %age | Float |  |  |
| `staff_welfare_amount` | Staff Welfare Fund Amount | Currency |  |  |
| `student_welfare_fund_percent` | (E) Student Welfare Fund | Float |  |  |
| `student_welfare_fund` | Student Welfare Fund Copy | Data |  |  |
| `project_no` | Project No | Data |  |  |
| `project_account_balance` | Project Balance | Currency |  |  |
| `grand_total` | Grand Total | Currency |  |  |
| `overhead_source_head` | Overhead Source Head | Link | Budget Head |  |
| `fund_budget_breakup` | Fund Budget Breakup | Table | Project Received Budget |  |

## Role Delegation

Delegation of roles from one user to another for a time window, with status and revocation.

- Table: `tabRole Delegation`; module: Rndopsapp; rows at generation: 0
- Links to: User
- Child tables: roles → Role Delegation Role

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `delegator` | Delegator | Link | User | Y |
| `delegate` | Delegate | Link | User | Y |
| `roles` | Roles | Table | Role Delegation Role | Y |
| `from_datetime` | From Datetime | Datetime |  | Y |
| `to_datetime` | To Datetime | Datetime |  | Y |
| `reason` | Reason | Small Text |  | Y |
| `status` | Status | Select | Active, Revoked |  |
| `revoked_by` | Revoked By | Link | User |  |
| `revoked_at` | Revoked At | Datetime |  |  |

## Role Delegation Log

Log of actions taken under a role delegation (endpoint, document, workflow action).

- Table: `tabRole Delegation Log`; module: Rndopsapp; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `event` | Event | Data |  |  |
| `actual_user` | Actual User | Data |  |  |
| `delegator` | Delegator | Data |  |  |
| `delegated_roles` | Delegated Roles | Small Text |  |  |
| `delegation` | Delegation | Data |  |  |
| `endpoint` | Endpoint | Data |  |  |
| `ref_doctype` | Reference DocType | Data |  |  |
| `ref_name` | Reference Name | Data |  |  |
| `workflow_action` | Workflow Action | Data |  |  |
| `result` | Result | Select | Success, Failed |  |
| `message` | Message | Small Text |  |  |
| `ip_address` | IP Address | Data |  |  |
| `superseded` | Superseded | Check |  |  |

## Role Delegation Role

Child table of roles delegated.

- Table: `tabRole Delegation Role`; module: Rndopsapp ; child table; rows at generation: 0
- Links to: Role

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `role` | Role | Link | Role | Y |

## Salary Draft

Work-in-progress salary register of one month (one doc per YYYY-MM), saved before processing. Research and consultancy data are kept in separate JSON fields keyed by employee ID. Only stores the draft: it creates no payments, commits or Salary Staging.

- Table: `tabSalary Draft`; module: Rndopsapp; rows at generation: 1

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `salary_year_month` | Salary Year Month | Data |  | Y |
| `research_draft_data` | Research Draft Data | Long Text |  |  |
| `consultancy_draft_data` | Consultancy Draft Data | Long Text |  |  |
| `draft_data` | Old Combined Draft | Long Text |  |  |

## Salary Staging

Processed salary records of one month (doc name like 2026_november) waiting to be published to the Accounts Portal; each record in the salary_record JSON array is PENDING_PUBLISH or PUBLISHED. Created after the draft is processed, not by the draft.

- Table: `tabSalary Staging`; module: Rndopsapp; rows at generation: 10

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `salary_record` | Salary Record | JSON |  |  |

## sanction_sheet

Sanction sheet for a purchase (file number, head of account, funds allocated, balance) with items.

- Table: `tabsanction_sheet`; module: Rndopsapp; rows at generation: 175
- Child tables: table_bttk → p_11_item_table

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | sanction_sheet |  |
| `ss_file_number` | File Number | Data |  |  |
| `ss_applicant_name` | Applicant Name | Data |  |  |
| `ss_year_period_of_sanction` | Year/ Period of Sanction | Data |  |  |
| `ss_department_for_purchase` | Name of Department/ Centre placing indents for purchase | Data |  |  |
| `ss_account_head` | Head of account to which expenditure is debitable | Data |  |  |
| `ss_funding_agency` | Funding Agency | Data |  |  |
| `ss_funds_allocated` | Funds allocated under the head (INR) | Data |  |  |
| `ss_balance_available` | Balance available (exclusive of this sanction) (INR) | Data |  |  |
| `ss_actual_expenditure` | Actual expenditure under the head of account as on date (INR) | Data |  |  |
| `ss_name_of_firms` | Name of Firm | Small Text |  |  |
| `project_no` | Project Number | Data |  |  |
| `app_id` | Application ID | Data |  |  |
| `p11_no` | RDP11 Number | Data |  |  |
| `table_bttk` |  | Table | p_11_item_table |  |
| `ss_total_es_basic_value` | Total Estimated Basic Value | Data |  |  |
| `ss_pack_forward` | Add- Packing and Forwarding (including GST) | Data |  |  |
| `ss_freight` | Add- Freight | Data |  |  |
| `ss_other_charges` | Add- Other Charges (from applicant) | Data |  |  |
| `ss_grand_total` | Grand Total (Currency) | Data |  |  |
| `ss_other_charges_from` | Add- Other Charges (Currency) (from) | Data |  |  |
| `small_text_adcz` | Remarks | Small Text |  |  |
| `html_qjfs` |  | HTML | <li>Approved indent at A</li>, <li>Purchase Committee recommenddation at B</li> |  |
| `ss_warranty` | Warranty | Small Text |  |  |
| `ss_delivery` | Delivery | Small Text |  |  |
| `ss_payment` | Payment | Small Text |  |  |
| `additional_terms_and_conditions_if_any` | Additional Terms and Conditions (if any) | Small Text |  |  |
| `file_path` | Uploaded PO | Data |  |  |
| `check_the_below_declaration` | Check the declaration below | Check |  |  |
| `html_dqce` |  | HTML | <p>Purchase made under direct procurement of the purchase committee up to 10 lak |  |

## sanction_sheet_details_of_purchase

Details-of-purchase form linked to a sanction sheet; currently empty.

- Table: `tabsanction_sheet_details_of_purchase`; module: Rndopsapp; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | sanction_sheet_details_of_purchase |  |

## SCL Transaction Log

Child table log of special casual leave credits and usage (date, type, days, reference).

- Table: `tabSCL Transaction Log`; module: Rndopsapp ; child table; rows at generation: 2369

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `transaction_date` | Date | Date |  | Y |
| `transaction_type` | Type | Select | Credit, Deduction, Reversal | Y |
| `days` | Days | Int |  | Y |
| `reference_doctype` | Reference DocType | Data |  |  |
| `reference_name` | Reference Name | Data |  |  |
| `remarks` | Remarks | Data |  |  |

## Selection Candidate Details

Selected candidates from a selection committee report (SCR id, candidate, post, selection status, waitlist number).

- Table: `tabSelection Candidate Details`; module: Rndopsapp; rows at generation: 232

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `scr_id` | SCR Id | Data |  |  |
| `candidate_id` | Candidate ID | Int |  |  |
| `interview_id` | Interview ID | Data |  |  |
| `application_id` | Application ID | Int |  |  |
| `post_id` | Post ID | Data |  |  |
| `selection_status` | Selection Status | Data |  |  |
| `wl_number` | WL Number | Data |  |  |
| `candidate_name` | Candidate Name | Data |  |  |
| `candidate_surname` | Candidate Surname | Data |  |  |
| `father_name` | Father Name | Data |  |  |
| `gender` | Gender | Select | , Male, Female, Other |  |
| `marital_status` | Marital Status | Select | , Single, Married, Divorced, Widowed |  |
| `date_of_birth` | Date of Birth | Data |  |  |
| `citizenship` | Citizenship | Data |  |  |
| `phone_num` | Phone Number | Data |  |  |
| `email` | Email | Data |  |  |
| `permanent_address` | Permanent Address | Text |  |  |
| `correspondence_address` | Correspondence Address | Text |  |  |
| `educational_details_id` | Educational Details ID | Data |  |  |
| `employment_details_id` | Employment Details ID | Data |  |  |
| `basic_pay_recommended_by_committee` | Basic Pay Recommended by Committee | Data |  |  |
| `increment_by_committee` | Increment by Committee | Data |  |  |
| `duration_of_appointment_by_committee` | Duration of Appointment by Committee | Data |  |  |
| `hra_required_by_committee` | HRA Required by Committee | Data |  |  |
| `hra_amount_by_committee` | HRA Amount by Committee | Data |  |  |
| `medical_amount_by_committee` | Medical Amount by Committee | Data |  |  |
| `total_amount_by_committee` | Total Amount by Committee | Data |  |  |
| `justification_by_committee` | Justification by Committee | Text |  |  |
| `appointment_order_number` | Appointment Order Number | Data |  |  |
| `medical_report_number` | Medical Report Number | Data |  |  |
| `joining_report_number` | Joining Report Number | Data |  |  |

## Selection Committee Report

SCR: outcome of interviews for a recruitment, with project posts and selected candidates.

- Table: `tabSelection Committee Report`; module: Rndopsapp; rows at generation: 100
- Workflow: `Selection Committee Report Workflow`
- Links to: Department_prornd, Recruitment Adhoc Contractual, Workflow State
- Child tables: post_details → Unified Project Post Details

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Selection Committee Report |  |
| `interview_id` | Interview Id (Recruitment Ref) | Link | Recruitment Adhoc Contractual | Y |
| `recruitment_type` | Recruitment Type | Data |  |  |
| `project_name` | Project Name | Long Text |  |  |
| `project_number` | Project Number | Data |  |  |
| `upfa_department` | Department | Link | Department_prornd |  |
| `principal_investigator` | Principal Investigator Webmail | Data |  |  |
| `sponsoring_agency` | Sponsoring Agency | Data |  |  |
| `date_of_interview` | Date of Interview | Date |  |  |
| `post_details` | Post Details | Table | Unified Project Post Details |  |
| `total_posts` | Total Posts | Int |  |  |
| `candidates` | Candidates Data  | JSON |  |  |
| `committee_members` | Committee Members | JSON |  |  |
| `attendance_report` | Upload Attendance Report | Attach |  |  |
| `chk_original_attendance` | Original Attendance Report | Check |  |  |
| `chk_printout_scr` | Printout of Selection Committee Report | Check |  |  |
| `send_to_director` | Send for Director Approval | Check |  |  |
| `director_signed_pdf` | Director Signed PDF | Attach |  |  |

## Settlement Accounts

Child table of account heads and amounts for a PO commit adjustment.

- Table: `tabSettlement Accounts`; module: Rndopsapp ; child table; rows at generation: 3
- Links to: Budget Head

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `account_head` | Account Head | Link | Budget Head | Y |
| `amount` | Amount | Currency |  | Y |
| `particulars` | Particulars | Small Text |  |  |

## special_leave_balance

Per-employee special casual leave balance by year (credited, used, available).

- Table: `tabspecial_leave_balance`; module: Rndopsapp; rows at generation: 1136
- Links to: User
- Child tables: scl_log → SCL Transaction Log

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `employee` | Employee | Link | User | Y |
| `year` | Year | Int |  | Y |
| `total_credited` | Total Credited | Int |  |  |
| `utilized_balance` | Utilized Balance | Int |  |  |
| `available_balance` | Available Balance | Int |  |  |
| `last_credit_date` | Last Credit Date | Date |  |  |
| `scl_log` | SCL Log | Table | SCL Transaction Log |  |

## Staff Activity Log

One row per workflow action a staff user took on a form (user = full email ID such as mks@iitg.ac.in, doctype_name = form type, document_name, action = Submit/Approve/Forward/Reject, from_state, to_state, time in queue). Count rows or distinct document_name per user to see how many forms someone processed.

- Table: `tabStaff Activity Log`; module: Rndopsapp; rows at generation: 4965
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `user` | User | Link | User | Y |
| `timestamp` | Timestamp | Datetime |  | Y |
| `doctype_name` | Form Type | Data |  | Y |
| `document_name` | Document Name | Data |  | Y |
| `form_category` | Form Category | Select | , Purchase, Financial, Project, HR / Staff, Deposits, Travel, IPR, Other |  |
| `from_state` | From State | Data |  |  |
| `to_state` | To State | Data |  |  |
| `action` | Action | Select | , Submit, Approve, Forward, Reject |  |
| `time_in_queue` | Time in Queue (hrs) | Float |  |  |
| `project_no` | Project No | Data |  |  |

## standerdized_purchase

Standardized purchase request from an ICSS with its items.

- Table: `tabstanderdized_purchase`; module: Rndopsapp; rows at generation: 15
- Workflow: `standerdized_purchase Workflow`
- Links to: Indent Cum Sanction Sheet, Project Registration, Workflow State
- Child tables: details_of_items_to_be_purchased → ICSS Indent Cum Sanction Sheet Item

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | standerdized_purchase |  |
| `indent_cum_sanction_sheet_id` | Indent Cum Sanction Sheet ID | Link | Indent Cum Sanction Sheet | Y |
| `project_no` | Project Number | Data |  |  |
| `project_ref` | Project Reference | Link | Project Registration |  |
| `indent_type` | Indent Type | Data |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `sp_manufacturer_name` | Manufacturer Name | Data |  |  |
| `sp_reasons_not_accept` | Reasons for not accepting other make or model | Small Text |  |  |
| `details_of_items_to_be_purchased` | Details of Items to be purchased | Table | ICSS Indent Cum Sanction Sheet Item |  |
| `sp_total_basic_value` | Total Estd. Basic Value | Data |  |  |
| `sp_pack_and_frwd` | Add: Packing and Forwarding | Data |  |  |
| `sp_freight` | Add: Freight | Data |  |  |
| `sp_other_charges` | Add: Other Charges | Data |  |  |
| `sp_grand_total` | Grand Total | Data |  |  |
| `sp_mode_of_payment` | Mode of Payment | Data |  |  |
| `sp_delivery_period` | Delivery Period | Data |  |  |
| `sp_warranty` | Warranty | Data |  |  |
| `sp_supplier_name_address` | Supplier Name & Address | Data |  |  |
| `sp_supplier_email` | Supplier Email Id | Data |  |  |
| `sp_contact_number` | Intender Contact Number | Data |  |  |
| `were_the_above_items_sanctioned_by_the_funding_agency` | Were the above items sanctioned by the funding agency | Select | , Yes, No |  |
| `sp_original_puchase_order` | Upload Original Purchase Order(s) | Attach |  |  |
| `attach_ykvy` |  | Attach |  |  |
| `sp_dec_1` |  For non sanctioned item, the PI will be responsible for any financial obligations that may arise. | Check |  |  |
| `sp_dec_2` |  All prices/ amounts mentioned in the form are in India Rupee (INR). | Check |  |  |
| `sp_dec_3` | Standerdised Item(s) | Check |  |  |
| `sp_dec_4` |  | HTML | <p>Certified that the items indented are standardized items/spare parts found to |  |

## T Testing Deposit Slip

Testing/trial deposit slip with GST split.

- Table: `tabT Testing Deposit Slip`; module: Rndopsapp; rows at generation: 3
- Links to: Budget Head, Project Registration, User
- Child tables: ecs_dates → Deposit Slip ECS Date, fund_budget_breakup → Project Received Budget

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `project_title` | Project Title | Link | Project Registration |  |
| `principal_investigator` | Principal Investigator | Link | User |  |
| `client` | Client | Data |  |  |
| `gstin_of_funding_agency` | Funding Agency | Data |  |  |
| `ecs_ac_no` | ECS A/C No. | Data |  |  |
| `ecs_dates` | ECS Dates | Table | Deposit Slip ECS Date |  |
| `bank` | Bank | Data |  |  |
| `amount_inclusive_of_gst` | Amount Inclusive of GST | Currency |  |  |
| `cgst_9` | CGST @9% | Currency |  |  |
| `sgst_9` | SGST @9% | Currency |  |  |
| `consultancy_fee_x` | Consultancy Fee X | Currency |  |  |
| `overhead_multiplier` | Overhead Multiplier | Float |  |  |
| `overhead_label` | Overhead Label | HTML |  |  |
| `overhead_amount` | Overhead Amount | Currency |  |  |
| `idf_t_testing_fee` | (a.) IDF | Data |  |  |
| `dpf_t_testing_fee` | (b.) DPF/CE | Data |  |  |
| `staff_welfare_t_testing_fund` | (c.) Staff Welfare fund | Data |  |  |
| `student_welfare_t_testing_fund` | (d.) Student Welfare fund | Data |  |  |
| `total_gst` | Total GST | Currency |  |  |
| `total_budget` | Total Budget | Currency |  |  |
| `fund_received_ref` | Fund Received Ref | Data |  |  |
| `overhead_source_head` | Overhead Source Head | Link | Budget Head |  |
| `gst_source_head` | GST Source Head | Link | Budget Head |  |
| `fund_budget_breakup` | Fund Budget Breakup | Table | Project Received Budget |  |

## TA DA Journey Particular

Child table of journeys (stations, dates, mode, fare) on a TA/DA settlement.

- Table: `tabTA DA Journey Particular`; module: Rndopsapp ; child table; rows at generation: 190

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `departure_station` | Departure Station | Data |  |  |
| `departure_date` | Departure Date | Date |  |  |
| `arrival_station` | Arrival Station | Data |  |  |
| `arrival_date` | Arrival Date | Date |  |  |
| `mode_of_journey` | Mode of Journey | Select | Road, Rail, Air, Other |  |
| `mode_of_journey_other` | Specify Other Mode | Data |  |  |
| `fare` | Fare (in INR) | Currency |  |  |
| `ticket_pnr_no` | Ticket/PNR No. | Data |  |  |

## TA DA Local Conveyance Particular

Child table of local conveyance trips (date, from, to, km, fare).

- Table: `tabTA DA Local Conveyance Particular`; module: Rndopsapp ; child table; rows at generation: 230

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `conveyance_date` | Date | Date |  |  |
| `conveyance_time` | Time | Time |  |  |
| `from_location` | From | Data |  |  |
| `to_location` | To | Data |  |  |
| `distance_traveled_km` | Distance Traveled (in Kms) | Float |  |  |
| `mode_of_journey` | Mode of Journey | Select | Road, Rail, Other |  |
| `mode_of_journey_other` | Specify Other Mode | Data |  |  |
| `fare` | Fare (in INR) | Currency |  |  |

## TA DA Other Expense

Child table of other travel expenses with proof.

- Table: `tabTA DA Other Expense`; module: Rndopsapp ; child table; rows at generation: 122

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `ta_da_expense_type_other_expense` | Expense Type | Select | Registration Fee, Hotel/Lodging Charges, Food Charges, Other Charges |  |
| `ta_da_amount_other_expense` | Amount (INR) | Currency |  |  |
| `ta_da_proof_other_expense` | Proof | Attach |  |  |

## TA DA Settlement

Settlement of travel allowance/daily allowance against an approved Travel application.

- Table: `tabTA DA Settlement`; module: Rndopsapp; rows at generation: 92
- Workflow: `TA_DA_settlement_workflow`
- Links to: Travel, Workflow State
- Child tables: ta_da_journey_particulars_table → TA DA Journey Particular, ta_da_local_conveyance_table → TA DA Local Conveyance Particular, ta_da_other_expenses_p → TA DA Other Expense, ta_da_supporting_docs → TA DA Supporting Document

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | TA DA Settlement |  |
| `ta_da_travel_application` | Select Travel Application | Link | Travel |  |
| `ta_da_account_head` | Account Head from Travel | Data |  |  |
| `ta_da_name` | Name | Data |  |  |
| `webmail_id` | Webmail Id | Data |  |  |
| `ta_da_designation` | Designation | Data |  |  |
| `ta_da_department_section` | Department/Section | Data |  |  |
| `ta_da_employee_number` | Employee Number | Data |  |  |
| `project_no` | Project Number | Data |  |  |
| `ta_da_contact` | Contact No. | Data |  |  |
| `ta_da_ifsc_code` | IFSC Code | Data |  |  |
| `ta_da_scale_of_pay` | Scale Of Pay | Int |  |  |
| `ta_da_bank_account_number` | Bank account number | Data |  |  |
| `ta_da_bank_account_holder` | Bank Account Holder's Name | Data |  |  |
| `ta_da_purpose_of_journey` | Purpose of Journey | Small Text |  |  |
| `ta_da_journey_particulars` | Particulars of Journey Used (From Station to Station) | Select | Yes, No |  |
| `ta_da_journey_particulars_table` | Particulars of Journey Used (from Station to Station) | Table | TA DA Journey Particular |  |
| `ta_da_local_conveyance_used` | Particulars of Local Conveyance Used | Select | Yes, No |  |
| `ta_da_local_conveyance_table` | Particulars of Local Conveyance Used | Table | TA DA Local Conveyance Particular |  |
| `ta_da_other_expenses_p` | Other Expenses | Table | TA DA Other Expense |  |
| `ta_da_total_claimed` | Total Amount Claimed (INR) | Currency |  |  |
| `ta_da_advance_taken` | Advance Taken (INR) | Currency |  |  |
| `ta_da_net_claimed` | Net Amount Claimed (INR) | Currency |  |  |
| `ta_da_additional_comment` | Comment, If any | Small Text |  |  |
| `ta_da_supporting_docs` |  | Table | TA DA Supporting Document |  |
| `submission_instructions_html` | Submission Instructions | HTML | <div><strong style="display:block;font-size:13px;font-weight:800;text-transform: |  |
| `ta_da_check` | Distances shown are correct | Check |  |  |
| `ta_da_entitled_class` | Traveled in entitled class | Check |  |  |
| `ta_da_shortest_route` | Journey by shortest route | Check |  |  |
| `ta_da_not_paid_elsewhere` | Claim not paid elsewhere | Check |  |  |
| `boarding_and_lodging_status` | Boarding and Lodging Status | Select | , I was treated as a guest of a Government / an Institution and was allowed free | Y |
| `ta_da_free_transport` | Free Transport Availed | Select | , I have availed any free transport of this Institute or anyone else for the jou | Y |
| `applicant_category` | Applicant Category | Data |  |  |
| `railways_air_steamer_busfare` | Railways/Air/Steamer/Bus Fare (in INR) | Currency |  |  |
| `road_mileage` | Road Mileage (in INR) | Currency |  |  |
| `local_conveyance` | Local Conveyance (in INR ) | Currency |  |  |
| `food_charges` | Food Charges (in INR) | Currency |  |  |
| `cccommodation_charges` | Accommodation Charges (in INR) | Currency |  |  |
| `registration_fee_other` | Registration Fee & Other (in INR) | Currency |  |  |
| `total_admissible_amount` | Total Admissible Amount (in INR) | Currency |  |  |
| `less_advance_paid_to_applicant` | Less: Advance paid to applicant (in INR) | Currency |  |  |
| `net_amount` | Net Amount (in INR) | Currency |  |  |

## TA DA Supporting Document

Child table of supporting files for a TA/DA settlement.

- Table: `tabTA DA Supporting Document`; module: Rndopsapp ; child table; rows at generation: 81

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `file_description` | Document Description | Small Text |  |  |
| `supporting_file` | Upload File | Attach |  |  |

## Temporary Advance

Application for a temporary cash advance against a project, to be settled by an Advance Settlement.

- Table: `tabTemporary Advance`; module: Rndopsapp; rows at generation: 33
- Workflow: `Temp_Adv_Workflow_Through_Rest_API`
- Links to: User, Workflow State

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Temporary Advance |  |
| `applying_for_select` | Are you applying this for someone else? | Select | , Yes, No |  |
| `advance_for_id` | Webmail Id | Link | User |  |
| `advance_for_department` | Department | Data |  |  |
| `advance_for_designation` | Designation  | Data |  |  |
| `other_applicant_category` | Other Applicant Category (Empclass) | Data |  |  |
| `applicant_webmail` | Webmail Id | Link | User |  |
| `applicant_department` | Department | Data |  |  |
| `applicant_designation` | Designation | Data |  |  |
| `applicant_category` | Applicant Category (Empclass) | Data |  |  |
| `pi_mentor_user` | PI/Mentor User | Link | User |  |
| `account` | Account Holder Name | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `bank_account_number` | Bank Account Number | Data |  |  |
| `ifsc_code` | IFSC Code | Data |  |  |
| `project_code` | Project Code | Data |  |  |
| `project_name` | Project Name | Long Text |  |  |
| `account_head` | Account Head | Data |  | Y |
| `amount` | Amount | Currency |  |  |
| `amount_in_words` | Amount in words | Data |  |  |
| `justification` | Purpose/ Justification | Small Text |  |  |
| `documents` | Supporting documents | Attach |  |  |
| `comments` | Comments | Small Text |  |  |
| `declaration_settlement` | I am aware of the rule that temporary advance should be settled within 45 days from the date the advance amount is transferred. | Check |  |  |
| `declaration_rate_contract` | Declaration Rate Contract | Check |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## test read

Scratch test DocType; ignore.

- Table: `tabtest read`; module: Rndopsapp

| Field | Label | Type | Options | Req |
|---|---|---|---|---|

## Top Up Fellowship

Application for top-up fellowship for students under a project, with a student table.

- Table: `tabTop Up Fellowship`; module: Rndopsapp; rows at generation: 48
- Workflow: `topup_fellowship_workflow`
- Links to: Budget Head, Workflow State
- Child tables: students → Top Up Fellowship Student

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Top Up Fellowship |  |
| `students` | Students | Table | Top Up Fellowship Student | Y |
| `project_no` | Project Number | Data |  | Y |
| `project_title` | Project Title | Long Text |  |  |
| `account_head` | Account Head | Link | Budget Head | Y |
| `pi_webmail` | Webmail ID of Supervisor / Faculty Adviser | Data |  |  |
| `coordinating_pi_webmail` | Webmail ID of the PI / Coordinating Faculty of the Project / Course | Data |  |  |
| `send_to_faculty_admission` | Send to Faculty Admission | Check |  |  |
| `faculty_admission_pdf` | Faculty Admission Signed PDF | Attach |  |  |
| `checkbox1` | I hereby promise that I will perform the assigned teaching assistantship duty by the Department / Center without any compromise.  | Check |  |  |
| `checkbox2` | I will ensure that there will not be any compromise in my academic and research performance.  | Check |  |  |
| `checkbox3` | This part-time employment can be cancelled by the competent authority without giving any notice period.  | Check |  |  |

## Top Up Fellowship Student

Child table of students (roll number, programme, period, hours/month) on a Top Up Fellowship.

- Table: `tabTop Up Fellowship Student`; module: Rndopsapp ; child table; rows at generation: 60
- Links to: Department_prornd, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `email_of_student` | Email of the Student | Link | User | Y |
| `name_of_the_student` | Name of the Student | Data |  |  |
| `roll_number` | Roll Number | Data |  |  |
| `dept_centre` | Department / Centre | Link | Department_prornd |  |
| `programme` | Programme | Data |  |  |
| `contact_number` | Contact Number | Data |  |  |
| `period_from` | Period From | Date |  |  |
| `period_to` | Period To | Date |  |  |
| `hours_per_month` | Hours / Month | Int |  |  |
| `rate_per_hour` | Rate / Hour (100-1000) | Int |  |  |
| `stipend_or_scholarship` | Stipend or Scholarship? | Select | , Yes, No | Y |
| `total_amount_per_month` | Grand Total Amount | Currency |  |  |
| `account_holder_name` | Account Holder Name | Data |  |  |
| `account_number` | Bank Account No. | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `ifsc` | IFSC Code | Data |  |  |
| `branch_code` | Bank Branch Code | Data |  |  |

## Travel

Travel application (project, account head, purpose, journey details) with its workflow.

- Table: `tabTravel`; module: Rndopsapp; rows at generation: 196
- Workflow: `Travel_Workflow`
- Links to: Budget Head, Department_prornd, Project Registration, User, Workflow State

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `workflow_state` | Workflow State | Link | Workflow State |  |
| `amended_from` | Amended From | Link | Travel |  |
| `if_traveler` | Applying for self or other?  | Select | , Self, Other |  |
| `travel_other_pi` | Is this travel charged to another PI's project? | Select | , Self, Other |  |
| `travel_other_pi_id` | Other PI Webmail Id | Link | User |  |
| `travel_head_approver_id` | Head Approver (funding PI dept) | Link | User |  |
| `travel_project_title` | Project Title | Link | Project Registration |  |
| `travel_project_number` | Project Number | Data |  |  |
| `webmail_id_travel` | webmail_Id | Link | User |  |
| `applicant_name_travel` | Name of the Applicant | Data |  |  |
| `designation_travel` | Designation of the applicant | Data |  |  |
| `department_travel` | Department | Link | Department_prornd |  |
| `traveler_webmail_id` | Traveler Webmail Id | Link | User |  |
| `other_traveler` | Name of the traveler | Link | User |  |
| `other_traveler_address` | Designation and full address of traveler | Data |  |  |
| `visit_type_travel` | Type Of Visit | Select | , Conference, Field Visit, Other |  |
| `specify_type_of_visit` | Specify Type of Visit | Data |  |  |
| `nature_of_travel` | Nature of Travel | Select | , Local, National, International |  |
| `venue_address` | Venue / Address of Visit | Small Text |  |  |
| `organizing_authority` | Organizing Authority | Small Text |  | Y |
| `purpose_of_visit` | Purpose of Visit | Small Text |  |  |
| `from_date` | From Date | Date |  | Y |
| `to_date` | To Date | Date |  | Y |
| `travel_financial_assistance` | Do you require financial assistance? | Select | , Yes, No | Y |
| `do_you_need_advance` | Do you need Advance? | Select | , Yes, No |  |
| `account_head` | Account Head | Link | Budget Head |  |
| `bank_account_holder` | Bank Account Holder's Name | Data |  |  |
| `bank_account_number` | Bank account number | Data |  |  |
| `ifsc_code` | IFSC Code | Data |  |  |
| `travel_mode_of_travel` | Mode of Travel | Select | By Air, By Train, By Road |  |
| `est_travel_amt` | Travel Estimate | Currency |  |  |
| `est_reg_amt` | Registration Fee | Currency |  |  |
| `est_accom_amt` | Accommodation + Food | Currency |  |  |
| `est_other_amt` | Any other | Currency |  |  |
| `total_estimate` | Total Estimate | Currency |  |  |
| `est_travel_file` | Travel Attachment | Attach |  |  |
| `est_reg_file` | Registration Attachment | Attach |  |  |
| `est_accom_file` | Accommodation Attachment | Attach |  |  |
| `est_other_desc` | Specify Other | Data |  |  |
| `est_validation_html` | Validation Message | HTML |  |  |
| `travel_special_casual_leave` | Special Casual Leave (R&D Section) | Select | , Required, Not Required |  |
| `travel_leave_from_date` | Leave Period – From Date | Date |  |  |
| `travel_leave_to_date` | Leave Period – To Date | Date |  |  |
| `travel_supporting_documents` | Supporting Documents | Attach |  |  |
| `travel_leave_balance_html` | Leave Balance | HTML | <div style="border:1px solid #d1d8dd; padding:10px; border-radius:6px;">,     <s |  |
| `station_leave_required` | Station Leave Required | Select | , Required, Not Required |  |
| `travel_station_leave_from_date` | Station Leave From Date | Date |  |  |
| `travel_station_leave_to_date` | Station Leave To Date | Date |  |  |
| `travel_station_leave_from_session` | Station Leave (From Session) | Select | Full Day, Forenoon, Afternoon |  |
| `travel_station_leave_to_session` | Station Leave (To Session) | Select | Full Day, Forenoon, Afternoon |  |
| `travel_additional_responsibility` | Examples include HOD, HOC, HOS, Warden, Chairman of a Committee, or similar roles. | Select | Yes, No |  |
| `travel_additional_responsibility_details` | Please provide details of the position(s) held | Small Text |  |  |
| `selection_arrangement` | Is Arrangement done? | Select | , Yes, No |  |
| `travel_classes_arrangement` | Number of Classes | Int |  |  |
| `travel_comment_if_any` | Additional Remarks (if any) | Small Text |  |  |
| `upload_supporting_docs` | Upload any supporting documents | Attach |  |  |
| `travel_declaration_text` | Declaration Text | HTML | <p>, I hereby certify that my participation in the above-mentioned, conference/w |  |
| `travel_declaration_accepted` | I hereby accept and agree to the above declaration | Check |  |  |
| `director_signed_pdf` | Director Signed PDF | Attach |  |  |
| `workflow_state` | Workflow State | Link | Workflow State |  |

## UC Request

Request for a Utilization Certificate for a project and funding agency.

- Table: `tabUC Request`; module: Rndopsapp; rows at generation: 0
- Workflow: `uc_request_workflow`
- Links to: Department_prornd, Project Registration, User, fundingagency_

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | UC Request |  |
| `project_id` | Select Project | Link | Project Registration | Y |
| `project_no` | Project No. | Data |  |  |
| `project_title` | Project Title | Small Text |  |  |
| `principal_investigator_name` | Principal Investigator | Data |  |  |
| `pi_webmail` | PI Webmail | Link | User |  |
| `implementation_department` | Department / Centre | Link | Department_prornd |  |
| `funding_agency` | Funding Agency ID | Link | fundingagency_ |  |
| `funding_agency_name` | Funding Agency | Data |  |  |
| `funding_agency_scheme` | Research Scheme | Small Text |  |  |
| `sanctioned_letter_no` | Sanctioned Letter No. | Data |  |  |
| `sanctioned_letter_date` | Date of Sanctioned Letter | Date |  |  |
| `prj_start_date` | Project Start Date | Date |  |  |
| `prj_end_date` | Project End Date | Date |  |  |
| `pi_name` | Name of the applicant | Small Text |  |  |
| `uc_type` | Select UC Type | Select | , Revised UC, Intermediate UC, Final UC, Audited UC | Y |
| `total_sanction_amount` | Total Sanctioned Amount | Float |  |  |
| `prev_uc` | Upload Previous UC (if applicable) | Attach |  |  |
| `uc_format` | Upload Format (if applicable) | Attach |  |  |
| `uc_comment_if_any` | Comment, If any | Small Text |  |  |
| `staff_prepared_uc` | UC Prepared by R&D Office | Attach |  |  |
| `staff_remarks` | R&D Office Remarks | Small Text |  |  |
| `pi_verified_by` | Verified by PI | Link | User |  |
| `pi_verified_on` | Verified by PI On | Datetime |  |  |
| `hos_printed_on` | Sent to Registrar On | Datetime |  |  |
| `registrar_signed_uc` | Registrar Verified UC (Signed Copy) | Attach |  |  |
| `workflow_state` | Workflow State | Data |  |  |

## Unified Project Post Details

Child table of posts (designation, vacancies, pay, HRA, duration, qualification) on recruitment and selection reports.

- Table: `tabUnified Project Post Details`; module: Rndopsapp ; child table; rows at generation: 307
- Links to: Designation_prornd

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `upfa_designation` | Project Staff Designation | Link | Designation_prornd |  |
| `upfa_vacancies` | Number of Vacancies | Int |  |  |
| `upfa_basic_pay` | Basic Pay Recommended | Currency |  |  |
| `upfa_hra_percent` | HRA Percentage | Select | , 10%, 18%, 16%, 20% |  |
| `upfa_medical_required` | Medical Required | Check |  |  |
| `upfa_total_amount` | Total Amount | Currency |  |  |
| `month_days` | Month or Days | Select | , Month, Days |  |
| `upfa_duration_months` | Duration  | Int |  |  |
| `upfa_qualification` | Qualification | Small Text |  |  |
| `upfa_justification` | Justification | Small Text |  |  |

## Unified Selection Committee Member

Child table of selection committee members on a recruitment.

- Table: `tabUnified Selection Committee Member`; module: Rndopsapp ; child table; rows at generation: 182
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `webmail_id__email` | Webmail ID / Email | Link | User |  |
| `upfa_member_name` | Name | Data |  |  |
| `upfa_member_designation` | Designation | Select | , PI & Convener, Expert Member, External Expart |  |

## Universal Address__

Child table of addresses on a Universal Registration.

- Table: `tabUniversal Address__`; module: Rndopsapp ; child table; rows at generation: 345

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `address_type_u_r` | Address Type  | Select | , Permanent, Present |  |
| `address_line_1_u_r` | House/Building  | Data |  |  |
| `address_line_2_u_r` | Street/Locality  | Data |  |  |
| `landmark_u_r` | Landmark | Data |  |  |
| `pincode_u_r` | PIN Code | Data |  |  |
| `district_u_r` | District | Data |  |  |
| `city_u_r` | City | Data |  |  |
| `state_u_r` | State | Data |  |  |

## Universal Bank Details__

Child table of bank accounts on a Universal Registration; sensitive.

- Table: `tabUniversal Bank Details__`; module: Rndopsapp ; child table; rows at generation: 201

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `beneficiary_name_u_r` | Beneficiary Name | Data |  |  |
| `account_number_u_r` | Account Number | Data |  |  |
| `confirm_account_number_u_r` | Confirm Account No. | Data |  |  |
| `ifsc_code_u_r` | IFSC Code | Data |  |  |
| `bank_name_u_r` | Bank Name | Data |  |  |
| `branch_name_u_r` | Branch Name | Data |  |  |
| `bank_city_u_r` | City | Data |  |  |
| `bank_state_u_r` | State | Data |  |  |
| `account_type_u_r` | Account Type | Select | , Savings, Current, Salary |  |
| `attachment_u_r` | Cancelled Cheque | Attach |  |  |
| `bank_passbook_front_page_u_r` | Bank Passbook Front Page | Attach |  |  |

## Universal Documents__

Child table of identity/other documents on a Universal Registration.

- Table: `tabUniversal Documents__`; module: Rndopsapp ; child table; rows at generation: 501

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `document_name_u_r` | Document Name | Data |  |  |
| `document_type_u_r` | Document Type | Select | , Identity, Legal, Tax, Certificate, Experience |  |
| `id_number_u_r` | ID Number | Data |  |  |
| `file_u_r` | Document File | Attach |  |  |
| `expiry_date_u_r` | Expiry Date | Date |  |  |

## Universal Registration__

Registration profile of an external user (person/organization) with address, qualifications and experience.

- Table: `tabUniversal Registration__`; module: Rndopsapp; rows at generation: 230
- Links to: Universal User__, fundingagency_
- Child tables: institution_details_u_r → Institution Details, address_details → Universal Address__, qualifications_u_r → Personal Qualification__, experiences_u_r → Personal Experience__, org_address_details_u_r → Universal Address__, bank_details_u_r → Universal Bank Details__, uploaded_documents_u_r → Universal Documents__

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Universal Registration__ |  |
| `profile_type_u_r` | Profile Type | Select | , Individual (For Honorarium), Organization, PI / Co-PI (External only) | Y |
| `organization_sub_type_u_r` | Org Sub-Type | Select | , Vendor, Company, Funding Agency, Govt Body, Local Supplier, Principle Supplier |  |
| `universal_user_u_r` | Universal User | Link | Universal User__ |  |
| `full_name_u_r` | Full Name | Data |  |  |
| `guardian_name_u_r` | Parent/Guardian | Data |  |  |
| `dob_u_r` | Date of Birth | Date |  |  |
| `gender_u_r` | Gender | Select | , Male, Female, Other |  |
| `nationality_u_r` | Nationality | Data |  |  |
| `mobile_number_u_r` | Mobile Number | Phone |  |  |
| `same_as_mobile_number_u_r` | WhatsApp No. Same as mobile number. | Check |  |  |
| `whatsapp_number_u_r` | Whatsapp Number | Phone |  |  |
| `alternate_mobile_number_u_r` | Alternate Mobile Number | Phone |  |  |
| `email_address_u_r` | Official Email Address | Data |  |  |
| `institution_details_u_r` | Institution Details | Table | Institution Details |  |
| `address_details` | Addresses | Table | Universal Address__ |  |
| `qualifications_u_r` | Qualifications | Table | Personal Qualification__ |  |
| `experiences_u_r` | Experience | Table | Personal Experience__ |  |
| `org_name_u_r` | Organization Name | Data |  |  |
| `est_date_u_r` | Incorporation Date | Data |  |  |
| `nature_of_business_u_r` | Nature of Business | Small Text |  |  |
| `website_u_r` | Website | Data |  |  |
| `contact_person_u_r` | Contact Person Name | Data |  |  |
| `contact_designation` | Contact Designation | Data |  |  |
| `email_oraganization__contact_person_u_r` | Email (Oraganization / Contact Person) | Data |  |  |
| `org_contact_number_u_r` | Contact Phone | Data |  |  |
| `organization_mobile_number_u_r` | Mobile Number | Phone |  |  |
| `org_address_details_u_r` | Registered Address | Table | Universal Address__ |  |
| `type_of_business_u_r` | Type of Business | Select | , Supply, Works, Service, Others |  |
| `other_business_type_u_r` | Other Business | Data |  |  |
| `nature_of_org` | Nature of Org | Select | , Proprietorship, Partnership, Company Registered |  |
| `pan_number_org_u_r` | PAN Number (Org.) | Data |  |  |
| `gst_status_u_r` | GST Status | Select |  |  |
| `other_registration_u_r` | Other Registration | Data |  |  |
| `bank_details_u_r` | Bank Details | Table | Universal Bank Details__ |  |
| `uploaded_documents_u_r` | Identity & Credential Documents | Table | Universal Documents__ |  |
| `decl_info_true_u_r` | Info Declaration | Check |  |  |
| `signatory_name_u_r` | Signatory Name | Data |  |  |
| `signatory_designation_u_r` | Designation | Attach Image |  |  |
| `date_of_signing_u_r` | Date of Signing | Date |  |  |
| `naming_series` | Naming Series | Select | UNIREG-.##### | Y |
| `funding_agency_u_r` |  | Link | fundingagency_ |  |

## Universal User__

Login identity for Universal Registration users (email, username, password hash); sensitive.

- Table: `tabUniversal User__`; module: Rndopsapp; rows at generation: 32

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `full_name_u_r` | Full Name | Data |  | Y |
| `email_u_r` | Email Address | Data |  | Y |
| `profile_type_u_r` | Profile Type | Select | Individual, Organization |  |
| `username_u_r` | Username | Data |  |  |
| `is_email_verified_u_r` | Is Email Verified | Check |  |  |
| `password_hash_u_r` | Password Hash | Data |  |  |
| `password_salt_u_r` | Password Salt | Data |  |  |
| `password_set_on_u_r` | Password Set On | Datetime |  |  |
| `is_password_set_u_r` | Is Password Set | Check |  |  |
| `auth_user_id_u_r` | Auth User ID | Data |  |  |
| `status_u_r` | Account Status | Select | Active, Inactive, Suspended |  |
| `is_auth_enabled_u_r` | Is Auth Enabled | Check |  |  |
| `auth_created_on_u_r` | Auth Created On | Datetime |  |  |
| `created_by_ip_u_r` | Created By IP | Data |  |  |
| `last_login_at_u_r` | Last Login At | Datetime |  |  |
| `mobile_number_u_r` | Mobile Number | Phone |  |  |

## User Delegation

Delegation of a user's approval work to another user, by scope (projects/applications) and validity dates.

- Table: `tabUser Delegation`; module: Rndopsapp; rows at generation: 32
- Links to: User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `delegator_user` | Delegator User | Link | User | Y |
| `delegate_user` | Delegate User | Link | User | Y |
| `enabled` | Enabled | Check |  |  |
| `delegation_type` | Delegation Type | Select | View Only, View and Edit, Workflow Action, Specific Application | Y |
| `scope_type` | Scope Type | Select | all, project, application | Y |
| `valid_from` | Valid From | Datetime |  |  |
| `valid_to` | Valid To | Datetime |  |  |
| `project_names` | Project Names (JSON) | Long Text |  |  |
| `applications` | Applications (JSON) | Long Text |  |  |
| `allowed_doctypes` | Allowed Application Types (JSON) | Long Text |  |  |
| `revoked_at` | Revoked At | Datetime |  |  |
| `revoked_by` | Revoked By | Link | User |  |
| `remarks` | Remarks | Small Text |  |  |

## Utility Access

Child table of pages/utilities a user or class can access.

- Table: `tabUtility Access`; module: Rndopsapp ; child table; rows at generation: 0
- Links to: Module Def

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `utility_name` | Page Name | Data |  |  |
| `module_name_rndops` | Module Name | Link | Module Def |  |
| `utility_type` | Utility Type | Select | , utilities, staff, travel, advance, purchase, projects, recruitment, upload, Mo |  |
| `page_url` | Page URL | Data |  |  |
| `is_assigned` | Is Assigned | Check |  |  |
| `utility_description` | Utility Description | Small Text |  |  |

## Utility Assignment

Assigns utilities (pages) to a user, employee class, or role profile.

- Table: `tabUtility Assignment`; module: Rndopsapp; rows at generation: 0
- Links to: EmployeeClass_prornd, User
- Child tables: utilities → Utility Access

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `assignment_type` | Assignment Type | Select | Select, Employee Class based, Profile based, Employee ID based |  |
| `user` | User | Link | User |  |
| `employee_class` | Employee Class | Link | EmployeeClass_prornd |  |
| `role_profile` | Role Profile | Select | , All_ProRnd_User, Senior Staff, System Manager, Independent Researcher, Permane |  |
| `user_full_name` | Name | Read Only |  |  |
| `user_department` | Department | Read Only |  |  |
| `user_designation` | Designation | Read Only |  |  |
| `utilities` | Utilities | Table | Utility Access |  |
| `update_assignments_button` | Update Assignments | Button |  |  |

## Vendor Payment

Application to pay a vendor (bank details, bills, committee); currently empty.

- Table: `tabVendor Payment`; module: Rndopsapp; rows at generation: 0
- Child tables: table_icoa → Particulars of Items VP, committee_members → committee_members_VP

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `amended_from` | Amended From | Link | Vendor Payment |  |
| `webmail_id` | Webmail Id | Data |  |  |
| `department` | Department | Data |  |  |
| `designation` | Designation | Data |  |  |
| `acc_holder_name` | Account Holder Name | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `bank_acc_number` | Bank Account Number | Data |  |  |
| `ifsc_code` | IFSC Code | Data |  |  |
| `project_number` | Project Number | Data |  |  |
| `project_name` | Project Name | Data |  |  |
| `account_head` | Account Head | Data |  |  |
| `date` | Date | Date |  |  |
| `invoice_bill_no` | Invoice / Bill No. | Data |  |  |
| `name_of_vendor` | Name of Vendor | Data |  |  |
| `gst_no` | GST No. | Data |  |  |
| `table_icoa` | Particulars / Services  | Table | Particulars of Items VP |  |
| `total_amt` | Total Amount | Data |  |  |
| `committee_members` |  | Table | committee_members_VP |  |
| `upload_approval_for_the_procurement_upload_pdf` | Upload Approval for the procurement (upload PDF) | Attach |  |  |
| `dec1` | None of the Items are purchased / services rendered are approved by competent authority | Check |  |  |
| `dec2` | The Items purchased/ services rendered were approved by the funding agency | Check |  |  |
| `dec3` | I am personally satisfied with goods purchased/ services rendered | Check |  |  |
| `dec4` | I stock entered the items and entered the stock entry details on the reverse side of the cash memo/ money receipt with my signature | Check |  |  |

## Workflow Status Permission

Config mapping workflow statuses to roles/users allowed to act.

- Table: `tabWorkflow Status Permission`; module: Rndopsapp; rows at generation: 4
- Links to: Workflow
- Child tables: mappings → Workflow Status Permission Item

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `title` | title | Data |  |  |
| `workflow` | workflow | Link | Workflow |  |
| `enabled` | enabled | Check |  |  |
| `mappings` | mappings | Table | Workflow Status Permission Item |  |

## Workflow Status Permission Item

Child table of status, role, user and note rows for Workflow Status Permission.

- Table: `tabWorkflow Status Permission Item`; module: Rndopsapp ; child table; rows at generation: 10
- Links to: Role, User

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `status_name` | status name | Data |  |  |
| `role` | role | Link | Role |  |
| `user` | user | Link | User |  |
| `note` | note | Data |  |  |

## addresses_

Child table of address lines (street, city, state, country, postal code) used by the legacy staff/student master tables.

- Table: `tabaddresses_`; module: users_rndops ; child table; rows at generation: 0
- Links to: Country

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `address_id` | Address Id | Data |  |  |
| `street_village_locality` | Street/Locality | Data |  |  |
| `city` | City | Data |  |  |
| `state` | State | Data |  |  |
| `country` | Country | Link | Country |  |
| `postal_code` | Postal Code | Data |  |  |

## department_

Legacy department master (id, name, initials) from the old registration system.

- Table: `tabdepartment_`; module: users_rndops; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `deptid` | Department ID | Int |  | Y |
| `deptname` | Department Name | Data |  | Y |
| `deptinitials` | Department Initials | Data |  |  |

## designation_

Legacy designation master (id, name) from the old registration system.

- Table: `tabdesignation_`; module: users_rndops; rows at generation: 0

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `desigid` | Designation ID | Int |  |  |
| `designame` | Designation Name | Data |  |  |

## projectstaffdetails_

Legacy project staff personal details (name, contact, DOB) from the old system.

- Table: `tabprojectstaffdetails_`; module: users_rndops
- Links to: addresses_, loginuser_

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `employee_id` | Employee ID | Link | loginuser_ | Y |
| `first_name` | First Name | Data |  |  |
| `middle_name` | Middle Name | Data |  |  |
| `last_name` | Last Name | Data |  |  |
| `full_name` | Full Name | Data |  |  |
| `alternate_email` | Alternate Email | Data | Email |  |
| `phone` | Phone | Data | Phone |  |
| `blood_group` | Blood Group | Data | O+, O-, A+, A-, B+, B-, AB+, AB- |  |
| `dob` | Date of Birth | Data |  |  |
| `permanent_address` | Permanent Address | Link | addresses_ |  |
| `designation_id` | Designation ID | Int | designation_ |  |
| `marital_status` | Marital Status | Check |  |  |
| `account_number` | Account Number | Data |  |  |
| `ifsc_number` | IFSC Number | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `pan` | PAN | Data |  |  |
| `adhar` | Aadhar | Data |  |  |
| `hostel` | hostel | Data |  |  |
| `father_name` | Father's Name | Data |  |  |
| `emp_mode` | Employment Mode | Data |  |  |
| `citizenship` | Citizenship | Data |  |  |
| `educational_details_id` | Educational Details ID | Int |  |  |
| `employment_details_id` | Employment Details ID | Int |  |  |
| `profile_updates` | Profile Updates Needed | Check |  |  |

## projectstaffjoiningdetails_

Legacy project staff joining details (designation, dates, status); currently empty.

- Table: `tabprojectstaffjoiningdetails_`; module: users_rndops; rows at generation: 0
- Links to: fundingagency_, projectregistrationbasicdetails_, projectstaffdetails_

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `ref_num` | Reference Number | Data | REF-.YYYYMMDD.-.##### |  |
| `employee_id` | Employee ID | Link | projectstaffdetails_ | Y |
| `designation_id` | Designation ID | Int |  |  |
| `project_number` | Project Number | Link | projectregistrationbasicdetails_ | Y |
| `department_id` | Department ID | Int |  |  |
| `term_completion_date` | Term Completion Date | Date |  |  |
| `applicant_joining_date` | Applicant Joining Date | Date |  |  |
| `active_status` | Active Status | Check |  |  |
| `apply_status` | Application Status | Data |  |  |
| `apply_date` | Apply Date | Date |  |  |
| `verdict_date` | Verdict Date | Data |  |  |
| `appointment_order_number` | Appointment Order Number | Data |  |  |
| `office_order_generated` | Office Order Generated | Check |  |  |
| `applied_basic` | Applied Basic | Float |  |  |
| `increment` | Increment | Float |  |  |
| `hra` | HRA | Float |  |  |
| `medical_allowance` | Medical Allowance | Check |  |  |
| `travel_allowance` | Travel Allowance | Check |  |  |
| `medical_deduction` | Medical Deduction | Check |  |  |
| `funding_agency_id` | Funding Agency | Link | fundingagency_ |  |
| `sent_to_director_time` | Sent to Director Time | Int |  |  |
| `director_approval_time` | Director Approval Time | Date |  |  |
| `director_approval_uploaded` | Director Approval Uploaded | Check |  |  |
| `duration_pi_extension_sought` | Duration PI Extension (Months) | Int |  |  |
| `current_basic` | Current Basic | Float |  |  |
| `staff_extension_sought` | Staff Extension (Months) | Int |  |  |
| `pi_increment` | PI Increment | Check |  |  |
| `staff_increment` | Staff Increment | Check |  |  |
| `tentative_joining_date` | Tentative Joining Date | Date |  |  |

## regularemployee_

Legacy regular-employee master (id, name, designation, pay scale).

- Table: `tabregularemployee_`; module: users_rndops; rows at generation: 0
- Links to: department_, designation_, loginuser_

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `employee_id` | Employee ID | Link | loginuser_ | Y |
| `first_name` | First Name | Data |  |  |
| `middle_name` | Middle Name | Data |  |  |
| `last_name` | Last Name | Data |  |  |
| `full_name` | Full Name | Data |  |  |
| `designation` | Designation | Link | designation_ |  |
| `department_id` | Department ID | Link | department_ |  |
| `gender` | Gender | Select | Male, Female, Other |  |
| `pay_scale` | Pay Scale | Data |  |  |
| `contact_number` | Contact Number | Data | Phone |  |

## studentdetails_

Legacy student details for project payments (PI, project, basic, HRA, hostel).

- Table: `tabstudentdetails_`; module: users_rndops; rows at generation: 30
- Links to: Address, loginuser_

| Field | Label | Type | Options | Req |
|---|---|---|---|---|
| `student_id` | Student ID | Link | loginuser_ |  |
| `pi_employee_id` | PI Employee ID | Link | loginuser_ |  |
| `name` | Name | Data |  | Y |
| `department_id` | Department ID | Int |  |  |
| `designation_or_program` | Designation/Program | Data |  |  |
| `project_number` | Project Number | Link |  |  |
| `basic` | Basic | Float |  |  |
| `hra` | HRA | Data |  |  |
| `hostel` | Hostel | Data |  |  |
| `medical_allowance` | Medical Allowance | Data |  |  |
| `medical_deduction` | Medical Deduction | Data |  |  |
| `transport_allowance` | Transport Allowance | Data |  |  |
| `dob` | Date of birth | Date |  |  |
| `gender` | Gender | Select | , Male, Female, Other |  |
| `contact_number` | Contact Number | Data | Phone |  |
| `permanent_address` | Permanent Address | Link | Address |  |
| `present_address` | Present Address | Link | Address |  |
| `blood_group` | Blood Group | Data | O+, O-, A+, A-, B+, B-, AB+, AB- |  |
| `account_number` | Account Number | Data |  |  |
| `ifsc_number` | IFSC Number | Data |  |  |
| `bank_name` | Bank Name | Data |  |  |
| `pan` | PAN | Data |  |  |
| `adhar` | Aadhar | Data |  |  |
| `father_name` | Father's Name | Data |  |  |
| `marital_status` | Marital Status | Select | , Single, Married, Divorced, Widowed |  |
| `citizenship` | Citizenship | Data |  |  |
| `roll_no` | Roll No | Data |  |  |
| `email_id` | Email ID | Data | Email |  |
