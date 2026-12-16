# All database tables and columns

Generated from the live database. Tables: 1018

Auth/session/secret tables are listed by name only (columns omitted).

## bisect_nodes_id_seq
next_not_cached_value (bigint(21)), minimum_value (bigint(21)), maximum_value (bigint(21)), start_value (bigint(21)), increment (bigint(21)), cache_size (bigint(21) unsigned), cycle_option (tinyint(1) unsigned), cycle_count (bigint(21))

## crm_note_id_seq
next_not_cached_value (bigint(21)), minimum_value (bigint(21)), maximum_value (bigint(21)), start_value (bigint(21)), increment (bigint(21)), cache_size (bigint(21) unsigned), cycle_option (tinyint(1) unsigned), cycle_count (bigint(21))

## fundingagency__id_seq
next_not_cached_value (bigint(21)), minimum_value (bigint(21)), maximum_value (bigint(21)), start_value (bigint(21)), increment (bigint(21)), cache_size (bigint(21) unsigned), cycle_option (tinyint(1) unsigned), cycle_count (bigint(21))

## ledger_health_id_seq
next_not_cached_value (bigint(21)), minimum_value (bigint(21)), maximum_value (bigint(21)), start_value (bigint(21)), increment (bigint(21)), cache_size (bigint(21) unsigned), cycle_option (tinyint(1) unsigned), cycle_count (bigint(21))

## prospect_opportunity_id_seq
next_not_cached_value (bigint(21)), minimum_value (bigint(21)), maximum_value (bigint(21)), start_value (bigint(21)), increment (bigint(21)), cache_size (bigint(21) unsigned), cycle_option (tinyint(1) unsigned), cycle_count (bigint(21))

## pwa_notification_id_seq
next_not_cached_value (bigint(21)), minimum_value (bigint(21)), maximum_value (bigint(21)), start_value (bigint(21)), increment (bigint(21)), cache_size (bigint(21) unsigned), cycle_option (tinyint(1) unsigned), cycle_count (bigint(21))

## tabAbout Us Team Member
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), full_name (varchar(140)), image_link (text), bio (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAcademic Student Info
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sname (varchar(140)), roll_no (varchar(140)), email_id (varchar(140)), d_name (varchar(140)), hostel_name (varchar(140)), dob (varchar(140)), sex (varchar(140)), category_id (varchar(140)), mm (varchar(140)), nn (varchar(140)), oo (varchar(140)), ppp (varchar(140)), year_diff (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), status_toggle (int(1))

## tabAcc Head to Head Fund Transfer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), h2h_app_webmail (varchar(140)), h2h_app_name (varchar(140)), h2h_app_designation (varchar(140)), h2h_dept (varchar(140)), h2h_app_category (varchar(140)), h2h_proj_code (varchar(140)), h2h_proj_num (varchar(140)), h2h_proj_title (text), h2h_pi_webmail (varchar(140)), h2h_transfer_from (varchar(140)), h2h_transfer_to (varchar(140)), h2h_amount (decimal(21,9)), h2h_amount_in_words (varchar(140)), h2h_justification (text), h2h_supporting_document (text), h2h_remarks (text), workflow_state (varchar(140))

## tabAccess Log
(columns omitted)

## tabAccount
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disabled (int(1)), account_name (varchar(140)), account_number (varchar(140)), is_group (int(1)), company (varchar(140)), root_type (varchar(140)), report_type (varchar(140)), account_currency (varchar(140)), parent_account (varchar(140)), account_type (varchar(140)), tax_rate (decimal(21,9)), freeze_account (varchar(140)), balance_must_be (varchar(140)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), include_in_gross (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAccount Closing Balance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), closing_date (date), account (varchar(140)), cost_center (varchar(140)), debit (decimal(21,9)), credit (decimal(21,9)), account_currency (varchar(140)), debit_in_account_currency (decimal(21,9)), credit_in_account_currency (decimal(21,9)), project (varchar(140)), company (varchar(140)), finance_book (varchar(140)), period_closing_voucher (varchar(140)), is_period_closing_voucher_entry (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAccountHeadPayment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_ref_number (varchar(140)), commit_id (varchar(140)), budget_head (varchar(140)), payment_date (date), payment_particular (varchar(140)), payment_reference_details (varchar(140)), payment_amount (decimal(21,9)), payment_bmr (varchar(140)), payment_status (varchar(140)), bank_transaction_number (varchar(140)), bank_transaction_date (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), accounts_payment_id (varchar(140)), settlement_source (varchar(140)), settlement_remarks (text), commit_status (varchar(140)), total_paid_amount (decimal(21,9)), remaining_amount (decimal(21,9))

## tabAccounting Dimension
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), label (varchar(140)), fieldname (varchar(140)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAccounting Dimension Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), reference_document (varchar(140)), default_dimension (varchar(140)), mandatory_for_bs (int(1)), mandatory_for_pl (int(1)), automatically_post_balancing_accounting_entry (int(1)), offsetting_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAccounting Dimension Filter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), accounting_dimension (varchar(140)), fieldname (varchar(140)), disabled (int(1)), company (varchar(140)), apply_restriction_on_values (int(1)), allow_or_restrict (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAccounting Period
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), period_name (varchar(140)), start_date (date), end_date (date), company (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabActivity Cost
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), activity_type (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), billing_rate (decimal(21,9)), costing_rate (decimal(21,9)), title (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabActivity Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (text), content (longtext), communication_date (datetime(6)), ip_address (varchar(140)), operation (varchar(140)), status (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), reference_owner (varchar(140)), timeline_doctype (varchar(140)), timeline_name (varchar(140)), link_doctype (varchar(140)), link_name (varchar(140)), user (varchar(140)), full_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabActivity Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), activity_type (varchar(140)), costing_rate (decimal(21,9)), billing_rate (decimal(21,9)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAdditional Salary
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), company (varchar(140)), is_recurring (int(1)), disabled (int(1)), from_date (date), to_date (date), payroll_date (date), amended_from (varchar(140)), salary_component (varchar(140)), type (varchar(140)), currency (varchar(140)), amount (decimal(21,9)), deduct_full_tax_on_selected_payroll_date (int(1)), overwrite_salary_structure_amount (int(1)), ref_doctype (varchar(140)), ref_docname (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAddress
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), address_title (varchar(140)), address_type (varchar(140)), address_line1 (varchar(240)), address_line2 (varchar(240)), city (varchar(140)), county (varchar(140)), state (varchar(140)), country (varchar(140)), pincode (varchar(140)), email_id (varchar(140)), phone (varchar(140)), fax (varchar(140)), is_primary_address (int(1)), is_shipping_address (int(1)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), tax_category (varchar(140)), is_your_company_address (int(1))

## tabAddress Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), country (varchar(140)), is_default (int(1)), template (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabaddresses_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), address_id (varchar(140)), street_village_locality (varchar(140)), city (varchar(140)), state (varchar(140)), country (varchar(140)), postal_code (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAdvance Payment Ledger Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), voucher_type (varchar(140)), voucher_no (varchar(140)), against_voucher_type (varchar(140)), against_voucher_no (varchar(140)), amount (decimal(21,9)), currency (varchar(140)), event (varchar(140)), delinked (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAdvance Settlement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), temporary_advance_application (varchar(140)), project_name (varchar(140)), project_code (varchar(140)), account_head (varchar(140)), amount (decimal(21,9)), date_and_time_of_advance (datetime(6)), bank_account_number (varchar(140)), bank_account_holders_name (varchar(140)), total_amount (decimal(21,9)), comment_if_any (varchar(140)), declare_1 (int(1)), declare_2 (int(1)), declare_3 (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140))

## tabAdvance Tax
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_type (varchar(140)), reference_name (varchar(140)), reference_detail (varchar(140)), account_head (varchar(140)), allocated_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAdvance Taxes and Charges
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), add_deduct_tax (varchar(140)), charge_type (varchar(140)), row_id (varchar(140)), account_head (varchar(140)), description (text), included_in_paid_amount (int(1)), cost_center (varchar(140)), project (varchar(140)), rate (decimal(21,9)), currency (varchar(140)), tax_amount (decimal(21,9)), total (decimal(21,9)), allocated_amount (decimal(21,9)), base_tax_amount (decimal(21,9)), base_total (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAllowed Dimension
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), accounting_dimension (varchar(140)), dimension_value (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAllowed To Transact With
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAMC
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), amc_po_number (varchar(140)), amc_date (date), basic_value_bv_of_the_po (decimal(21,9)), amc_name_of_equipments (varchar(140)), amc_model_no (varchar(140)), amc_date_of_installation (date), amc_duration (varchar(140)), amc_value (decimal(21,9)), amc_other_charges (decimal(21,9)), amc_gst (decimal(21,9)), amc_grand_total (decimal(21,9)), grand_total_in_words (varchar(140)), amc_proposal_no (varchar(140)), amc_quotation_dated (date), amc_service_provider (varchar(140)), amc_contact_service (varchar(140)), amc_email_service (varchar(140)), amc_indenter_contact (varchar(140)), term_of_payment (varchar(140)), amc_services (text), amc_upload_estimate (text), amc_proposal (text), amc_upload (text), amc_declaration_1 (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), indent_cum_sanction_sheet_id (varchar(140)), project_no (varchar(140)), project_ref (varchar(140)), indent_type (varchar(140)), workflow_state (varchar(140)), amc_value_type (varchar(140)), amc_value_percentage (decimal(21,9)), amc_computed_value (decimal(21,9))

## tabamc_po_table
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sl_no (varchar(140)), description_of_items (longtext), end_user (varchar(140)), year (varchar(140)), amc_from (date), amc_to (date), amc_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAmended Document Naming Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), action (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAnnouncement Pragati
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), message (longtext), start_date (datetime(6)), end_date (datetime(6)), status (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), disabled (int(1))

## tabApplicable On Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), applicable_on_account (varchar(140)), is_mandatory (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAppointment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), scheduled_time (datetime(6)), status (varchar(140)), customer_name (varchar(140)), customer_phone_number (varchar(140)), customer_skype (varchar(140)), customer_email (varchar(140)), customer_details (longtext), appointment_with (varchar(140)), party (varchar(140)), calendar_event (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAppointment Booking Slots
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), day_of_week (varchar(140)), from_time (time(6)), to_time (time(6)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAppointment Letter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), job_applicant (varchar(140)), applicant_name (varchar(140)), company (varchar(140)), appointment_date (date), appointment_letter_template (varchar(140)), introduction (longtext), closing_notes (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAppointment Letter content
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), description (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAppointment Letter Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template_name (varchar(140)), introduction (longtext), closing_notes (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAppraisal
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), designation (varchar(140)), employee_image (text), company (varchar(140)), appraisal_cycle (varchar(140)), start_date (date), end_date (date), final_score (decimal(21,9)), appraisal_template (varchar(140)), rate_goals_manually (int(1)), goal_score_percentage (decimal(21,9)), remarks (text), total_score (decimal(21,9)), avg_feedback_score (decimal(21,9)), self_score (decimal(21,9)), reflections (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAppraisal Cycle
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), cycle_name (varchar(140)), company (varchar(140)), status (varchar(140)), start_date (date), end_date (date), description (longtext), kra_evaluation_method (varchar(140)), calculate_final_score_based_on_formula (int(1)), final_score_formula (longtext), branch (varchar(140)), department (varchar(140)), designation (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAppraisal Goal
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), kra (text), per_weightage (decimal(21,9)), score (decimal(21,9)), score_earned (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAppraisal KRA
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), kra (varchar(140)), per_weightage (decimal(21,9)), goal_completion (decimal(21,2)), goal_score (decimal(21,2)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAppraisal Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template_title (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAppraisal Template Goal
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), key_result_area (varchar(140)), per_weightage (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAppraisee
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), appraisal_template (varchar(140)), department (varchar(140)), designation (varchar(140)), branch (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), asset_owner (varchar(140)), asset_owner_company (varchar(140)), is_existing_asset (int(1)), is_composite_asset (int(1)), supplier (varchar(140)), customer (varchar(140)), image (text), journal_entry_for_scrap (varchar(140)), naming_series (varchar(140)), asset_name (varchar(140)), asset_category (varchar(140)), location (varchar(140)), split_from (varchar(140)), custodian (varchar(140)), department (varchar(140)), disposal_date (date), cost_center (varchar(140)), purchase_receipt (varchar(140)), purchase_receipt_item (varchar(140)), purchase_invoice (varchar(140)), purchase_invoice_item (varchar(140)), purchase_date (date), available_for_use_date (date), gross_purchase_amount (decimal(21,9)), asset_quantity (int(11)), additional_asset_cost (decimal(21,9)), total_asset_cost (decimal(21,9)), calculate_depreciation (int(1)), opening_accumulated_depreciation (decimal(21,9)), opening_number_of_booked_depreciations (int(11)), is_fully_depreciated (int(1)), depreciation_method (varchar(140)), value_after_depreciation (decimal(21,9)), total_number_of_depreciations (int(11)), frequency_of_depreciation (int(11)), next_depreciation_date (date), policy_number (varchar(140)), insurer (varchar(140)), insured_value (varchar(140)), insurance_start_date (date), insurance_end_date (date), comprehensive_insurance (varchar(140)), maintenance_required (int(1)), status (varchar(140)), booked_fixed_asset (int(1)), purchase_amount (decimal(21,9)), default_finance_book (varchar(140)), depr_entry_posting_status (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Activity
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset (varchar(140)), date (datetime(6)), user (varchar(140)), subject (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Capitalization
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), capitalization_method (varchar(140)), target_item_code (varchar(140)), target_item_name (varchar(140)), target_asset (varchar(140)), target_asset_name (varchar(140)), target_qty (decimal(21,9)), target_asset_location (varchar(140)), company (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), finance_book (varchar(140)), target_batch_no (varchar(140)), target_serial_no (text), amended_from (varchar(140)), target_is_fixed_asset (int(1)), target_has_batch_no (int(1)), target_has_serial_no (int(1)), stock_items_total (decimal(21,9)), asset_items_total (decimal(21,9)), service_items_total (decimal(21,9)), total_value (decimal(21,9)), target_incoming_rate (decimal(21,9)), cost_center (varchar(140)), project (varchar(140)), target_fixed_asset_account (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabAsset Capitalization Asset Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset (varchar(140)), asset_name (varchar(140)), finance_book (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), current_asset_value (decimal(21,9)), asset_value (decimal(21,9)), cost_center (varchar(140)), project (varchar(140)), fixed_asset_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Capitalization Service Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), expense_account (varchar(140)), qty (decimal(21,9)), uom (varchar(140)), rate (decimal(21,9)), amount (decimal(21,9)), cost_center (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Capitalization Stock Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), warehouse (varchar(140)), purchase_receipt_item (varchar(140)), stock_qty (decimal(21,9)), actual_qty (decimal(21,9)), valuation_rate (decimal(21,9)), amount (decimal(21,9)), stock_uom (varchar(140)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), serial_no (text), batch_no (varchar(140)), cost_center (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset_category_name (varchar(140)), enable_cwip_accounting (int(1)), non_depreciable_category (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Category Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company_name (varchar(140)), fixed_asset_account (varchar(140)), accumulated_depreciation_account (varchar(140)), depreciation_expense_account (varchar(140)), capital_work_in_progress_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Depreciation Schedule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset (varchar(140)), naming_series (varchar(140)), company (varchar(140)), gross_purchase_amount (decimal(21,9)), opening_accumulated_depreciation (decimal(21,9)), opening_number_of_booked_depreciations (int(11)), finance_book (varchar(140)), finance_book_id (int(11)), depreciation_method (varchar(140)), total_number_of_depreciations (int(11)), rate_of_depreciation (decimal(21,9)), daily_prorata_based (int(1)), shift_based (int(1)), frequency_of_depreciation (int(11)), expected_value_after_useful_life (decimal(21,9)), notes (text), status (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Finance Book
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), finance_book (varchar(140)), depreciation_method (varchar(140)), total_number_of_depreciations (int(11)), total_number_of_booked_depreciations (int(11)), daily_prorata_based (int(1)), shift_based (int(1)), frequency_of_depreciation (int(11)), depreciation_start_date (date), salvage_value_percentage (decimal(21,9)), expected_value_after_useful_life (decimal(21,9)), value_after_depreciation (decimal(21,9)), rate_of_depreciation (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Maintenance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset_name (varchar(140)), asset_category (varchar(140)), company (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), maintenance_team (varchar(140)), maintenance_manager (varchar(140)), maintenance_manager_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Maintenance Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset_maintenance (varchar(140)), naming_series (varchar(140)), asset_name (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), task (varchar(140)), task_name (varchar(140)), maintenance_type (varchar(140)), periodicity (varchar(140)), has_certificate (int(1)), certificate_attachement (text), maintenance_status (varchar(140)), assign_to_name (varchar(140)), task_assignee_email (varchar(140)), due_date (date), completion_date (date), description (varchar(140)), actions_performed (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabAsset Maintenance Task
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), maintenance_task (varchar(140)), maintenance_type (varchar(140)), maintenance_status (varchar(140)), start_date (date), periodicity (varchar(140)), end_date (date), certificate_required (int(1)), assign_to (varchar(140)), assign_to_name (varchar(140)), next_due_date (date), last_completion_date (date), description (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Maintenance Team
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), maintenance_team_name (varchar(140)), maintenance_manager (varchar(140)), maintenance_manager_name (varchar(140)), company (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Movement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), purpose (varchar(140)), transaction_date (datetime(6)), reference_doctype (varchar(140)), reference_name (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Movement Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), asset (varchar(140)), source_location (varchar(140)), from_employee (varchar(140)), asset_name (varchar(140)), target_location (varchar(140)), to_employee (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Repair
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset (varchar(140)), company (varchar(140)), asset_name (varchar(140)), naming_series (varchar(140)), failure_date (datetime(6)), repair_status (varchar(140)), completion_date (datetime(6)), cost_center (varchar(140)), project (varchar(140)), purchase_invoice (varchar(140)), capitalize_repair_cost (int(1)), stock_consumption (int(1)), repair_cost (decimal(21,9)), total_repair_cost (decimal(21,9)), increase_in_asset_life (int(11)), description (longtext), actions_performed (longtext), downtime (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabAsset Repair Consumed Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), warehouse (varchar(140)), valuation_rate (decimal(21,9)), consumed_quantity (varchar(140)), total_value (decimal(21,9)), serial_no (text), serial_and_batch_bundle (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAsset Shift Allocation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), asset (varchar(140)), naming_series (varchar(140)), finance_book (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Shift Factor
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), shift_name (varchar(140)), shift_factor (decimal(21,9)), default (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAsset Value Adjustment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), asset (varchar(140)), asset_category (varchar(140)), date (date), finance_book (varchar(140)), amended_from (varchar(140)), current_asset_value (decimal(21,9)), new_asset_value (decimal(21,9)), difference_amount (decimal(21,9)), difference_account (varchar(140)), journal_entry (varchar(140)), cost_center (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAssignment Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), due_date_based_on (varchar(140)), priority (int(11)), disabled (int(1)), description (text), assign_condition (longtext), unassign_condition (longtext), close_condition (longtext), rule (varchar(140)), field (varchar(140)), last_user (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAssignment Rule Day
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), day (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAssignment Rule User
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAttendance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), working_hours (decimal(21,2)), status (varchar(140)), leave_type (varchar(140)), leave_application (varchar(140)), attendance_date (date), company (varchar(140)), department (varchar(140)), attendance_request (varchar(140)), half_day_status (varchar(140)), shift (varchar(140)), in_time (datetime(6)), out_time (datetime(6)), late_entry (int(1)), early_exit (int(1)), amended_from (varchar(140)), modify_half_day_status (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAttendance Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), company (varchar(140)), from_date (date), to_date (date), half_day (int(1)), half_day_date (date), include_holidays (int(1)), shift (varchar(140)), reason (varchar(140)), explanation (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAuthorization Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), transaction (varchar(140)), based_on (varchar(140)), customer_or_item (varchar(140)), master_name (varchar(140)), company (varchar(140)), value (decimal(21,9)), system_role (varchar(140)), to_emp (varchar(140)), system_user (varchar(140)), to_designation (varchar(140)), approving_role (varchar(140)), approving_user (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAuto Email Report
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), report (varchar(140)), user (varchar(140)), enabled (int(1)), report_type (varchar(140)), reference_report (varchar(140)), send_if_data (int(1)), data_modified_till (int(11)), no_of_rows (int(11)), filters (text), filter_meta (text), from_date_field (varchar(140)), to_date_field (varchar(140)), dynamic_date_period (varchar(140)), use_first_day_of_period (int(1)), email_to (text), day_of_week (varchar(140)), sender (varchar(140)), frequency (varchar(140)), format (varchar(140)), description (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAuto Repeat
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_document (varchar(140)), submit_on_creation (int(1)), start_date (date), end_date (date), disabled (int(1)), frequency (varchar(140)), repeat_on_day (int(11)), repeat_on_last_day (int(1)), next_schedule_date (date), notify_by_email (int(1)), recipients (text), template (varchar(140)), subject (varchar(140)), message (text), print_format (varchar(140)), status (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabAuto Repeat Day
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), day (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabAvailability Of Slots
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), day_of_week (varchar(140)), from_time (time(6)), to_time (time(6)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBank
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), bank_name (varchar(140)), swift_number (varchar(140)), website (varchar(140)), plaid_access_token (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBank Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_name (varchar(140)), account (varchar(140)), bank (varchar(140)), account_type (varchar(140)), account_subtype (varchar(140)), disabled (int(1)), is_default (int(1)), is_company_account (int(1)), company (varchar(140)), party_type (varchar(140)), party (varchar(140)), iban (varchar(34)), branch_code (varchar(140)), bank_account_no (varchar(30)), integration_id (varchar(140)), last_integration_date (date), mask (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBank Account Subtype
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_subtype (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBank Account Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBank Clearance Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), payment_document (varchar(140)), payment_entry (varchar(140)), against_account (varchar(140)), amount (varchar(140)), posting_date (date), cheque_number (varchar(140)), cheque_date (date), clearance_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBank Guarantee
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), bg_type (varchar(140)), reference_doctype (varchar(140)), reference_docname (varchar(140)), customer (varchar(140)), supplier (varchar(140)), project (varchar(140)), amount (decimal(21,9)), start_date (date), validity (int(11)), end_date (date), bank (varchar(140)), bank_account (varchar(140)), account (varchar(140)), bank_account_no (varchar(140)), iban (varchar(140)), branch_code (varchar(140)), swift_number (varchar(140)), more_information (longtext), bank_guarantee_number (varchar(140)), name_of_beneficiary (varchar(140)), margin_money (decimal(21,9)), charges (decimal(21,9)), fixed_deposit_number (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBank Statement Import
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), bank_account (varchar(140)), bank (varchar(140)), custom_delimiters (int(1)), delimiter_options (varchar(140)), google_sheets_url (varchar(140)), import_file (text), status (varchar(140)), template_options (longtext), template_warnings (longtext), show_failed_logs (int(1)), reference_doctype (varchar(140)), import_type (varchar(140)), submit_after_import (int(1)), mute_emails (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBank Transaction
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), date (date), status (varchar(140)), bank_account (varchar(140)), company (varchar(140)), amended_from (varchar(140)), deposit (decimal(21,9)), withdrawal (decimal(21,9)), currency (varchar(140)), description (text), reference_number (text), transaction_id (varchar(140)), transaction_type (varchar(64)), allocated_amount (decimal(21,9)), unallocated_amount (decimal(21,9)), party_type (varchar(140)), party (varchar(140)), bank_party_name (varchar(140)), bank_party_account_number (varchar(140)), bank_party_iban (varchar(140)), included_fee (decimal(21,9)), excluded_fee (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBank Transaction Mapping
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), bank_transaction_field (varchar(140)), file_field (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBank Transaction Payments
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), payment_document (varchar(140)), payment_entry (varchar(140)), allocated_amount (decimal(21,9)), clearance_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBatch
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disabled (int(1)), use_batchwise_valuation (int(1)), batch_id (varchar(140)), item (varchar(140)), item_name (varchar(140)), image (text), parent_batch (varchar(140)), manufacturing_date (date), batch_qty (decimal(21,9)), stock_uom (varchar(140)), expiry_date (date), supplier (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), description (text), qty_to_produce (decimal(21,9)), produced_qty (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBin
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), warehouse (varchar(140)), actual_qty (decimal(21,9)), planned_qty (decimal(21,9)), indented_qty (decimal(21,9)), ordered_qty (decimal(21,9)), projected_qty (decimal(21,9)), reserved_qty (decimal(21,9)), reserved_qty_for_production (decimal(21,9)), reserved_qty_for_sub_contract (decimal(21,9)), reserved_qty_for_production_plan (decimal(21,9)), reserved_stock (decimal(21,9)), stock_uom (varchar(140)), valuation_rate (decimal(21,9)), stock_value (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBisect Nodes
name (bigint(20)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), root (varchar(140)), left_child (varchar(140)), right_child (varchar(140)), period_from_date (datetime(6)), period_to_date (datetime(6)), difference (decimal(21,9)), balance_sheet_summary (decimal(21,9)), profit_loss_summary (decimal(21,9)), generated (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBlanket Order
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), blanket_order_type (varchar(140)), customer (varchar(140)), customer_name (varchar(140)), supplier (varchar(140)), supplier_name (varchar(140)), order_no (varchar(140)), order_date (date), from_date (date), to_date (date), company (varchar(140)), amended_from (varchar(140)), tc_name (varchar(140)), terms (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBlanket Order Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), party_item_code (varchar(140)), qty (decimal(21,9)), rate (decimal(21,9)), ordered_qty (decimal(21,9)), terms_and_conditions (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBlock Module
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), module (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBlog Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), published (int(1)), title (varchar(140)), description (text), route (varchar(140)), preview_image (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBlog Post
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), blog_category (varchar(140)), blogger (varchar(140)), route (varchar(140)), read_time (int(11)), published_on (date), published (int(1)), featured (int(1)), hide_cta (int(1)), enable_email_notification (int(1)), disable_comments (int(1)), disable_likes (int(1)), blog_intro (text), content_type (varchar(140)), content (longtext), content_md (longtext), content_html (longtext), email_sent (int(1)), meta_title (varchar(64)), meta_description (text), meta_image (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBlogger
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disabled (int(1)), short_name (varchar(140)), full_name (varchar(140)), user (varchar(140)), bio (text), avatar (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBOM
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item (varchar(140)), company (varchar(140)), uom (varchar(140)), quantity (decimal(21,9)), is_active (int(1)), is_default (int(1)), allow_alternative_item (int(1)), set_rate_of_sub_assembly_item_based_on_bom (int(1)), project (varchar(140)), image (text), rm_cost_as_per (varchar(140)), buying_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), currency (varchar(140)), conversion_rate (decimal(21,9)), with_operations (int(1)), transfer_material_against (varchar(140)), routing (varchar(140)), fg_based_operating_cost (int(1)), operating_cost_per_bom_quantity (decimal(21,9)), process_loss_percentage (decimal(21,9)), process_loss_qty (decimal(21,9)), operating_cost (decimal(21,9)), raw_material_cost (decimal(21,9)), scrap_material_cost (decimal(21,9)), base_operating_cost (decimal(21,9)), base_raw_material_cost (decimal(21,9)), base_scrap_material_cost (decimal(21,9)), total_cost (decimal(21,9)), base_total_cost (decimal(21,9)), item_name (varchar(140)), description (text), has_variants (int(1)), inspection_required (int(1)), quality_inspection_template (varchar(140)), show_in_website (int(1)), route (text), website_image (text), thumbnail (varchar(140)), show_items (int(1)), show_operations (int(1)), web_long_description (longtext), bom_creator (varchar(140)), bom_creator_item (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBOM Creator
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), item_group (varchar(140)), qty (decimal(21,9)), project (varchar(140)), uom (varchar(140)), rm_cost_as_per (varchar(140)), set_rate_based_on_warehouse (int(1)), buying_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), currency (varchar(140)), conversion_rate (decimal(21,9)), default_warehouse (varchar(140)), company (varchar(140)), raw_material_cost (decimal(21,9)), remarks (longtext), status (varchar(140)), error_log (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBOM Creator Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), item_group (varchar(140)), fg_item (varchar(140)), source_warehouse (varchar(140)), is_expandable (int(1)), sourced_by_supplier (int(1)), bom_created (int(1)), allow_alternative_item (int(1)), description (text), qty (decimal(21,9)), rate (decimal(21,9)), uom (varchar(140)), stock_qty (decimal(21,9)), conversion_factor (decimal(21,9)), stock_uom (varchar(140)), amount (decimal(21,9)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), do_not_explode (int(1)), parent_row_no (varchar(140)), fg_reference_id (varchar(140)), instruction (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBOM Explosion Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), source_warehouse (varchar(140)), operation (varchar(140)), description (longtext), image (text), stock_qty (decimal(21,9)), rate (decimal(21,9)), qty_consumed_per_unit (decimal(21,9)), stock_uom (varchar(140)), amount (decimal(21,9)), include_item_in_manufacturing (int(1)), sourced_by_supplier (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBOM Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), operation (varchar(140)), do_not_explode (int(1)), bom_no (varchar(140)), source_warehouse (varchar(140)), allow_alternative_item (int(1)), is_stock_item (int(1)), description (longtext), image (text), qty (decimal(21,9)), uom (varchar(140)), stock_qty (decimal(21,9)), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), rate (decimal(21,9)), base_rate (decimal(21,9)), amount (decimal(21,9)), base_amount (decimal(21,9)), qty_consumed_per_unit (decimal(21,9)), has_variants (int(1)), include_item_in_manufacturing (int(1)), original_item (varchar(140)), sourced_by_supplier (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBOM Operation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sequence_id (int(11)), operation (varchar(140)), workstation_type (varchar(140)), workstation (varchar(140)), time_in_mins (decimal(21,9)), fixed_time (int(1)), hour_rate (decimal(21,2)), base_hour_rate (decimal(21,9)), operating_cost (decimal(21,9)), base_operating_cost (decimal(21,9)), batch_size (int(11)), set_cost_based_on_bom_qty (int(1)), cost_per_unit (decimal(21,9)), base_cost_per_unit (decimal(21,9)), description (longtext), image (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBOM Scrap Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), stock_qty (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), stock_uom (varchar(140)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBOM Update Batch
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), level (int(11)), batch_no (int(11)), boms_updated (longtext), status (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBOM Update Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), update_type (varchar(140)), status (varchar(140)), current_bom (varchar(140)), new_bom (varchar(140)), error_log (varchar(140)), current_level (int(11)), processed_boms (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBOM Website Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), description (longtext), qty (decimal(21,9)), website_image (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBOM Website Operation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), operation (varchar(140)), workstation (varchar(140)), time_in_mins (decimal(21,9)), website_image (text), thumbnail (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBranch
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), branch (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBrand
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), brand (varchar(140)), image (text), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBudget
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), budget_against (varchar(140)), company (varchar(140)), cost_center (varchar(140)), project (varchar(140)), fiscal_year (varchar(140)), monthly_distribution (varchar(140)), amended_from (varchar(140)), applicable_on_material_request (int(1)), action_if_annual_budget_exceeded_on_mr (varchar(140)), action_if_accumulated_monthly_budget_exceeded_on_mr (varchar(140)), applicable_on_purchase_order (int(1)), action_if_annual_budget_exceeded_on_po (varchar(140)), action_if_accumulated_monthly_budget_exceeded_on_po (varchar(140)), applicable_on_booking_actual_expenses (int(1)), action_if_annual_budget_exceeded (varchar(140)), action_if_accumulated_monthly_budget_exceeded (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabBudget Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), budget_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabBudget Head
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), budget_head (varchar(140)), id (int(11)), specify_the_budget_head (varchar(140))

## tabBulk Transaction Log Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_doctype (varchar(140)), transaction_name (varchar(140)), date (date), time (time(6)), transaction_status (varchar(140)), error_description (longtext), to_doctype (varchar(140)), retried (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCalendar View
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), subject_field (varchar(140)), start_date_field (varchar(140)), end_date_field (varchar(140)), all_day (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCall Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), id (varchar(140)), from (varchar(140)), to (varchar(140)), call_received_by (varchar(140)), employee_user_id (varchar(140)), medium (varchar(140)), start_time (datetime(6)), end_time (datetime(6)), type (varchar(140)), customer (varchar(140)), status (varchar(140)), duration (decimal(21,9)), recording_url (varchar(140)), type_of_call (varchar(140)), summary (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCampaign
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), campaign_name (varchar(140)), naming_series (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCampaign Email Schedule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_template (varchar(140)), send_after_days (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCampaign Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), campaign (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCancellation Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_name (varchar(140)), reference_owner (varchar(140)), request_date (datetime(6)), requested_by (varchar(140)), status (varchar(140)), cancellation_reason (text), source_workflow (varchar(140)), reference_doctype_short (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), stop_stage (varchar(140)), stage_path (varchar(140))

## tabCashier Closing
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), user (varchar(140)), date (date), from_time (time(6)), time (time(6)), expense (decimal(21,9)), custody (decimal(21,9)), returns (decimal(21,2)), outstanding_amount (decimal(21,9)), net_amount (decimal(21,9)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCashier Closing Payments
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), mode_of_payment (varchar(140)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabChangelog Feed
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), app_name (varchar(140)), link (longtext), posting_timestamp (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCheque Print Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), has_print_format (int(1)), bank_name (varchar(140)), cheque_size (varchar(140)), starting_position_from_top_edge (decimal(21,2)), cheque_width (decimal(21,2)), cheque_height (decimal(21,2)), scanned_cheque (text), is_account_payable (int(1)), acc_pay_dist_from_top_edge (decimal(21,2)), acc_pay_dist_from_left_edge (decimal(21,2)), message_to_show (varchar(140)), date_dist_from_top_edge (decimal(21,2)), date_dist_from_left_edge (decimal(21,2)), payer_name_from_top_edge (decimal(21,2)), payer_name_from_left_edge (decimal(21,2)), amt_in_words_from_top_edge (decimal(21,2)), amt_in_words_from_left_edge (decimal(21,2)), amt_in_word_width (decimal(21,2)), amt_in_words_line_spacing (decimal(21,2)), amt_in_figures_from_top_edge (decimal(21,2)), amt_in_figures_from_left_edge (decimal(21,2)), acc_no_dist_from_top_edge (decimal(21,2)), acc_no_dist_from_left_edge (decimal(21,2)), signatory_from_top_edge (decimal(21,2)), signatory_from_left_edge (decimal(21,2)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCL Date Row
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), cl_date (date), day_type (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabClient Script
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), dt (varchar(140)), view (varchar(140)), module (varchar(140)), enabled (int(1)), script (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabClosed Document
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), closed (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabClosing Stock Balance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), status (varchar(140)), from_date (date), to_date (date), item_code (varchar(140)), item_group (varchar(140)), include_uom (varchar(140)), warehouse (varchar(140)), warehouse_type (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCode List
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), canonical_uri (varchar(140)), url (varchar(140)), default_common_code (varchar(140)), version (varchar(140)), publisher (varchar(140)), publisher_id (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabColor
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), color (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabComment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), comment_type (varchar(140)), comment_email (varchar(140)), subject (text), comment_by (varchar(140)), published (int(1)), seen (int(1)), reference_doctype (varchar(140)), reference_name (varchar(140)), reference_owner (varchar(140)), content (longtext), ip_address (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCommit
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabcommittee_members_VP
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), webmail_id (varchar(140)), name1 (varchar(140)), designation (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCommon Code
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), code_list (varchar(140)), canonical_uri (varchar(140)), title (varchar(300)), common_code (varchar(300)), description (text), additional_data (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCommunication
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (text), communication_medium (varchar(140)), sender (varchar(255)), recipients (longtext), cc (longtext), bcc (longtext), phone_no (varchar(140)), delivery_status (varchar(140)), content (longtext), text_content (longtext), communication_type (varchar(140)), comment_type (varchar(140)), status (varchar(140)), sent_or_received (varchar(140)), communication_date (datetime(6)), read_receipt (int(1)), send_after (datetime(6)), sender_full_name (varchar(140)), read_by_recipient (int(1)), read_by_recipient_on (datetime(6)), reference_doctype (varchar(140)), reference_name (varchar(140)), reference_owner (varchar(140)), email_account (varchar(140)), in_reply_to (varchar(140)), user (varchar(140)), email_template (varchar(140)), unread_notification_sent (int(1)), seen (int(1)), _user_tags (text), message_id (text), uid (int(11)), imap_folder (varchar(140)), email_status (varchar(140)), has_attachment (int(1)), rating (int(11)), feedback_request (varchar(140)), _comments (text), _assign (text), _liked_by (text), _seen (text), company (varchar(140))

## tabCommunication Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), link_doctype (varchar(140)), link_name (varchar(140)), link_title (varchar(140)), communication_date (datetime(6)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCommunication Medium
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), communication_channel (varchar(140)), communication_medium_type (varchar(140)), catch_all (varchar(140)), provider (varchar(140)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCommunication Medium Timeslot
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), day_of_week (varchar(140)), from_time (time(6)), to_time (time(6)), employee_group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCompany
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company_name (varchar(140)), abbr (varchar(140)), default_currency (varchar(140)), country (varchar(140)), is_group (int(1)), default_holiday_list (varchar(140)), default_letter_head (varchar(140)), tax_id (varchar(140)), domain (varchar(140)), date_of_establishment (date), parent_company (varchar(140)), company_logo (text), date_of_incorporation (date), phone_no (varchar(140)), email (varchar(140)), company_description (longtext), date_of_commencement (date), fax (varchar(140)), website (varchar(140)), registration_details (longtext), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), create_chart_of_accounts_based_on (varchar(140)), existing_company (varchar(140)), chart_of_accounts (varchar(140)), default_bank_account (varchar(140)), default_cash_account (varchar(140)), default_receivable_account (varchar(140)), default_payable_account (varchar(140)), write_off_account (varchar(140)), unrealized_profit_loss_account (varchar(140)), allow_account_creation_against_child_company (int(1)), default_expense_account (varchar(140)), default_income_account (varchar(140)), default_discount_account (varchar(140)), payment_terms (varchar(140)), cost_center (varchar(140)), default_finance_book (varchar(140)), exchange_gain_loss_account (varchar(140)), unrealized_exchange_gain_loss_account (varchar(140)), round_off_account (varchar(140)), round_off_cost_center (varchar(140)), round_off_for_opening (varchar(140)), default_deferred_revenue_account (varchar(140)), default_deferred_expense_account (varchar(140)), book_advance_payments_in_separate_party_account (int(1)), reconcile_on_advance_payment_date (int(1)), reconciliation_takes_effect_on (varchar(140)), default_advance_received_account (varchar(140)), default_advance_paid_account (varchar(140)), auto_exchange_rate_revaluation (int(1)), auto_err_frequency (varchar(140)), submit_err_jv (int(1)), exception_budget_approver_role (varchar(140)), accumulated_depreciation_account (varchar(140)), depreciation_expense_account (varchar(140)), series_for_depreciation_entry (varchar(140)), expenses_included_in_asset_valuation (varchar(140)), disposal_account (varchar(140)), depreciation_cost_center (varchar(140)), capital_work_in_progress_account (varchar(140)), asset_received_but_not_billed (varchar(140)), default_buying_terms (varchar(140)), sales_monthly_history (text), monthly_sales_target (decimal(21,9)), total_monthly_sales (decimal(21,9)), default_selling_terms (varchar(140)), default_sales_contact (varchar(140)), default_warehouse_for_sales_return (varchar(140)), credit_limit (decimal(21,9)), transactions_annual_history (longtext), enable_perpetual_inventory (int(1)), enable_provisional_accounting_for_non_stock_items (int(1)), default_inventory_account (varchar(140)), stock_adjustment_account (varchar(140)), default_in_transit_warehouse (varchar(140)), stock_received_but_not_billed (varchar(140)), default_provisional_account (varchar(140)), expenses_included_in_valuation (varchar(140)), default_operating_cost_account (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), default_expense_claim_payable_account (varchar(140)), default_employee_advance_account (varchar(140)), default_payroll_payable_account (varchar(140)), basic_component (varchar(140)), hra_component (varchar(140)), arrear_component (varchar(140))

## tabCompany History
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), year (varchar(140)), highlight (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCompensatory Leave Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), leave_type (varchar(140)), leave_allocation (varchar(140)), work_from_date (date), work_end_date (date), half_day (int(1)), half_day_date (date), reason (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCompetitor
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), competitor_name (varchar(140)), website (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCompetitor Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), competitor (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabConnected App
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), provider_name (varchar(140)), openid_configuration (varchar(140)), client_id (varchar(140)), redirect_uri (varchar(140)), client_secret (text), authorization_uri (text), token_uri (varchar(140)), revocation_uri (varchar(140)), userinfo_uri (varchar(140)), introspection_uri (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabConsole Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), script (longtext), type (varchar(140)), committed (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabConsultancy Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_no (varchar(140)), fund_received_ref (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabContact
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), first_name (varchar(140)), middle_name (varchar(140)), last_name (varchar(140)), full_name (varchar(140)), email_id (varchar(140)), user (varchar(140)), address (varchar(140)), sync_with_google_contacts (int(1)), status (varchar(140)), salutation (varchar(140)), designation (varchar(140)), gender (varchar(140)), phone (varchar(140)), mobile_no (varchar(140)), company_name (varchar(140)), image (text), google_contacts (varchar(140)), google_contacts_id (varchar(140)), pulled_from_google_contacts (int(1)), is_primary_contact (int(1)), department (varchar(140)), unsubscribed (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), is_billing_contact (int(1))

## tabContact Email
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_id (varchar(140)), is_primary (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabContact Phone
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), phone (varchar(140)), is_primary_phone (int(1)), is_primary_mobile_no (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabContract
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), party_type (varchar(140)), is_signed (int(1)), party_name (varchar(140)), party_user (varchar(140)), status (varchar(140)), fulfilment_status (varchar(140)), party_full_name (varchar(140)), start_date (date), end_date (date), signee (varchar(140)), signed_on (datetime(6)), ip_address (varchar(140)), contract_template (varchar(140)), contract_terms (longtext), requires_fulfilment (int(1)), fulfilment_deadline (date), signee_company (longtext), signed_by_company (varchar(140)), document_type (varchar(140)), document_name (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabContract Fulfilment Checklist
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fulfilled (int(1)), requirement (varchar(140)), notes (text), amended_from (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabContract Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), contract_terms (longtext), requires_fulfilment (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabContract Template Fulfilment Terms
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), requirement (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCost Center
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), cost_center_name (varchar(140)), cost_center_number (varchar(140)), parent_cost_center (varchar(140)), company (varchar(140)), is_group (int(1)), disabled (int(1)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCost Center Allocation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), main_cost_center (varchar(140)), company (varchar(140)), valid_from (date), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCost Center Allocation Percentage
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), cost_center (varchar(140)), percentage (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCountry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), country_name (varchar(140)), date_format (varchar(140)), time_format (varchar(140)), time_zones (text), code (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCoupon Code
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), coupon_name (varchar(140)), coupon_type (varchar(140)), customer (varchar(140)), coupon_code (varchar(140)), pricing_rule (varchar(140)), valid_from (date), valid_upto (date), maximum_use (int(11)), used (int(11)), description (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCRM Note
name (bigint(20)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), note (longtext), added_by (varchar(140)), added_on (datetime(6)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCurrency
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), currency_name (varchar(140)), enabled (int(1)), fraction (varchar(140)), fraction_units (int(11)), smallest_currency_fraction_value (decimal(21,9)), symbol (varchar(140)), symbol_on_right (int(1)), number_format (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCurrency Exchange
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), date (date), from_currency (varchar(140)), to_currency (varchar(140)), exchange_rate (decimal(21,9)), for_buying (int(1)), for_selling (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCurrency Exchange Settings Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), key (varchar(140)), value (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCurrency Exchange Settings Result
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), key (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCustom DocPerm
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parent (varchar(140)), role (varchar(140)), if_owner (int(1)), permlevel (int(11)), select (int(1)), read (int(1)), write (int(1)), create (int(1)), delete (int(1)), submit (int(1)), cancel (int(1)), amend (int(1)), report (int(1)), export (int(1)), import (int(1)), share (int(1)), print (int(1)), email (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCustom Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_system_generated (int(1)), dt (varchar(140)), module (varchar(140)), label (varchar(140)), placeholder (varchar(140)), fieldname (varchar(140)), insert_after (varchar(140)), length (int(11)), link_filters (longtext), fieldtype (varchar(140)), precision (varchar(140)), hide_seconds (int(1)), hide_days (int(1)), options (text), sort_options (int(1)), fetch_from (text), fetch_if_empty (int(1)), collapsible (int(1)), collapsible_depends_on (longtext), default (text), depends_on (longtext), mandatory_depends_on (longtext), read_only_depends_on (longtext), non_negative (int(1)), reqd (int(1)), unique (int(1)), is_virtual (int(1)), read_only (int(1)), ignore_user_permissions (int(1)), hidden (int(1)), print_hide (int(1)), print_hide_if_no_value (int(1)), print_width (varchar(140)), no_copy (int(1)), allow_on_submit (int(1)), in_list_view (int(1)), in_standard_filter (int(1)), in_global_search (int(1)), in_preview (int(1)), bold (int(1)), report_hide (int(1)), search_index (int(1)), allow_in_quick_entry (int(1)), ignore_xss_filter (int(1)), translatable (int(1)), hide_border (int(1)), show_dashboard (int(1)), description (text), permlevel (int(11)), width (varchar(140)), columns (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCustom HTML Block
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), private (int(1)), html (longtext), script (longtext), style (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCustom Role
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), page (varchar(140)), report (varchar(140)), ref_doctype (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCustomer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), salutation (varchar(140)), customer_name (varchar(140)), customer_type (varchar(140)), customer_group (varchar(140)), territory (varchar(140)), gender (varchar(140)), lead_name (varchar(140)), opportunity_name (varchar(140)), prospect_name (varchar(140)), account_manager (varchar(140)), image (text), default_currency (varchar(140)), default_bank_account (varchar(140)), default_price_list (varchar(140)), is_internal_customer (int(1)), represents_company (varchar(140)), market_segment (varchar(140)), industry (varchar(140)), customer_pos_id (varchar(140)), website (varchar(140)), language (varchar(140)), customer_details (text), customer_primary_address (varchar(140)), primary_address (text), customer_primary_contact (varchar(140)), mobile_no (varchar(140)), email_id (varchar(140)), first_name (varchar(140)), last_name (varchar(140)), tax_id (varchar(140)), tax_category (varchar(140)), tax_withholding_category (varchar(140)), payment_terms (varchar(140)), loyalty_program (varchar(140)), loyalty_program_tier (varchar(140)), default_sales_partner (varchar(140)), default_commission_rate (decimal(21,9)), so_required (int(1)), dn_required (int(1)), is_frozen (int(1)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCustomer Credit Limit
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), credit_limit (decimal(21,9)), bypass_credit_limit_check (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCustomer Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), customer_group_name (varchar(140)), parent_customer_group (varchar(140)), is_group (int(1)), default_price_list (varchar(140)), payment_terms (varchar(140)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabCustomer Group Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), customer_group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCustomer Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), customer (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCustomize Form Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_system_generated (int(1)), label (varchar(140)), fieldtype (varchar(140)), fieldname (varchar(140)), non_negative (int(1)), reqd (int(1)), unique (int(1)), is_virtual (int(1)), in_list_view (int(1)), in_standard_filter (int(1)), in_global_search (int(1)), in_preview (int(1)), bold (int(1)), no_copy (int(1)), allow_in_quick_entry (int(1)), translatable (int(1)), link_filters (longtext), default (text), precision (varchar(140)), length (int(11)), options (text), sort_options (int(1)), fetch_from (text), fetch_if_empty (int(1)), show_dashboard (int(1)), depends_on (longtext), permlevel (int(11)), hidden (int(1)), read_only (int(1)), collapsible (int(1)), allow_bulk_edit (int(1)), collapsible_depends_on (longtext), ignore_user_permissions (int(1)), allow_on_submit (int(1)), report_hide (int(1)), remember_last_selected_value (int(1)), hide_border (int(1)), ignore_xss_filter (int(1)), mandatory_depends_on (longtext), read_only_depends_on (longtext), in_filter (int(1)), hide_seconds (int(1)), hide_days (int(1)), description (text), placeholder (varchar(140)), print_hide (int(1)), print_hide_if_no_value (int(1)), print_width (varchar(140)), columns (int(11)), width (varchar(140)), is_custom_field (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabCustoms Tariff Number
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), tariff_number (varchar(140)), description (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabD Consultancy Deposit Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), consultancy_title (text), category_d (varchar(140)), principal_consultant (varchar(140)), client (varchar(140)), funding_agency (varchar(140)), gstin_of_funding_agency (varchar(140)), iitg_invoice_no (varchar(140)), bank (varchar(140)), ecs_ac_no (varchar(140)), amount_inclusive_of_gst (decimal(21,9)), igst_18_on_consultancy (decimal(21,9)), amount_after_gst_tds (decimal(21,9)), total_cost_x (decimal(21,9)), consultancy_charge_y (decimal(21,9)), operational_charge_z (decimal(21,9)), overhead_from_y_amount (decimal(21,9)), overhead_from_z_amount (decimal(21,9)), total_overhead_amount (decimal(21,9)), institute_share_amount (decimal(21,9)), total_overhead_institute_share (decimal(21,9)), idf_amount (decimal(21,9)), dpf_amount (decimal(21,9)), staff_welfare_amount (decimal(21,9)), student_welfare_amount (decimal(21,9)), balance_consultancy_fee (decimal(21,9)), balance_operation_charge (decimal(21,9)), total_gst (decimal(21,9)), total_amount (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), idf_percentage (decimal(21,9)), fund_received_ref (varchar(140)), overhead_source_head (varchar(140)), gst_source_head (varchar(140)), gst_tds__2 (decimal(21,9)), income_tax_tds (decimal(21,9)), other_deductions (decimal(21,9)), ammount_actually_received_in_bank (decimal(21,9)), cgst_9_of_consultancy_fee (decimal(21,9)), sgst_9_of_consultancy_fee (decimal(21,9))

## tabDaily Work Summary
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), daily_work_summary_group (varchar(140)), status (varchar(140)), email_sent_to (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDaily Work Summary Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), send_emails_at (varchar(140)), holiday_list (varchar(140)), subject (varchar(140)), message (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDaily Work Summary Group User
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), email (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDashboard
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), dashboard_name (varchar(140)), is_default (int(1)), is_standard (int(1)), module (varchar(140)), chart_options (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDashboard Chart
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_standard (int(1)), module (varchar(140)), chart_name (varchar(140)), chart_type (varchar(140)), report_name (varchar(140)), use_report_chart (int(1)), x_field (varchar(140)), source (varchar(140)), document_type (varchar(140)), parent_document_type (varchar(140)), based_on (varchar(140)), value_based_on (varchar(140)), group_by_type (varchar(140)), group_by_based_on (varchar(140)), aggregate_function_based_on (varchar(140)), number_of_groups (int(11)), is_public (int(1)), heatmap_year (varchar(140)), timespan (varchar(140)), from_date (date), to_date (date), time_interval (varchar(140)), timeseries (int(1)), type (varchar(140)), show_values_over_chart (int(1)), currency (varchar(140)), filters_json (longtext), dynamic_filters_json (longtext), custom_options (longtext), color (varchar(140)), last_synced_on (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDashboard Chart Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), y_field (varchar(140)), color (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDashboard Chart Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), chart (varchar(140)), width (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDashboard Chart Source
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), source_name (varchar(140)), module (varchar(140)), timeseries (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDashboard Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), chart_config (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabData Import
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), import_type (varchar(140)), import_file (text), payload_count (int(11)), google_sheets_url (varchar(140)), status (varchar(140)), submit_after_import (int(1)), mute_emails (int(1)), template_options (longtext), template_warnings (longtext), show_failed_logs (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabData Import Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), data_import (varchar(140)), row_indexes (longtext), success (int(1)), docname (varchar(140)), messages (longtext), exception (text), log_index (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDefaultValue
name (varchar(255)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(255)), owner (varchar(255)), docstatus (int(1)), parent (varchar(255)), parentfield (varchar(255)), parenttype (varchar(255)), idx (int(8)), defvalue (text), defkey (varchar(140))

## tabDelegation Audit Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), actual_user (varchar(140)), delegator_user (varchar(140)), delegation (varchar(140)), application_doctype (varchar(140)), application_name (varchar(140)), project_name (varchar(140)), status (varchar(140)), error (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDeleted Document
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), deleted_name (varchar(140)), deleted_doctype (varchar(140)), restored (int(1)), new_name (varchar(140)), data (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDelivery Note
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), customer (varchar(140)), tax_id (varchar(140)), customer_name (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), company (varchar(140)), amended_from (varchar(140)), is_return (int(1)), issue_credit_note (int(1)), return_against (varchar(140)), cost_center (varchar(140)), project (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), selling_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), set_warehouse (varchar(140)), set_target_warehouse (varchar(140)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_total_taxes_and_charges (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (varchar(240)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), rounded_total (decimal(21,9)), in_words (varchar(240)), disable_rounded_total (int(1)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), other_charges_calculation (longtext), customer_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (varchar(140)), shipping_address_name (varchar(140)), shipping_address (text), dispatch_address_name (varchar(140)), dispatch_address (text), company_address (varchar(140)), company_address_display (text), company_contact_person (varchar(140)), tc_name (varchar(140)), terms (longtext), per_billed (decimal(21,9)), status (varchar(140)), per_installed (decimal(21,9)), installation_status (varchar(140)), per_returned (decimal(21,9)), transporter (varchar(140)), driver (varchar(140)), lr_no (varchar(140)), vehicle_no (varchar(140)), transporter_name (varchar(140)), driver_name (varchar(140)), lr_date (date), po_no (text), po_date (date), sales_partner (varchar(140)), amount_eligible_for_commission (decimal(21,9)), commission_rate (decimal(21,9)), total_commission (decimal(21,9)), auto_repeat (varchar(140)), letter_head (varchar(140)), print_without_amount (int(1)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(140)), is_internal_customer (int(1)), represents_company (varchar(140)), inter_company_reference (varchar(140)), customer_group (varchar(140)), territory (varchar(140)), source (varchar(140)), campaign (varchar(140)), excise_page (varchar(140)), instructions (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabDelivery Note Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), barcode (varchar(140)), has_item_scanned (int(1)), item_code (varchar(140)), item_name (varchar(140)), customer_item_code (varchar(140)), description (longtext), brand (varchar(140)), item_group (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), returned_qty (decimal(21,9)), price_list_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), stock_uom_rate (decimal(21,9)), is_free_item (int(1)), grant_commission (int(1)), net_rate (decimal(21,9)), net_amount (decimal(21,9)), item_tax_template (varchar(140)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), billed_amt (decimal(21,9)), incoming_rate (decimal(21,6)), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), warehouse (varchar(140)), target_warehouse (varchar(140)), quality_inspection (varchar(140)), allow_zero_valuation_rate (int(1)), against_sales_order (varchar(140)), so_detail (varchar(140)), against_sales_invoice (varchar(140)), si_detail (varchar(140)), dn_detail (varchar(140)), against_pick_list (varchar(140)), pick_list_item (varchar(140)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), serial_no (text), batch_no (varchar(140)), actual_qty (decimal(21,9)), actual_batch_qty (decimal(21,9)), company_total_stock (decimal(21,9)), installed_qty (decimal(21,9)), packed_qty (decimal(21,9)), received_qty (decimal(21,9)), expense_account (varchar(140)), item_tax_rate (text), material_request (varchar(140)), purchase_order (varchar(140)), purchase_order_item (varchar(140)), material_request_item (varchar(140)), cost_center (varchar(140)), project (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDelivery Stop
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), customer (varchar(140)), address (varchar(140)), locked (int(1)), customer_address (text), visited (int(1)), delivery_note (varchar(140)), grand_total (decimal(21,9)), contact (varchar(140)), email_sent_to (varchar(140)), customer_contact (text), distance (decimal(21,2)), estimated_arrival (datetime(6)), lat (decimal(21,9)), uom (varchar(140)), lng (decimal(21,9)), details (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDelivery Trip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), email_notification_sent (int(1)), driver (varchar(140)), driver_name (varchar(140)), driver_email (varchar(140)), driver_address (varchar(140)), total_distance (decimal(21,2)), uom (varchar(140)), vehicle (varchar(140)), departure_time (datetime(6)), employee (varchar(140)), status (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDepartment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), department_name (varchar(140)), parent_department (varchar(140)), company (varchar(140)), is_group (int(1)), disabled (int(1)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), payroll_cost_center (varchar(140)), leave_block_list (varchar(140))

## tabDepartment Approver
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), approver (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabdepartment_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), deptid (int(11)), deptname (varchar(140)), deptinitials (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDepartment_prornd
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), dept_id (varchar(140)), dept_name (varchar(140)), parent (varchar(140)), parenttype (varchar(140)), parentfield (varchar(140)), dept_head (varchar(140)), dept_initials (varchar(140))

## tabDependent Task
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), task (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDeposit slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), category (varchar(140)), fund_received_ref (varchar(140)), project_title (varchar(140)), principal_investigator (varchar(140)), consultancy_event_title (varchar(140)), principal_consultant_organizer (varchar(140)), client (varchar(140)), funding_agency (varchar(140)), gstin_of_funding_agency (varchar(140)), iitg_invoice_no (varchar(140)), bank (varchar(140)), amount_inclusive_of_gst (decimal(21,9)), ecs_acc_no (varchar(140)), igst_18 (decimal(21,9)), cgst_9 (decimal(21,9)), sgst_9 (decimal(21,9)), overhead_amount (decimal(21,9)), amount_after_gst_tds (decimal(21,9)), total_cost_x (decimal(21,9)), consultancy_charge_y (decimal(21,9)), operational_charge_z (decimal(21,9)), overhead_from_z_multiplier (decimal(21,9)), total_overhead_y_multiplier (decimal(21,9)), total_overhead_z_multiplier (decimal(21,9)), institute_share_multiplier (decimal(21,9)), overhead_from_z_amount (decimal(21,9)), total_overhead_amount (decimal(21,9)), institute_share_amount (decimal(21,9)), total_overhead_institute_share (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDeposit Slip Credit Distribution
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), recipient_name (date), percentage_of_overhead (decimal(21,9)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDeposit Slip ECS Date
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ecs_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDeposit Slip Project Credit
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_number (varchar(140)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDepreciation Schedule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), schedule_date (date), depreciation_amount (decimal(21,9)), accumulated_depreciation_amount (decimal(21,9)), journal_entry (varchar(140)), shift (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDesignation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), designation_name (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), appraisal_template (varchar(140))

## tabDesignation Skill
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), skill (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabdesignation_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), desigid (int(11)), designame (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDesignation_prornd
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), designation_prornd (varchar(140)), specify_other_designation (varchar(140)), designation_type (varchar(140))

## tabDesktop Icon
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), module_name (varchar(140)), label (varchar(140)), standard (int(1)), custom (int(1)), app (varchar(140)), description (text), category (varchar(140)), hidden (int(1)), blocked (int(1)), force_show (int(1)), type (varchar(140)), _doctype (varchar(140)), _report (varchar(140)), link (text), color (varchar(140)), icon (varchar(140)), reverse (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDetails Of Honorarium
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), username (varchar(140)), fullname (varchar(140)), designation (varchar(140)), department (varchar(140)), employee_roll_number (varchar(140)), nature_of_work (varchar(140)), from_date (date), to_date (date), bank_acc_number (varchar(140)), ifsc_code (varchar(140)), amount (decimal(21,9)), authority_approval_consent (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDirect Purchase
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), register_for (varchar(140)), project_no (varchar(140)), applicant_name (varchar(140)), applicant_department (varchar(140)), applicant_designation (varchar(140)), applying_for_name (varchar(140)), applying_for_department (varchar(140)), applying_for_designation (varchar(140)), account_head (varchar(140)), total_estimate (varchar(140)), is_sanctioned (varchar(140)), upload_detailed_specification (text), comments_if_any (text), dec_1 (int(1)), dec_2 (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), is_foreign (varchar(140)), dp_other_pi (varchar(140)), dp_other_pi_id (varchar(140)), currency (varchar(140))

## tabDisbursal Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), name_as_per_in_back_account (varchar(140)), disbursal_employee_student (varchar(140)), designation (varchar(140)), disbursal_employee_number_or_role_no (varchar(140)), disbursal_pdf_no_or_bank_account_no (varchar(140)), disbursal_amount (decimal(21,9)), disbursal_personal_share (decimal(21,9)), disbursal_institute_share (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), web_mail_id (varchar(140)), name1 (varchar(140)), emp_id (varchar(140)), disbursal_account_no (varchar(140))

## tabDisbursal of Consultancy
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), webmail_id (varchar(140)), pi_name (varchar(140)), employee_id (varchar(140)), disbursal_project_number (varchar(140)), project_title (longtext), date_of_registration (date), date_of_completion (date), total_amount_received (decimal(21,9)), current_balance (decimal(21,9)), total_disbursal_amount (decimal(21,9)), total_personal_share (decimal(21,9)), total_institute_share (decimal(21,9)), idf (decimal(21,9)), dpf (decimal(21,9)), staff_welfare_fund (decimal(21,9)), student_welfare_fund (decimal(21,9)), please_attach_a_copy_of_completion_report (text), disbursal_additional_documents (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140))

## tabDisbursal of Honorarium
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), reference_application_number (varchar(140)), applying_for_self_or_other (varchar(140)), project_no (varchar(140)), webmail_id (varchar(140)), name_of_applicant (varchar(140)), designation_of_applicant (varchar(140)), applicant_department (varchar(140)), webmail_id_for (varchar(140)), name_of_applicant_for (varchar(140)), designation_of_applicant_for (varchar(140)), department_for (varchar(140)), account_head (varchar(140)), total_amount (decimal(21,9)), approval_comp_authority (varchar(140)), attached_approvals (text), additional_documents (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_name (longtext), workflow_state (varchar(140)), send_to_director (int(1)), director_signed_pdf (varchar(140))

## tabDisbursement of Honorarium
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), webmail_id (varchar(140)), pi_name (varchar(140)), emp_id (varchar(140)), project_number (varchar(140)), account_head (varchar(140)), total_disbursal_amount (decimal(21,9)), honorarium_attachments (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDiscounted Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_invoice (varchar(140)), customer (varchar(140)), posting_date (date), outstanding_amount (decimal(21,9)), debit_to (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDiscussion Reply
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), topic (varchar(140)), reply (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDiscussion Topic
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), reference_doctype (varchar(140)), reference_docname (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDocField
name (varchar(255)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(255)), owner (varchar(255)), docstatus (int(1)), parent (varchar(255)), parentfield (varchar(255)), parenttype (varchar(255)), idx (int(8)), fieldname (varchar(140)), label (varchar(140)), oldfieldname (varchar(140)), fieldtype (varchar(140)), oldfieldtype (varchar(140)), options (text), search_index (int(1)), show_dashboard (int(1)), hidden (int(1)), set_only_once (int(1)), allow_in_quick_entry (int(1)), print_hide (int(1)), report_hide (int(1)), reqd (int(1)), bold (int(1)), in_global_search (int(1)), collapsible (int(1)), unique (int(1)), no_copy (int(1)), allow_on_submit (int(1)), show_preview_popup (int(1)), trigger (varchar(255)), collapsible_depends_on (longtext), mandatory_depends_on (longtext), read_only_depends_on (longtext), depends_on (longtext), permlevel (int(11)), ignore_user_permissions (int(1)), width (varchar(10)), print_width (varchar(10)), columns (int(11)), default (text), description (text), in_list_view (int(1)), fetch_if_empty (int(1)), in_filter (int(1)), remember_last_selected_value (int(1)), ignore_xss_filter (int(1)), print_hide_if_no_value (int(1)), allow_bulk_edit (int(1)), in_standard_filter (int(1)), in_preview (int(1)), read_only (int(1)), precision (varchar(140)), max_height (varchar(10)), length (int(11)), translatable (int(1)), hide_border (int(1)), hide_days (int(1)), hide_seconds (int(1)), non_negative (int(1)), is_virtual (int(1)), sort_options (int(1)), link_filters (longtext), fetch_from (text), show_on_timeline (int(1)), make_attachment_public (int(1)), documentation_url (varchar(140)), placeholder (varchar(140))

## tabDocPerm
name (varchar(255)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(255)), owner (varchar(255)), docstatus (int(1)), parent (varchar(255)), parentfield (varchar(255)), parenttype (varchar(255)), idx (int(8)), permlevel (int(11)), role (varchar(140)), match (varchar(255)), read (int(1)), write (int(1)), create (int(1)), submit (int(1)), cancel (int(1)), delete (int(1)), amend (int(1)), report (int(1)), export (int(1)), import (int(1)), share (int(1)), print (int(1)), email (int(1)), if_owner (int(1)), select (int(1))

## tabDocShare
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), share_doctype (varchar(140)), share_name (varchar(140)), read (int(1)), write (int(1)), share (int(1)), submit (int(1)), everyone (int(1)), notify_by_email (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDocType
name (varchar(255)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(255)), owner (varchar(255)), docstatus (int(1)), idx (int(8)), search_fields (varchar(140)), issingle (int(1)), is_virtual (int(1)), is_tree (int(1)), istable (int(1)), editable_grid (int(1)), track_changes (int(1)), module (varchar(140)), restrict_to_domain (varchar(140)), app (varchar(255)), autoname (varchar(140)), naming_rule (varchar(40)), title_field (varchar(140)), image_field (varchar(140)), timeline_field (varchar(140)), sort_field (varchar(140)), sort_order (varchar(140)), description (text), colour (varchar(255)), read_only (int(1)), in_create (int(1)), menu_index (int(11)), parent_node (varchar(255)), smallicon (varchar(255)), allow_copy (int(1)), allow_rename (int(1)), allow_import (int(1)), hide_toolbar (int(1)), track_seen (int(1)), max_attachments (int(11)), print_outline (varchar(255)), document_type (varchar(140)), icon (varchar(140)), color (varchar(140)), tag_fields (varchar(255)), subject (varchar(255)), _last_update (varchar(32)), engine (varchar(140)), default_print_format (varchar(140)), is_submittable (int(1)), show_name_in_global_search (int(1)), _user_tags (text), custom (int(1)), beta (int(1)), has_web_view (int(1)), allow_guest_to_view (int(1)), route (varchar(140)), is_published_field (varchar(140)), website_search_field (varchar(140)), email_append_to (int(1)), subject_field (varchar(140)), sender_field (varchar(140)), show_title_field_in_link (int(1)), migration_hash (varchar(140)), translated_doctype (int(1)), is_calendar_and_gantt (int(1)), quick_entry (int(1)), grid_page_length (int(11)), track_views (int(1)), queue_in_background (int(1)), documentation (varchar(140)), nsm_parent_field (varchar(140)), allow_events_in_timeline (int(1)), allow_auto_repeat (int(1)), make_attachments_public (int(1)), default_view (varchar(140)), force_re_route_to_default_view (int(1)), show_preview_popup (int(1)), default_email_template (varchar(140)), sender_name_field (varchar(140)), protect_attached_files (int(1)), index_web_pages_for_search (int(1)), row_format (varchar(140)), _comments (text), _assign (text), _liked_by (text), beneficiary_name (varchar(140)), rows_threshold_for_grid_search (int(11)), recipient_account_field (varchar(140))

## tabDocType Action
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), idx (int(8)), label (varchar(140)), group (varchar(140)), action_type (varchar(140)), action (text), hidden (int(1)), custom (int(1))

## tabDocType Layout
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), route (varchar(140)), client_script (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDocType Layout Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), fieldname (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDocType Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), idx (int(8)), group (varchar(140)), link_doctype (varchar(140)), link_fieldname (varchar(140)), parent_doctype (varchar(140)), table_fieldname (varchar(140)), hidden (int(1)), is_child_table (int(1)), custom (int(1))

## tabDocType State
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), color (varchar(140)), custom (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDocument Follow
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ref_doctype (varchar(140)), ref_docname (varchar(140)), user (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDocument Naming Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), disabled (int(1)), priority (int(11)), prefix (varchar(140)), counter (int(11)), prefix_digits (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDocument Naming Rule Condition
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), field (varchar(140)), condition (varchar(140)), value (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDocument Share Key
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_docname (varchar(140)), key (varchar(140)), expires_on (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDomain
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), domain (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDowntime Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), workstation (varchar(140)), operator (varchar(140)), from_time (datetime(6)), to_time (datetime(6)), downtime (decimal(21,9)), stop_reason (varchar(140)), remarks (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDPF Credit Distribution
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), select_dpf_dept_center_school (varchar(140)), department_id (varchar(140)), dpf_percentage (decimal(21,9)), dpf_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabdp_po
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), direct_purchase_ref (varchar(140)), sanction_sheet_ref (varchar(140)), vendor_name_address (text), po_number (varchar(140)), po_date (date), quotation_ref_no (varchar(140)), applicant (varchar(140)), department (varchar(140)), account_head (varchar(140)), funding_agency (varchar(140)), firm_name_address (text), project_no (varchar(140)), file_no (varchar(140)), grand_total (decimal(21,9)), amount_in_words (varchar(140)), terms_and_conditions (longtext), signee_name (varchar(140)), signee_designation (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabdp_po_item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_name (varchar(140)), make (varchar(140)), model (varchar(140)), qty (decimal(21,9)), unit_price (decimal(21,9)), discount (decimal(21,9)), gst (decimal(21,9)), total (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDriver
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), full_name (varchar(140)), status (varchar(140)), transporter (varchar(140)), employee (varchar(140)), cell_number (varchar(140)), address (varchar(140)), license_number (varchar(140)), issuing_date (date), expiry_date (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDriving License Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), class (varchar(140)), description (varchar(140)), issuing_date (date), expiry_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDunning
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), customer (varchar(140)), customer_name (varchar(140)), company (varchar(140)), posting_date (date), posting_time (time(6)), status (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), dunning_type (varchar(140)), rate_of_interest (decimal(21,9)), total_interest (decimal(21,2)), dunning_fee (decimal(21,2)), dunning_amount (decimal(21,9)), base_dunning_amount (decimal(21,9)), spacer (varchar(140)), total_outstanding (decimal(21,9)), grand_total (decimal(21,2)), language (varchar(140)), body_text (longtext), letter_head (varchar(140)), closing_text (longtext), income_account (varchar(140)), cost_center (varchar(140)), amended_from (varchar(140)), customer_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (varchar(140)), company_address (varchar(140)), company_address_display (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDunning Letter Text
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), language (varchar(140)), is_default_language (int(1)), body_text (longtext), closing_text (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabDunning Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), dunning_type (varchar(140)), is_default (int(1)), company (varchar(140)), dunning_fee (decimal(21,9)), rate_of_interest (decimal(21,9)), income_account (varchar(140)), cost_center (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabDynamic Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), link_doctype (varchar(140)), link_name (varchar(140)), link_title (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabE Non Routine Deposit Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_title (varchar(140)), principal_investigator (varchar(140)), client (varchar(140)), funding_agency (varchar(140)), gstin_of_funding_agency (varchar(140)), ecs_ac_no (varchar(140)), bank (varchar(140)), amount_inclusive_of_gst (decimal(21,9)), igst_18 (decimal(21,9)), consultancy_fee_x (decimal(21,9)), overhead_multiplier (decimal(21,9)), overhead_amount (decimal(21,9)), total_gst (decimal(21,9)), total_budget (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), category_e (varchar(140)), fund_received_ref (varchar(140)), income_tax_tds (decimal(21,9)), gst_tds_2 (decimal(21,9)), amount_actually_received (decimal(21,9)), cgst_9 (decimal(21,9)), sgst_9 (decimal(21,9)), overhead_source_head (varchar(140)), gst_source_head (varchar(140))

## tabEmail Account
(columns omitted)

## tabEmail Campaign
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), campaign_name (varchar(140)), email_campaign_for (varchar(140)), recipient (varchar(140)), sender (varchar(140)), start_date (date), end_date (date), status (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Digest
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), company (varchar(140)), frequency (varchar(140)), next_send (varchar(140)), income (int(1)), expenses_booked (int(1)), income_year_to_date (int(1)), expense_year_to_date (int(1)), bank_balance (int(1)), credit_balance (int(1)), invoiced_amount (int(1)), payables (int(1)), sales_orders_to_bill (int(1)), purchase_orders_to_bill (int(1)), sales_order (int(1)), purchase_order (int(1)), sales_orders_to_deliver (int(1)), purchase_orders_to_receive (int(1)), sales_invoice (int(1)), purchase_invoice (int(1)), new_quotations (int(1)), pending_quotations (int(1)), issue (int(1)), project (int(1)), purchase_orders_items_overdue (int(1)), calendar_events (int(1)), todo_list (int(1)), notifications (int(1)), add_quote (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Digest Recipient
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), recipient (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmail Domain
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), domain_name (varchar(140)), email_server (varchar(140)), use_imap (int(1)), use_ssl (int(1)), use_starttls (int(1)), incoming_port (varchar(140)), attachment_limit (int(11)), smtp_server (varchar(140)), use_tls (int(1)), use_ssl_for_outgoing (int(1)), smtp_port (varchar(140)), append_emails_to_sent_folder (int(1)), sent_folder_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Flag Queue
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_completed (int(1)), communication (varchar(140)), action (varchar(140)), email_account (varchar(140)), uid (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), total_subscribers (int(11)), confirmation_email_template (varchar(140)), welcome_email_template (varchar(140)), welcome_url (varchar(140)), add_query_parameters (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Group Member
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_group (varchar(140)), email (varchar(140)), unsubscribed (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Manager
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), module (varchar(140)), enabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), template (varchar(140)), notify_pending_action (int(1))

## tabEmail Manager Status
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), template (varchar(140)), role (varchar(140))

## tabEmail Notification Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template_name (varchar(140)), category (varchar(140)), is_active (int(1)), content (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail OTP__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_u_r (varchar(140)), universal_user_u_r (varchar(140)), otp_u_r (varchar(140)), otp_hash_u_r (varchar(140)), purpose_u_r (varchar(140)), expiry_time_u_r (datetime(6)), last_sent_at_u_r (datetime(6)), is_verified_u_r (int(1)), verified_at_u_r (datetime(6)), is_expired_u_r (int(1)), otp_attempts_u_r (int(11)), resent_count_u_r (int(11)), naming_series (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Queue
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sender (varchar(140)), show_as_cc (text), message (longtext), status (varchar(140)), error (longtext), message_id (text), reference_doctype (varchar(140)), reference_name (varchar(140)), communication (varchar(140)), send_after (datetime(6)), priority (int(11)), add_unsubscribe_link (int(1)), unsubscribe_param (varchar(140)), unsubscribe_method (varchar(140)), expose_recipients (varchar(140)), attachments (longtext), retry (int(11)), email_account (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Queue Recipient
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), recipient (varchar(140)), status (varchar(140)), error (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmail Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_id (varchar(140)), is_spam (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Send Logs
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), module (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), previous_status (varchar(140)), new_status (varchar(140)), recipients (text), subject (varchar(140)), template_reference (varchar(140)), task_id (varchar(140)), attempt_number (int(11)), retry_count (int(11)), status (varchar(140)), final_result (varchar(140)), error_message (longtext), sent_at (datetime(6)), last_retry_at (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), notification_type (varchar(140)), recipient_user (varchar(140)), stage (varchar(140)), trigger_source (varchar(140)), event_key (varchar(140)), remarks (text)

## tabEmail Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (varchar(140)), use_html (int(1)), response_html (longtext), response (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmail Unsubscribe
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), global_unsubscribe (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), naming_series (varchar(140)), first_name (varchar(140)), middle_name (varchar(140)), last_name (varchar(140)), employee_name (varchar(140)), gender (varchar(140)), date_of_birth (date), salutation (varchar(140)), date_of_joining (date), image (text), status (varchar(140)), user_id (varchar(140)), create_user_permission (int(1)), company (varchar(140)), department (varchar(140)), employee_number (varchar(140)), designation (varchar(140)), reports_to (varchar(140)), branch (varchar(140)), scheduled_confirmation_date (date), final_confirmation_date (date), contract_end_date (date), notice_number_of_days (int(11)), date_of_retirement (date), cell_number (varchar(140)), personal_email (varchar(140)), company_email (varchar(140)), prefered_contact_email (varchar(140)), prefered_email (varchar(140)), unsubscribed (int(1)), current_address (text), current_accommodation_type (varchar(140)), permanent_address (text), permanent_accommodation_type (varchar(140)), person_to_be_contacted (varchar(140)), emergency_phone_number (varchar(140)), relation (varchar(140)), attendance_device_id (varchar(140)), holiday_list (varchar(140)), ctc (decimal(21,9)), salary_currency (varchar(140)), salary_mode (varchar(140)), bank_name (varchar(140)), bank_ac_no (varchar(140)), iban (varchar(140)), marital_status (varchar(140)), family_background (text), blood_group (varchar(140)), health_details (text), passport_number (varchar(140)), valid_upto (date), date_of_issue (date), place_of_issue (varchar(140)), bio (longtext), resignation_letter_date (date), relieving_date (date), held_on (date), new_workplace (varchar(140)), leave_encashed (varchar(140)), encashment_date (date), reason_for_leaving (text), feedback (text), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), employment_type (varchar(140)), grade (varchar(140)), job_applicant (varchar(140)), default_shift (varchar(140)), expense_approver (varchar(140)), leave_approver (varchar(140)), shift_request_approver (varchar(140)), payroll_cost_center (varchar(140)), health_insurance_provider (varchar(140)), health_insurance_no (varchar(140)), pan_number (varchar(140)), provident_fund_account (varchar(140)), ifsc_code (varchar(140)), micr_code (varchar(140))

## tabEmployee Advance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), posting_date (date), company (varchar(140)), department (varchar(140)), currency (varchar(140)), exchange_rate (decimal(21,9)), purpose (text), advance_amount (decimal(21,9)), paid_amount (decimal(21,9)), pending_amount (decimal(21,9)), claimed_amount (decimal(21,9)), return_amount (decimal(21,9)), advance_account (varchar(140)), mode_of_payment (varchar(140)), repay_unclaimed_amount_from_salary (int(1)), status (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Benefit Application
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), date (date), payroll_period (varchar(140)), company (varchar(140)), amended_from (varchar(140)), currency (varchar(140)), max_benefits (decimal(21,9)), remaining_benefit (decimal(21,9)), total_amount (decimal(21,9)), pro_rata_dispensed_amount (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Benefit Application Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), earning_component (varchar(140)), pay_against_benefit_claim (int(1)), max_benefit_amount (decimal(21,9)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Benefit Claim
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), claim_date (date), currency (varchar(140)), company (varchar(140)), amended_from (varchar(140)), earning_component (varchar(140)), max_amount_eligible (decimal(21,9)), pay_against_benefit_claim (int(1)), claimed_amount (decimal(21,9)), salary_slip (varchar(140)), attachments (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Boarding Activity
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), activity_name (varchar(140)), user (varchar(140)), role (varchar(140)), begin_on (int(11)), duration (int(11)), task (varchar(140)), task_weight (decimal(21,9)), required_for_employee_creation (int(1)), description (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Checkin
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), log_type (varchar(140)), shift (varchar(140)), time (datetime(6)), device_id (varchar(140)), skip_auto_attendance (int(1)), attendance (varchar(140)), latitude (decimal(21,7)), longitude (decimal(21,7)), geolocation (longtext), shift_start (datetime(6)), shift_end (datetime(6)), offshift (int(1)), shift_actual_start (datetime(6)), shift_actual_end (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Cost Center
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), cost_center (varchar(140)), percentage (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Education
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), school_univ (text), qualification (varchar(140)), level (varchar(140)), year_of_passing (int(11)), class_per (varchar(140)), maj_opt_subj (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee External Work History
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company_name (varchar(140)), designation (varchar(140)), salary (decimal(21,9)), address (text), contact (varchar(140)), total_experience (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Feedback Criteria
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), criteria (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Feedback Rating
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), criteria (varchar(140)), per_weightage (decimal(21,9)), rating (decimal(3,2)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Grade
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), default_salary_structure (varchar(140)), currency (varchar(140)), default_base_pay (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Grievance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (varchar(140)), raised_by (varchar(140)), employee_name (varchar(140)), designation (varchar(140)), date (date), status (varchar(140)), reports_to (varchar(140)), grievance_against_party (varchar(140)), grievance_against (varchar(140)), grievance_type (varchar(140)), associated_document_type (varchar(140)), associated_document (varchar(140)), description (text), cause_of_grievance (text), resolved_by (varchar(140)), resolution_date (date), employee_responsible (varchar(140)), resolution_detail (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee_group_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Group Table
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), user_id (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Health Insurance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), health_insurance_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee ID Card
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workflow_state (varchar(140)), email__ (varchar(140)), username__ (varchar(140)), emp_id__ (varchar(140)), project_number__ (varchar(140)), full_name__ (varchar(140)), dob__ (date), blood_group__ (varchar(140)), marital_status__ (varchar(140)), spouse_name__ (varchar(140)), phone__ (varchar(140)), emergency_phone__ (varchar(140)), designation__ (varchar(140)), department_name__ (varchar(140)), issue_date__ (date), valid_upto__ (date), present_address__ (text), permanent_address__ (text), photo_path__ (text), sign_path__ (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Incentive
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), amended_from (varchar(140)), company (varchar(140)), department (varchar(140)), salary_component (varchar(140)), currency (varchar(140)), payroll_date (date), incentive_amount (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Internal Work History
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), branch (varchar(140)), department (varchar(140)), designation (varchar(140)), from_date (date), to_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Onboarding
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), job_applicant (varchar(140)), job_offer (varchar(140)), employee_onboarding_template (varchar(140)), company (varchar(140)), boarding_status (varchar(140)), project (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), designation (varchar(140)), employee_grade (varchar(140)), holiday_list (varchar(140)), date_of_joining (date), boarding_begins_on (date), notify_users_by_email (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Onboarding Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), company (varchar(140)), department (varchar(140)), designation (varchar(140)), employee_grade (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Other Income
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), amended_from (varchar(140)), company (varchar(140)), payroll_period (varchar(140)), source (varchar(140)), amount (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Performance Feedback
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), designation (varchar(140)), company (varchar(140)), reviewer (varchar(140)), reviewer_name (varchar(140)), reviewer_designation (varchar(140)), user (varchar(140)), added_on (datetime(6)), appraisal_cycle (varchar(140)), appraisal (varchar(140)), total_score (decimal(21,9)), feedback (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Promotion
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), salary_currency (varchar(140)), promotion_date (date), company (varchar(140)), current_ctc (decimal(21,9)), revised_ctc (decimal(21,9)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Property History
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), property (varchar(140)), current (varchar(140)), new (varchar(140)), fieldname (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Referral
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), first_name (varchar(140)), last_name (varchar(140)), full_name (varchar(140)), date (date), status (varchar(140)), for_designation (varchar(140)), email (varchar(140)), contact_no (varchar(140)), resume_link (varchar(140)), current_employer (varchar(140)), current_job_title (varchar(140)), resume (text), referrer (varchar(140)), referrer_name (varchar(140)), is_applicable_for_referral_bonus (int(1)), referral_payment_status (varchar(140)), department (varchar(140)), qualification_reason (longtext), work_references (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Separation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), designation (varchar(140)), employee_grade (varchar(140)), company (varchar(140)), boarding_status (varchar(140)), resignation_letter_date (date), boarding_begins_on (date), project (varchar(140)), employee_separation_template (varchar(140)), notify_users_by_email (int(1)), exit_interview (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Separation Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), company (varchar(140)), department (varchar(140)), designation (varchar(140)), employee_grade (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Skill
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), skill (varchar(140)), proficiency (decimal(3,2)), evaluation_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Skill Map
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), designation (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Tax Exemption Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), max_amount (decimal(21,9)), is_active (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Tax Exemption Declaration
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), company (varchar(140)), payroll_period (varchar(140)), currency (varchar(140)), amended_from (varchar(140)), total_declared_amount (decimal(21,9)), total_exemption_amount (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), monthly_house_rent (decimal(21,9)), rented_in_metro_city (int(1)), salary_structure_hra (decimal(21,9)), annual_hra_exemption (decimal(21,9)), monthly_hra_exemption (decimal(21,9))

## tabEmployee Tax Exemption Declaration Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), exemption_sub_category (varchar(140)), exemption_category (varchar(140)), max_amount (decimal(21,9)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Tax Exemption Proof Submission
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), currency (varchar(140)), amended_from (varchar(140)), submission_date (date), payroll_period (varchar(140)), company (varchar(140)), total_actual_amount (decimal(21,9)), exemption_amount (decimal(21,9)), attachments (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), house_rent_payment_amount (decimal(21,9)), rented_in_metro_city (int(1)), rented_from_date (date), rented_to_date (date), monthly_house_rent (decimal(21,9)), monthly_hra_exemption (decimal(21,9)), total_eligible_hra_exemption (decimal(21,9))

## tabEmployee Tax Exemption Proof Submission Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), exemption_sub_category (varchar(140)), exemption_category (varchar(140)), max_amount (decimal(21,9)), amount (decimal(21,9)), type_of_proof (varchar(140)), attach_proof (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Tax Exemption Sub Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), exemption_category (varchar(140)), max_amount (decimal(21,9)), is_active (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployee Training
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), training (varchar(140)), training_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEmployee Transfer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), transfer_date (date), company (varchar(140)), new_company (varchar(140)), department (varchar(140)), reallocate_leaves (int(1)), create_new_employee_id (int(1)), new_employee_id (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEmployeeClass_prornd
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), empclass_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_path (varchar(140))

## tabEmployment Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee_type_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEndorsement Data
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_ref_num (varchar(140)), project_no (varchar(140)), _seen (text), endorsement_html (longtext)

## tabEnergy Point Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), type (varchar(140)), points (int(11)), rule (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), reverted (int(1)), revert_of (varchar(140)), reason (text), seen (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEnergy Point Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), rule_name (varchar(140)), reference_doctype (varchar(140)), for_doc_event (varchar(140)), field_to_check (varchar(140)), points (int(11)), for_assigned_users (int(1)), user_field (varchar(140)), multiplier_field (varchar(140)), max_points (int(11)), apply_only_once (int(1)), condition (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabError Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), seen (int(1)), reference_doctype (varchar(140)), reference_name (varchar(140)), method (longtext), error (longtext), trace_id (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabEvent
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (text), event_category (varchar(140)), event_type (varchar(140)), color (varchar(140)), repeat_this_event (int(1)), location (varchar(140)), starts_on (datetime(6)), ends_on (datetime(6)), status (varchar(140)), sender (varchar(140)), attending (varchar(140)), all_day (int(1)), sync_with_google_calendar (int(1)), add_video_conferencing (int(1)), google_calendar (varchar(140)), google_calendar_id (varchar(140)), google_calendar_event_id (varchar(320)), google_meet_link (text), pulled_from_google_calendar (int(1)), repeat_on (varchar(140)), repeat_till (date), monday (int(1)), tuesday (int(1)), wednesday (int(1)), thursday (int(1)), friday (int(1)), saturday (int(1)), sunday (int(1)), description (longtext), reference_doctype (varchar(140)), reference_docname (varchar(140)), send_reminder (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabEvent Notifications
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), type (varchar(140)), before (int(11)), interval (varchar(140)), time (time(6)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabEvent Participants
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_docname (varchar(140)), email (varchar(140)), attending (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExchange Rate Revaluation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), posting_date (date), rounding_loss_allowance (decimal(21,9)), company (varchar(140)), gain_loss_unbooked (decimal(21,9)), gain_loss_booked (decimal(21,9)), total_gain_loss (decimal(21,9)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabExchange Rate Revaluation Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), party_type (varchar(140)), party (varchar(140)), account_currency (varchar(140)), balance_in_account_currency (decimal(21,9)), new_balance_in_account_currency (decimal(21,9)), current_exchange_rate (decimal(21,9)), new_exchange_rate (decimal(21,9)), balance_in_base_currency (decimal(21,9)), new_balance_in_base_currency (decimal(21,9)), gain_loss (decimal(21,9)), zero_balance (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExit Interview
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), email (varchar(140)), company (varchar(140)), status (varchar(140)), date (date), department (varchar(140)), designation (varchar(140)), reports_to (varchar(140)), date_of_joining (date), relieving_date (date), ref_doctype (varchar(140)), questionnaire_email_sent (int(1)), reference_document_name (varchar(140)), interview_summary (longtext), employee_status (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabExpected Skill Set
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), skill (varchar(140)), description (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExpenditure Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), expenditure_date (date), vendors_name (varchar(140)), particulars (varchar(140)), amount_in_rs (decimal(21,9)), attachments_optional (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExpense Claim
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), company (varchar(140)), expense_approver (varchar(140)), approval_status (varchar(140)), total_sanctioned_amount (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), total_advance_amount (decimal(21,9)), grand_total (decimal(21,9)), total_claimed_amount (decimal(21,9)), total_amount_reimbursed (decimal(21,9)), posting_date (date), is_paid (int(1)), mode_of_payment (varchar(140)), payable_account (varchar(140)), clearance_date (date), remark (text), project (varchar(140)), cost_center (varchar(140)), status (varchar(140)), task (varchar(140)), amended_from (varchar(140)), delivery_trip (varchar(140)), vehicle_log (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabExpense Claim Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), default_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExpense Claim Advance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee_advance (varchar(140)), posting_date (date), advance_paid (decimal(21,9)), unclaimed_amount (decimal(21,9)), return_amount (decimal(21,9)), allocated_amount (decimal(21,9)), advance_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExpense Claim Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), expense_date (date), expense_type (varchar(140)), default_account (varchar(140)), description (longtext), amount (decimal(21,9)), sanctioned_amount (decimal(21,9)), cost_center (varchar(140)), project (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExpense Claim Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), deferred_expense_account (int(1)), expense_type (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabExpense Taxes and Charges
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_head (varchar(140)), rate (decimal(21,9)), tax_amount (decimal(21,9)), total (decimal(21,9)), description (text), cost_center (varchar(140)), project (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabExtension Of Tenure Of Appointment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_title (text), project_number (varchar(140)), completion_date (date), ps_name (text), emp_id (text), ps_designation (text), department (varchar(140)), doj (text), expiry_date (text), last_ext_date (text), no_of_months_worked (text), ext_sought (int(11)), basic_pay (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabFile
name (varchar(255)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(255)), owner (varchar(255)), docstatus (int(1)), parent (varchar(255)), parentfield (varchar(255)), parenttype (varchar(255)), idx (int(8)), file_name (varchar(140)), file_url (longtext), module (varchar(255)), attached_to_name (varchar(140)), file_size (bigint(20)), attached_to_doctype (varchar(140)), is_private (int(1)), file_type (varchar(140)), is_home_folder (int(1)), is_attachments_folder (int(1)), thumbnail_url (text), folder (varchar(255)), is_folder (int(1)), attached_to_field (varchar(140)), old_parent (varchar(140)), content_hash (varchar(140)), uploaded_to_dropbox (int(1)), uploaded_to_google_drive (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabFinal Settlement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), commit_id (varchar(140)), commit_data (longtext), purchase_order_number (varchar(140)), po_total_value (decimal(21,9)), total_committed_till_now (decimal(21,9)), account_head (varchar(140)), purchase_settlement_amount (decimal(21,9)), customer_delivery (varchar(140)), workflow_state (varchar(140)), amended_from (varchar(140)), upload_attachments (text)

## tabFinance Book
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), finance_book_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabFiscal Year
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), year (varchar(140)), disabled (int(1)), is_short_year (int(1)), year_start_date (date), year_end_date (date), auto_created (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabFiscal Year Company
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabForm Tour
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), view_name (varchar(140)), workspace_name (varchar(140)), list_name (varchar(140)), report_name (varchar(140)), dashboard_name (varchar(140)), new_document_form (int(1)), page_name (varchar(140)), reference_doctype (varchar(140)), module (varchar(140)), ui_tour (int(1)), track_steps (int(1)), is_standard (int(1)), save_on_complete (int(1)), first_document (int(1)), include_name_field (int(1)), page_route (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabForm Tour Step
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ui_tour (int(1)), is_table_field (int(1)), title (varchar(140)), parent_fieldname (varchar(140)), fieldname (varchar(140)), element_selector (varchar(140)), parent_element_selector (varchar(140)), description (longtext), ondemand_description (longtext), position (varchar(140)), hide_buttons (int(1)), popover_element (int(1)), modal_trigger (int(1)), offset_x (int(11)), offset_y (int(11)), next_on_click (int(1)), label (varchar(140)), fieldtype (varchar(140)), has_next_condition (int(1)), next_step_condition (longtext), next_form_tour (varchar(140)), child_doctype (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabFull and Final Asset
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference (varchar(140)), asset_name (varchar(140)), date (datetime(6)), actual_cost (decimal(21,9)), cost (decimal(21,9)), account (varchar(140)), action (varchar(140)), status (varchar(140)), description (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabFull and Final Outstanding Statement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), component (varchar(140)), reference_document_type (varchar(140)), reference_document (varchar(140)), account (varchar(140)), paid_via_salary_slip (int(1)), amount (decimal(21,9)), status (varchar(140)), remark (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabFull and Final Statement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), transaction_date (date), company (varchar(140)), status (varchar(140)), amended_from (varchar(140)), date_of_joining (date), relieving_date (date), designation (varchar(140)), department (varchar(140)), total_asset_recovery_cost (decimal(21,9)), total_payable_amount (decimal(21,9)), total_receivable_amount (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabFund Received
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), prjreg_title (varchar(140)), fund_received_ref_number (varchar(140)), fund_received_amt (decimal(21,9)), bank_account (varchar(140)), gst_invoice_issued (varchar(140)), invoice_no (varchar(140)), document_upload (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), sanction_ref_no (varchar(140)), ledger_status (varchar(140))

## tabFund Sanction
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_proposal (varchar(140)), refnum_prj_num (varchar(140)), sanction_workflow_status (varchar(140)), total_sanctioned_amount (decimal(21,9)), sanctioned_letter_no (varchar(140)), sanctioned_letter_date (date), have_fund_details (varchar(140)), project_type_linked (varchar(140)), is_gst_invoice_issued (varchar(140)), invoice_details (varchar(140)), amount_received (decimal(21,9)), iitg_bank_account_number (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), workflow_status (varchar(140))

## tabfundingagency_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), funding_agency_id (varchar(140)), funding_agency_name (varchar(140)), funding_agency_initials (varchar(140)), funding_agency_contact_no (varchar(140)), funding_agency_email (varchar(140)), funding_agency_website (varchar(140)), origin_of_funding_agency (varchar(140)), gstin_of_funding_agency (varchar(140)), funding_agency_type_1 (varchar(140)), ministry_funding_agency (varchar(140)), fundingagency_address (longtext), fundingagency_country (varchar(140)), fundingagency_state (varchar(140)), fundingagency_postalcode (varchar(140)), funding_agency_overhead (decimal(21,9)), funding_agency_bank_acc (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), specify_other_funding_agency_type (varchar(140)), specify_other_ministry (varchar(140))

## tabGender
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), gender (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabGL Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), posting_date (date), transaction_date (date), fiscal_year (varchar(140)), due_date (date), account (varchar(140)), account_currency (varchar(140)), against (text), party_type (varchar(140)), party (varchar(140)), voucher_type (varchar(140)), voucher_no (varchar(140)), voucher_subtype (text), transaction_currency (varchar(140)), against_voucher_type (varchar(140)), against_voucher (varchar(140)), voucher_detail_no (varchar(140)), transaction_exchange_rate (decimal(21,9)), debit_in_account_currency (decimal(21,9)), debit (decimal(21,9)), debit_in_transaction_currency (decimal(21,9)), credit_in_account_currency (decimal(21,9)), credit (decimal(21,9)), credit_in_transaction_currency (decimal(21,9)), cost_center (varchar(140)), project (varchar(140)), finance_book (varchar(140)), company (varchar(140)), is_opening (varchar(140)), is_advance (varchar(140)), to_rename (int(1)), is_cancelled (int(1)), remarks (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabGlobal Search DocType
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabGoal
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), goal_name (varchar(140)), is_group (int(1)), parent_goal (varchar(140)), progress (decimal(21,9)), status (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), company (varchar(140)), user (varchar(140)), start_date (date), end_date (date), appraisal_cycle (varchar(140)), kra (varchar(140)), description (longtext), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabGoogle Calendar
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enable (int(1)), calendar_name (varchar(140)), user (varchar(140)), pull_from_google_calendar (int(1)), sync_as_public (int(1)), push_to_google_calendar (int(1)), google_calendar_id (varchar(140)), refresh_token (text), authorization_code (text), next_sync_token (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabGoogle Contacts
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enable (int(1)), email_id (varchar(140)), last_sync_on (datetime(6)), authorization_code (text), refresh_token (text), next_sync_token (text), pull_from_google_contacts (int(1)), push_to_google_contacts (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabGratuity
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), designation (varchar(140)), current_work_experience (decimal(21,9)), posting_date (date), gratuity_rule (varchar(140)), status (varchar(140)), company (varchar(140)), amended_from (varchar(140)), pay_via_salary_slip (int(1)), amount (decimal(21,9)), paid_amount (decimal(21,9)), payroll_date (date), salary_component (varchar(140)), cost_center (varchar(140)), mode_of_payment (varchar(140)), expense_account (varchar(140)), payable_account (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabGratuity Applicable Component
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), salary_component (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabGratuity Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disable (int(1)), calculate_gratuity_amount_based_on (varchar(140)), total_working_days_per_year (decimal(21,9)), work_experience_calculation_function (varchar(140)), minimum_year_for_gratuity (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabGratuity Rule Slab
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_year (int(11)), to_year (int(11)), fraction_of_applicable_earnings (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabGrievance Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabHas Domain
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), domain (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabHas Role
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), role (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabHelp Article
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), category (varchar(140)), published (int(1)), author (varchar(140)), level (varchar(140)), content (longtext), likes (int(11)), route (varchar(140)), helpful (int(11)), not_helpful (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabHelp Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), category_name (varchar(140)), category_description (text), published (int(1)), help_articles (int(11)), route (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabHoliday
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), holiday_date (date), weekly_off (int(1)), description (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabHoliday List
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), holiday_list_name (varchar(140)), from_date (date), to_date (date), total_holidays (int(11)), weekly_off (varchar(140)), country (varchar(140)), subdivision (varchar(140)), color (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabHomepage Section
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), section_based_on (varchar(140)), no_of_columns (varchar(140)), section_html (longtext), section_order (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabHomepage Section Card
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), subtitle (varchar(140)), image (text), content (text), route (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabhonorarium_table
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), name1 (varchar(140)), emp_id (varchar(140)), designation (varchar(140)), department_section (varchar(140)), nature_of_work (varchar(140)), from (date), to (date), bank_account_number (varchar(140)), ifsc_code (varchar(140)), amount (decimal(21,9)), web_mail_id (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabICSS Indent Cum Sanction Sheet Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), icss_item_name (varchar(140)), icss_item_description (longtext), icss_justification (text), icss_qty (decimal(21,9)), icss_rate (decimal(21,9)), icss_discount_percent (decimal(21,9)), icss_gst_percent (decimal(21,9)), icss_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabICSS Standardized Reason Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), icss_reason (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabICSS_PO
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_number (varchar(140)), icss_number (varchar(140)), indent_type (varchar(140)), po_number (varchar(140)), po_date (date), icss_po_form (longtext), add_of_gst_ (varchar(140)), gst_amount (varchar(140)), grand_total (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabIdentification Document Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), identification_document_type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabIGF Purchase Committee Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), igf_webmail_id (varchar(140)), igf_member_name (varchar(140)), igf_designation (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIGF Purchase Item Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), igf_item_name (varchar(140)), igf_item_description (text), igf_justification (text), igf_quantity (int(11)), igf_estimated_rate (decimal(21,9)), igf_estimated_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIGF Vendor Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), igf_vendor_name (varchar(140)), igf_address_line_1 (varchar(140)), igf_address_line_2 (varchar(140)), igf_address_line_3 (varchar(140)), igf_contact_no (varchar(140)), igf_email_address (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIISI handle research Projects
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_number (varchar(140)), whome_do_you_want_to_show_this (varchar(140)), select_color_to_highlight (varchar(140)), project_category (varchar(140)), title (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), old_project_no (varchar(140))

## tabIMAP Folder
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), folder_name (varchar(140)), append_to (varchar(140)), uidvalidity (varchar(140)), uidnext (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabImport Supplier Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), invoice_series (varchar(140)), company (varchar(140)), item_code (varchar(140)), supplier_group (varchar(140)), tax_account (varchar(140)), default_buying_price_list (varchar(140)), zip_file (text), status (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabIncome Tax Slab
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disabled (int(1)), effective_from (date), company (varchar(140)), currency (varchar(140)), standard_tax_exemption_amount (decimal(21,9)), allow_tax_exemption (int(1)), amended_from (varchar(140)), tax_relief_limit (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), marginal_relief_limit (decimal(21,9))

## tabIncome Tax Slab Other Charges
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (varchar(140)), percent (decimal(21,9)), min_taxable_income (decimal(21,9)), max_taxable_income (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIncoming Call Handling Schedule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), day_of_week (varchar(140)), from_time (time(6)), to_time (time(6)), agent_group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIncoming Call Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), call_routing (varchar(140)), greeting_message (varchar(140)), agent_busy_message (varchar(140)), agent_unavailable_message (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabIncoterm
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), code (varchar(64)), title (varchar(140)), description (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabIndent Cum Sanction Sheet
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), icss_applicant_webmail_id (varchar(140)), icss_applicant_name (varchar(140)), icss_applicant_department__centre__section (varchar(140)), icss_applicant_designation (varchar(140)), icss_applying_for_mail (varchar(140)), icss_applying_for_name (varchar(140)), icss_applying_for_department_centre_section (varchar(140)), icss_applying_for_designation (varchar(140)), icss_account_head (varchar(140)), icss_other_account_head (varchar(140)), icss_indent_type (varchar(140)), icss_item_type (varchar(140)), icss_proprietary_manufacturer (varchar(140)), icss_standardized_manufacturer (varchar(140)), icss_total_basic_value (decimal(21,9)), icss_packing_charges (decimal(21,9)), icss_freight_charges (decimal(21,9)), icss_other_charges (decimal(21,9)), icss_grand_total (decimal(21,9)), icss_amount_in_words (varchar(140)), icss_mode_of_payment (varchar(140)), icss_delivery_period (varchar(140)), icss_warranty_details (text), icss_supplier_name_address (text), icss_supplier_email (varchar(140)), icss_indenter_contact (varchar(140)), icss_funding_agency_sanctioned (varchar(140)), icss_proprietary_certificate (text), icss_original_purchase_order (text), icss_quotation (text), icss_declaration_sanctioned_accept (int(1)), icss_declaration_nonsanctioned_accept (int(1)), icss_repair_item_name (varchar(140)), po_no_under_which_the_item_was_purchased (varchar(140)), icss_repair_justification (text), icss_repair_dimension_weight (varchar(140)), icss_repair_under_warranty (varchar(140)), icss_repair_vendor_details (text), icss_repair_vendor_email (varchar(140)), icss_repair_indenter_contact (varchar(140)), icss_repair_carrier (varchar(140)), icss_repair_expenditure (decimal(21,9)), icss_repair_other_charges (decimal(21,9)), icss_repair_grand_total (decimal(21,9)), icss_repair_grand_total_amount_in_word (varchar(140)), icss_repair_mode_of_payment (varchar(140)), icss_repair_upload_po (text), icss_repair_upload_service_report (text), icss_upload_estimate (text), icss_repair_declaration_checkbox (int(1)), icss_amc_po_number (varchar(140)), icss_amc_po_date (date), icss_amc_basic_value (decimal(21,9)), icss_amc_equipment_name (varchar(140)), icss_amc_equipment_model (varchar(140)), icss_amc_installation_date (date), icss_amc_duration (int(11)), icss_amc_value (decimal(21,9)), icss_amc_other_charges (decimal(21,9)), icss_amc_gst_percent (decimal(21,9)), icss_amc_grand_total (decimal(21,9)), icss_amc_amount_in_words (varchar(140)), icss_amc_proposal_no (varchar(140)), icss_amc_proposal_date (varchar(140)), icss_amc_service_provider (varchar(140)), icss_amc_service_provider_contact (varchar(140)), icss_amc_service_provider_email (varchar(140)), icss_amc_indenter_contact (varchar(140)), icss_amc_payment_term (varchar(140)), icss_amc_previous_service_satisfactory (text), icss_amc_upload_estimate (text), icss_amc_upload_proposal (text), icss_amc_upload_po (text), icss_amc_declaration (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_ref (varchar(140)), project_no (varchar(140)), sub_doctype_reference (varchar(140)), workflow_state (varchar(140)), self_other (varchar(140)), send_to_director (int(1)), director_approval_required (int(1)), director_signed_pdf (text), icss_signed_po_file (text), icss_other_pi (varchar(140)), icss_other_pi_id (varchar(140))

## tabIndent General Form
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), igf_webmail_id (varchar(140)), igf_indenter (varchar(140)), igf_indenter_designation (varchar(140)), igf_webmail_user_id (varchar(140)), igf_employee_code (varchar(140)), igf_project_title (varchar(140)), igf_project_code (varchar(140)), igf_account_head (varchar(140)), igf_department_centre_section (varchar(140)), igf_total_estimate (decimal(21,9)), igf_sanctioned_by_agency (varchar(140)), igf_tender_type (varchar(140)), igf_number_of_bids (varchar(140)), igf_upload_detailed_specification (text), igf_upload_vendor_list (text), igf_declaration_text (int(1)), igf_decl_inr_confirmation (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), send_to_director (int(1)), director_signed_pdf (varchar(140)), igf_other_pi (varchar(140)), igf_other_pi_id (varchar(140))

## tabIndustry Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), industry (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInstallation Note
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), customer (varchar(140)), customer_address (varchar(140)), contact_person (varchar(140)), customer_name (varchar(140)), address_display (text), contact_display (text), contact_mobile (text), contact_email (varchar(140)), territory (varchar(140)), customer_group (varchar(140)), inst_date (date), inst_time (time(6)), status (varchar(140)), company (varchar(140)), amended_from (varchar(140)), remarks (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInstallation Note Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), serial_and_batch_bundle (varchar(140)), serial_no (text), qty (decimal(21,9)), description (longtext), prevdoc_detail_docname (varchar(140)), prevdoc_docname (varchar(140)), prevdoc_doctype (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabInstalled Application
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), app_name (varchar(140)), app_version (varchar(140)), git_branch (varchar(140)), has_setup_wizard (int(1)), is_setup_complete (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabInstitution Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), institution_name_u_r (varchar(140)), designation_u_r (varchar(140)), department_u_r (varchar(140)), address_institution_u_r (varchar(140)), website_link_u_r (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIntegration Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), request_id (varchar(140)), integration_request_service (varchar(140)), is_remote_request (int(1)), request_description (varchar(140)), status (varchar(140)), url (text), request_headers (longtext), data (longtext), output (longtext), error (longtext), reference_doctype (varchar(140)), reference_docname (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInterest
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), interest (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInterview
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), interview_round (varchar(140)), job_applicant (varchar(140)), job_opening (varchar(140)), designation (varchar(140)), resume_link (varchar(140)), status (varchar(140)), scheduled_on (date), from_time (time(6)), to_time (time(6)), expected_average_rating (decimal(3,2)), average_rating (decimal(3,2)), interview_summary (text), reminded (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInterview Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), interviewer (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabInterview Feedback
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), interview (varchar(140)), interview_round (varchar(140)), job_applicant (varchar(140)), interviewer (varchar(140)), result (varchar(140)), average_rating (decimal(3,2)), feedback (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInterview Round
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), round_name (varchar(140)), interview_type (varchar(140)), expected_average_rating (decimal(3,2)), designation (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInterview Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInterviewer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabInventory Dimension
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), dimension_name (varchar(140)), reference_document (varchar(140)), disabled (int(1)), source_fieldname (varchar(140)), target_fieldname (varchar(140)), apply_to_all_doctypes (int(1)), validate_negative_stock (int(1)), document_type (varchar(140)), type_of_transaction (varchar(140)), fetch_from_parent (varchar(140)), istable (int(1)), condition (longtext), reqd (int(1)), mandatory_depends_on (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabInvoice Discounting
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), posting_date (date), loan_start_date (date), loan_period (int(11)), loan_end_date (date), status (varchar(140)), company (varchar(140)), total_amount (decimal(21,9)), bank_charges (decimal(21,9)), short_term_loan (varchar(140)), bank_account (varchar(140)), bank_charges_account (varchar(140)), accounts_receivable_credit (varchar(140)), accounts_receivable_discounted (varchar(140)), accounts_receivable_unpaid (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabinvoice_number
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), invoice_number (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIPR Invention Disclosure
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), ipr_date (date), title_of_project_invention (varchar(140)), source_of_funding (varchar(140)), other_source_of_funding (varchar(140)), is_work_bound (varchar(140)), other_is_work_bound (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabipr_student_coinventor_details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ipr_name (varchar(140)), ipr_degree (varchar(140)), ipr_department (varchar(140)), ipr_st_rollnumber (varchar(140)), ipr_st_email (varchar(140)), ipr_st_home_address (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabIssue
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), subject (varchar(140)), customer (varchar(140)), raised_by (varchar(140)), status (varchar(140)), priority (varchar(140)), issue_type (varchar(140)), issue_split_from (varchar(140)), description (longtext), service_level_agreement (varchar(140)), response_by (datetime(6)), agreement_status (varchar(140)), sla_resolution_by (datetime(6)), service_level_agreement_creation (datetime(6)), on_hold_since (datetime(6)), total_hold_time (decimal(21,9)), first_response_time (decimal(21,9)), first_responded_on (datetime(6)), avg_response_time (decimal(21,9)), resolution_details (longtext), opening_date (date), opening_time (time(6)), sla_resolution_date (datetime(6)), resolution_time (decimal(21,9)), user_resolution_time (decimal(21,9)), lead (varchar(140)), contact (varchar(140)), email_account (varchar(140)), customer_name (varchar(140)), project (varchar(140)), company (varchar(140)), via_customer_portal (int(1)), attachment (text), content_type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabIssue Priority
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabIssue Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), item_group (varchar(140)), stock_uom (varchar(140)), disabled (int(1)), allow_alternative_item (int(1)), is_stock_item (int(1)), has_variants (int(1)), opening_stock (decimal(21,9)), valuation_rate (decimal(21,9)), standard_rate (decimal(21,9)), is_fixed_asset (int(1)), auto_create_assets (int(1)), is_grouped_asset (int(1)), asset_category (varchar(140)), asset_naming_series (varchar(140)), over_delivery_receipt_allowance (decimal(21,9)), over_billing_allowance (decimal(21,9)), image (text), description (longtext), brand (varchar(140)), shelf_life_in_days (int(11)), end_of_life (date), default_material_request_type (varchar(140)), valuation_method (varchar(140)), warranty_period (varchar(140)), weight_per_unit (decimal(21,9)), weight_uom (varchar(140)), allow_negative_stock (int(1)), has_batch_no (int(1)), create_new_batch (int(1)), batch_number_series (varchar(140)), has_expiry_date (int(1)), retain_sample (int(1)), sample_quantity (int(11)), has_serial_no (int(1)), serial_no_series (varchar(140)), variant_of (varchar(140)), variant_based_on (varchar(140)), enable_deferred_expense (int(1)), no_of_months_exp (int(11)), enable_deferred_revenue (int(1)), no_of_months (int(11)), purchase_uom (varchar(140)), min_order_qty (decimal(21,9)), safety_stock (decimal(21,9)), is_purchase_item (int(1)), lead_time_days (int(11)), last_purchase_rate (decimal(21,9)), is_customer_provided_item (int(1)), customer (varchar(140)), delivered_by_supplier (int(1)), country_of_origin (varchar(140)), customs_tariff_number (varchar(140)), sales_uom (varchar(140)), grant_commission (int(1)), is_sales_item (int(1)), max_discount (decimal(21,9)), inspection_required_before_purchase (int(1)), quality_inspection_template (varchar(140)), inspection_required_before_delivery (int(1)), include_item_in_manufacturing (int(1)), is_sub_contracted_item (int(1)), default_bom (varchar(140)), customer_code (text), default_item_manufacturer (varchar(140)), default_manufacturer_part_no (varchar(140)), total_projected_qty (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem Alternative
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), alternative_item_code (varchar(140)), two_way (int(1)), item_name (varchar(140)), alternative_item_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem Attribute
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), attribute_name (varchar(140)), numeric_values (int(1)), disabled (int(1)), from_range (decimal(21,9)), increment (decimal(21,9)), to_range (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem Attribute Value
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), attribute_value (varchar(140)), abbr (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Barcode
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), barcode (varchar(140)), barcode_type (varchar(140)), uom (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Customer Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), customer_name (varchar(140)), customer_group (varchar(140)), ref_code (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Default
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), default_warehouse (varchar(140)), default_price_list (varchar(140)), default_discount_account (varchar(140)), buying_cost_center (varchar(140)), default_supplier (varchar(140)), expense_account (varchar(140)), default_provisional_account (varchar(140)), selling_cost_center (varchar(140)), income_account (varchar(140)), deferred_expense_account (varchar(140)), deferred_revenue_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_group_name (varchar(140)), parent_item_group (varchar(140)), is_group (int(1)), image (text), lft (int(11)), old_parent (varchar(140)), rgt (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem Manufacturer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), item_name (varchar(140)), description (text), is_default (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem Price
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), uom (varchar(140)), packing_unit (int(11)), item_name (varchar(140)), brand (varchar(140)), item_description (text), price_list (varchar(140)), customer (varchar(140)), supplier (varchar(140)), batch_no (varchar(140)), buying (int(1)), selling (int(1)), currency (varchar(140)), price_list_rate (decimal(21,9)), valid_from (date), lead_time_days (int(11)), valid_upto (date), note (text), reference (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem Quality Inspection Parameter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), specification (varchar(140)), parameter_group (varchar(140)), value (varchar(140)), numeric (int(1)), min_value (decimal(21,9)), max_value (decimal(21,9)), formula_based_criteria (int(1)), acceptance_formula (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Reorder
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), warehouse_group (varchar(140)), warehouse (varchar(140)), warehouse_reorder_level (decimal(21,9)), warehouse_reorder_qty (decimal(21,9)), material_request_type (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Supplier
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), supplier (varchar(140)), supplier_part_no (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Tax
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_tax_template (varchar(140)), tax_category (varchar(140)), valid_from (date), minimum_net_rate (decimal(21,9)), maximum_net_rate (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Tax Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), company (varchar(140)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabItem Tax Template Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), tax_type (varchar(140)), tax_rate (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Variant
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_attribute (varchar(140)), item_attribute_value (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Variant Attribute
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), variant_of (varchar(140)), attribute (varchar(140)), attribute_value (varchar(140)), numeric_values (int(1)), disabled (int(1)), from_range (decimal(21,9)), increment (decimal(21,9)), to_range (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItem Website Specification
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), description (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabItems to be purchased
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), itemname (varchar(140)), itemdesciption (longtext), justification (longtext), quantity (int(11)), estimatedprice (decimal(21,9)), estimated_amount_total_price_in_rs (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJob Applicant
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), applicant_name (varchar(140)), email_id (varchar(140)), phone_number (varchar(140)), country (varchar(140)), job_title (varchar(140)), designation (varchar(140)), status (varchar(140)), source (varchar(140)), source_name (varchar(140)), employee_referral (varchar(140)), applicant_rating (decimal(3,2)), notes (varchar(140)), cover_letter (text), resume_attachment (text), resume_link (varchar(140)), currency (varchar(140)), lower_range (decimal(21,0)), upper_range (decimal(21,0)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJob Applicant Source
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), source_name (varchar(140)), details (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJob Card
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), work_order (varchar(140)), bom_no (varchar(140)), production_item (varchar(140)), posting_date (date), company (varchar(140)), for_quantity (decimal(21,9)), total_completed_qty (decimal(21,9)), process_loss_qty (decimal(21,9)), expected_start_date (datetime(6)), time_required (decimal(21,9)), expected_end_date (datetime(6)), actual_start_date (datetime(6)), total_time_in_mins (decimal(21,9)), actual_end_date (datetime(6)), operation (varchar(140)), wip_warehouse (varchar(140)), workstation_type (varchar(140)), workstation (varchar(140)), quality_inspection_template (varchar(140)), quality_inspection (varchar(140)), for_job_card (varchar(140)), is_corrective_job_card (int(1)), hour_rate (decimal(21,9)), for_operation (varchar(140)), project (varchar(140)), item_name (varchar(140)), transferred_qty (decimal(21,9)), requested_qty (decimal(21,9)), status (varchar(140)), operation_row_number (varchar(140)), operation_id (varchar(140)), sequence_id (int(11)), remarks (text), serial_and_batch_bundle (varchar(140)), batch_no (varchar(140)), serial_no (text), barcode (longtext), job_started (int(1)), started_time (datetime(6)), current_time (int(11)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJob Card Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), source_warehouse (varchar(140)), uom (varchar(140)), item_group (varchar(140)), stock_uom (varchar(140)), item_name (varchar(140)), description (text), required_qty (decimal(21,9)), transferred_qty (decimal(21,9)), allow_alternative_item (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJob Card Operation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sub_operation (varchar(140)), completed_time (varchar(140)), status (varchar(140)), completed_qty (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJob Card Scheduled Time
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_time (datetime(6)), to_time (datetime(6)), time_in_mins (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJob Card Scrap Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), description (text), stock_qty (decimal(21,9)), stock_uom (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJob Card Time Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), from_time (datetime(6)), to_time (datetime(6)), time_in_mins (decimal(21,9)), completed_qty (decimal(21,9)), operation (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJob Offer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), job_applicant (varchar(140)), applicant_name (varchar(140)), applicant_email (varchar(140)), status (varchar(140)), offer_date (date), designation (varchar(140)), company (varchar(140)), job_offer_term_template (varchar(140)), select_terms (varchar(140)), terms (longtext), letter_head (varchar(140)), select_print_heading (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJob Offer Term
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), offer_term (varchar(140)), value (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJob Offer Term Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJob Opening
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), job_opening_template (varchar(140)), job_title (varchar(140)), designation (varchar(140)), status (varchar(140)), posted_on (datetime(6)), closes_on (date), closed_on (date), company (varchar(140)), department (varchar(140)), employment_type (varchar(140)), location (varchar(140)), staffing_plan (varchar(140)), planned_vacancies (int(11)), job_requisition (varchar(140)), vacancies (int(11)), publish (int(1)), route (varchar(140)), publish_applications_received (int(1)), job_application_route (varchar(140)), description (longtext), currency (varchar(140)), lower_range (decimal(21,0)), upper_range (decimal(21,0)), salary_per (varchar(140)), publish_salary_range (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJob Opening Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template_title (varchar(140)), department (varchar(140)), employment_type (varchar(140)), location (varchar(140)), description (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJob Requisition
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), designation (varchar(140)), department (varchar(140)), no_of_positions (int(11)), expected_compensation (decimal(21,9)), company (varchar(140)), status (varchar(140)), requested_by (varchar(140)), requested_by_name (varchar(140)), requested_by_dept (varchar(140)), requested_by_designation (varchar(140)), posting_date (date), completed_on (date), expected_by (date), time_to_fill (decimal(21,9)), description (longtext), reason_for_requesting (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJournal Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_system_generated (int(1)), title (varchar(140)), voucher_type (varchar(140)), naming_series (varchar(140)), finance_book (varchar(140)), process_deferred_accounting (varchar(140)), reversal_of (varchar(140)), tax_withholding_category (varchar(140)), from_template (varchar(140)), company (varchar(140)), posting_date (date), apply_tds (int(1)), cheque_no (varchar(140)), cheque_date (date), user_remark (text), total_debit (decimal(21,9)), total_credit (decimal(21,9)), difference (decimal(21,9)), multi_currency (int(1)), total_amount_currency (varchar(140)), total_amount (decimal(21,9)), total_amount_in_words (varchar(140)), clearance_date (date), remark (text), paid_loan (varchar(140)), inter_company_journal_entry_reference (varchar(140)), bill_no (varchar(140)), bill_date (date), due_date (date), write_off_based_on (varchar(140)), write_off_amount (decimal(21,9)), pay_to_recd_from (varchar(140)), letter_head (varchar(140)), select_print_heading (varchar(140)), mode_of_payment (varchar(140)), payment_order (varchar(140)), party_not_required (int(1)), is_opening (varchar(140)), stock_entry (varchar(140)), auto_repeat (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJournal Entry Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), account_type (varchar(140)), bank_account (varchar(140)), party_type (varchar(140)), party (varchar(140)), cost_center (varchar(140)), project (varchar(140)), account_currency (varchar(140)), exchange_rate (decimal(21,9)), debit_in_account_currency (decimal(21,9)), debit (decimal(21,9)), credit_in_account_currency (decimal(21,9)), credit (decimal(21,9)), reference_type (varchar(140)), reference_name (varchar(140)), reference_due_date (date), reference_detail_no (varchar(140)), advance_voucher_type (varchar(140)), advance_voucher_no (varchar(140)), is_tax_withholding_account (int(1)), is_advance (varchar(140)), user_remark (text), against_account (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabJournal Entry Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template_title (varchar(140)), voucher_type (varchar(140)), naming_series (varchar(140)), company (varchar(140)), is_opening (varchar(140)), multi_currency (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabJournal Entry Template Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabKafka Commit Staging
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_name (varchar(140)), status (varchar(140)), payload (longtext), error_message (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabKafka Consumer Data Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_number (varchar(140)), topic (varchar(140)), event_type (varchar(140)), status (varchar(140)), reference_name (varchar(140)), handler (varchar(140)), is_dlq (int(1)), partition (int(11)), offset (varchar(140)), duration_ms (int(11)), error_type (varchar(140)), failure_reason (text), processing_log (longtext), payload (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabKafka Event DLQ Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), source_topic (varchar(140)), event_type (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), project_number (varchar(140)), previous_workflow_state (varchar(140)), reverted (int(1)), raw_payload (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabKafka Payment DLQ Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_number (varchar(140)), account_head_id (int(11)), error_type (varchar(140)), error_message (text), reference_doctype (varchar(140)), reference_name (varchar(140)), consumer_name (varchar(140)), original_topic (varchar(140)), dlq_topic (varchar(140)), identifier_raw (varchar(140)), failed_at (varchar(140)), raw_payload (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabKafka Publish Data Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_number (varchar(140)), topic (varchar(140)), event_type (varchar(140)), status (varchar(140)), reference_name (varchar(140)), kafka_key (varchar(140)), source (varchar(140)), attempts (int(11)), partition (int(11)), offset (varchar(140)), sent_to_dlq (int(1)), error_message (text), payload (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabKafka Publish State Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_name (varchar(140)), topic (varchar(140)), status (varchar(140)), previous_workflow_state (varchar(140)), published_state (varchar(140)), error_message (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabKanban Board
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), kanban_board_name (varchar(140)), reference_doctype (varchar(140)), field_name (varchar(140)), private (int(1)), show_labels (int(1)), filters (longtext), fields (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabKanban Board Column
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), column_name (varchar(140)), status (varchar(140)), indicator (varchar(140)), order (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabKRA
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLanded Cost Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), description (longtext), receipt_document_type (varchar(140)), receipt_document (varchar(140)), qty (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), is_fixed_asset (int(1)), applicable_charges (decimal(21,9)), purchase_receipt_item (varchar(140)), cost_center (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLanded Cost Purchase Receipt
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), receipt_document_type (varchar(140)), receipt_document (varchar(140)), supplier (varchar(140)), posting_date (date), grand_total (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLanded Cost Taxes and Charges
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), expense_account (varchar(140)), account_currency (varchar(140)), exchange_rate (decimal(21,9)), description (text), amount (decimal(21,9)), base_amount (decimal(21,9)), has_corrective_cost (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLanded Cost Voucher
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), posting_date (date), total_taxes_and_charges (decimal(21,9)), distribute_charges_based_on (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLanguage
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), language_code (varchar(140)), language_name (varchar(140)), flag (varchar(140)), based_on (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLDAP Group Mapping
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ldap_group (varchar(140)), erpnext_role (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLead
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), salutation (varchar(140)), first_name (varchar(140)), middle_name (varchar(140)), last_name (varchar(140)), lead_name (varchar(140)), job_title (varchar(140)), gender (varchar(140)), source (varchar(140)), lead_owner (varchar(140)), status (varchar(140)), customer (varchar(140)), type (varchar(140)), request_type (varchar(140)), email_id (varchar(140)), website (varchar(140)), mobile_no (varchar(140)), whatsapp_no (varchar(140)), phone (varchar(140)), phone_ext (varchar(140)), company_name (varchar(140)), no_of_employees (varchar(140)), annual_revenue (decimal(21,9)), industry (varchar(140)), market_segment (varchar(140)), territory (varchar(140)), fax (varchar(140)), city (varchar(140)), state (varchar(140)), country (varchar(140)), qualification_status (varchar(140)), qualified_by (varchar(140)), qualified_on (date), campaign_name (varchar(140)), company (varchar(140)), language (varchar(140)), image (text), title (varchar(140)), disabled (int(1)), unsubscribed (int(1)), blog_subscriber (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLead Source
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), source_name (varchar(140)), details (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Allocation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), company (varchar(140)), leave_type (varchar(140)), from_date (date), to_date (date), new_leaves_allocated (decimal(21,9)), carry_forward (int(1)), unused_leaves (decimal(21,9)), total_leaves_allocated (decimal(21,9)), total_leaves_encashed (decimal(21,9)), compensatory_request (varchar(140)), leave_period (varchar(140)), leave_policy (varchar(140)), leave_policy_assignment (varchar(140)), carry_forwarded_leaves_count (decimal(21,9)), expired (int(1)), amended_from (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Application
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), leave_type (varchar(140)), company (varchar(140)), department (varchar(140)), from_date (date), to_date (date), half_day (int(1)), half_day_date (date), total_leave_days (decimal(21,1)), description (text), leave_balance (decimal(21,9)), leave_approver (varchar(140)), leave_approver_name (varchar(140)), follow_via_email (int(1)), posting_date (date), status (varchar(140)), salary_slip (varchar(140)), color (varchar(140)), letter_head (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Block List
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), leave_block_list_name (varchar(140)), company (varchar(140)), applies_to_all_departments (int(1)), leave_type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Block List Allow
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), allow_user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLeave Block List Date
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), block_date (date), reason (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLeave Data
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), emp_username (varchar(140)), emp_id (varchar(140)), emp_class (varchar(140)), department (varchar(140)), el (decimal(21,9)), cl (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Encashment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), company (varchar(140)), leave_period (varchar(140)), leave_type (varchar(140)), leave_allocation (varchar(140)), leave_balance (decimal(21,9)), actual_encashable_days (decimal(21,9)), encashment_days (decimal(21,9)), encashment_amount (decimal(21,9)), pay_via_payment_entry (int(1)), expense_account (varchar(140)), payable_account (varchar(140)), posting_date (date), currency (varchar(140)), paid_amount (decimal(21,9)), cost_center (varchar(140)), encashment_date (date), additional_salary (varchar(140)), amended_from (varchar(140)), status (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Ledger Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), leave_type (varchar(140)), transaction_type (varchar(140)), transaction_name (varchar(140)), company (varchar(140)), leaves (decimal(21,9)), from_date (date), to_date (date), holiday_list (varchar(140)), is_carry_forward (int(1)), is_expired (int(1)), is_lwp (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Module
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workflow_state (varchar(140)), email (varchar(140)), username (varchar(140)), pi (varchar(140)), leave_type (varchar(140)), from_date (date), to_date (date), station_leave_permission (varchar(140)), sl_from_date (date), sl_to_date (date), reason_for_leave (text), address_on_leave (text), contact_number (varchar(140)), additional_remarks (text), onduty_leave_docs (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_no (varchar(140)), employee_name (varchar(140)), employee_id (varchar(140)), project_title (text), project_type (varchar(140)), no_of_days (decimal(21,9)), pi_name (varchar(140))

## tabLeave Period
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_date (date), to_date (date), is_active (int(1)), company (varchar(140)), optional_holiday_list (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Policy
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Policy Assignment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), company (varchar(140)), leave_policy (varchar(140)), carry_forward (int(1)), assignment_based_on (varchar(140)), leave_period (varchar(140)), effective_from (date), effective_to (date), leaves_allocated (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLeave Policy Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), leave_type (varchar(140)), annual_allocation (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLeave Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), leave_type_name (varchar(140)), max_leaves_allowed (decimal(21,9)), applicable_after (int(11)), max_continuous_days_allowed (int(11)), is_carry_forward (int(1)), is_lwp (int(1)), is_ppl (int(1)), fraction_of_daily_salary_per_leave (decimal(21,9)), is_optional_leave (int(1)), allow_negative (int(1)), allow_over_allocation (int(1)), include_holiday (int(1)), is_compensatory (int(1)), maximum_carry_forwarded_leaves (decimal(21,9)), expire_carry_forwarded_leaves_after_days (int(11)), allow_encashment (int(1)), max_encashable_leaves (int(11)), non_encashable_leaves (int(11)), earning_component (varchar(140)), is_earned_leave (int(1)), earned_leave_frequency (varchar(140)), allocate_on_day (varchar(140)), rounding (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLedger Health
name (bigint(20)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), voucher_type (varchar(140)), voucher_no (varchar(140)), checked_on (datetime(6)), debit_credit_mismatch (int(1)), general_and_payment_ledger_mismatch (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLedger Health Monitor Company
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLedger Merge
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), root_type (varchar(140)), account (varchar(140)), account_name (varchar(140)), company (varchar(140)), status (varchar(140)), is_group (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLedger Merge Accounts
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), account_name (varchar(140)), merged (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLedger Note
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_no (varchar(140)), transaction_id (varchar(140)), reference_summary (text), content (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLetter Head
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), letter_head_name (varchar(140)), source (varchar(140)), footer_source (varchar(140)), disabled (int(1)), is_default (int(1)), image (text), image_height (decimal(21,9)), image_width (decimal(21,9)), align (varchar(140)), content (longtext), footer (longtext), footer_image (text), footer_image_height (decimal(21,9)), footer_image_width (decimal(21,9)), footer_align (varchar(140)), header_script (longtext), footer_script (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLinked Location
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), location (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabList Filter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), filter_name (varchar(140)), reference_doctype (varchar(140)), for_user (varchar(140)), filters (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabList View Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disable_count (int(1)), disable_comment_count (int(1)), disable_sidebar_stats (int(1)), disable_auto_refresh (int(1)), allow_edit (int(1)), disable_automatic_recency_filters (int(1)), total_fields (varchar(140)), fields (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLoan Amount Accounthead Breakup
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), budget_head (varchar(140)), account_head_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLoan Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), self_other (varchar(140)), loan_for_webmail_id (varchar(140)), loan_for_name (varchar(140)), loan_for_department (varchar(140)), loan_for_designation (varchar(140)), applicant_webmail (varchar(140)), applicant_department (varchar(140)), applicant_designation (varchar(140)), project_name (varchar(140)), project_number (varchar(140)), loan_account_type (varchar(140)), loan_amount (decimal(21,9)), agreement_no_1 (int(1)), agreement_no_2 (int(1)), witness_attachment (text), bmr (varchar(140)), bmr_date (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), comments_if_any (longtext), additional_attachment (text), project_copi (varchar(140))

## tabLoan Settlement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), loan_reference (varchar(140)), ledger_loan_number (int(11)), project (varchar(140)), project_number (varchar(140)), settlement_type (varchar(140)), settlement_amount (decimal(21,9)), settlement_date (date), loan_amount_at_request (decimal(21,9)), outstanding_at_request (decimal(21,9)), settlement_mode (varchar(140)), remarks (text), fund_received_reference (varchar(140)), requested_by (varchar(140)), publish_status (varchar(140)), publish_error (text), workflow_state (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLoan Settlement Budget Breakup
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_head (varchar(140)), account_head_id (int(11)), loan_amount (decimal(21,9)), return_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLocal Supplier Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), local_supplier_name (varchar(140)), address (text), email (varchar(140)), discount (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), principal_supplier (varchar(140)), parent (varchar(140)), parenttype (varchar(140)), parentfield (varchar(140)), phone_number (varchar(140)), amended_from (varchar(140))

## tabLocation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), location_name (varchar(140)), parent_location (varchar(140)), is_container (int(1)), is_group (int(1)), latitude (decimal(21,9)), longitude (decimal(21,9)), area (decimal(21,9)), area_uom (varchar(140)), location (longtext), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLog Setting User
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLogs To Clear
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ref_doctype (varchar(140)), days (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLost Reason Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), lost_reason (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLower Deduction Certificate
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), tax_withholding_category (varchar(140)), fiscal_year (varchar(140)), company (varchar(140)), certificate_no (varchar(140)), supplier (varchar(140)), pan_no (varchar(140)), valid_from (date), valid_upto (date), rate (decimal(21,9)), certificate_limit (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLoyalty Point Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), loyalty_program (varchar(140)), loyalty_program_tier (varchar(140)), customer (varchar(140)), invoice_type (varchar(140)), invoice (varchar(140)), redeem_against (varchar(140)), loyalty_points (int(11)), purchase_amount (decimal(21,9)), expiry_date (date), posting_date (date), company (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLoyalty Point Entry Redemption
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_invoice (varchar(140)), redemption_date (date), redeemed_points (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabLoyalty Program
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), loyalty_program_name (varchar(140)), loyalty_program_type (varchar(140)), from_date (date), to_date (date), customer_group (varchar(140)), customer_territory (varchar(140)), auto_opt_in (int(1)), conversion_factor (decimal(21,9)), expiry_duration (int(11)), expense_account (varchar(140)), company (varchar(140)), cost_center (varchar(140)), project (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabLoyalty Program Collection
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), tier_name (varchar(140)), min_spent (decimal(21,9)), collection_factor (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabMaintenance Schedule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), customer (varchar(140)), status (varchar(140)), transaction_date (date), customer_name (varchar(140)), contact_person (varchar(140)), contact_mobile (varchar(140)), contact_email (varchar(140)), contact_display (text), customer_address (varchar(140)), address_display (text), territory (varchar(140)), customer_group (varchar(140)), company (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMaintenance Schedule Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), scheduled_date (date), actual_date (date), sales_person (varchar(140)), completion_status (varchar(140)), serial_no (text), item_reference (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabMaintenance Schedule Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), description (longtext), start_date (date), end_date (date), periodicity (varchar(140)), no_of_visits (int(11)), sales_person (varchar(140)), serial_no (text), sales_order (varchar(140)), serial_and_batch_bundle (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabMaintenance Team Member
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), team_member (varchar(140)), full_name (varchar(140)), maintenance_role (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabMaintenance Visit
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), customer (varchar(140)), customer_name (varchar(140)), address_display (text), contact_display (text), contact_mobile (varchar(140)), contact_email (varchar(140)), maintenance_schedule (varchar(140)), maintenance_schedule_detail (varchar(140)), mntc_date (date), mntc_time (time(6)), completion_status (varchar(140)), maintenance_type (varchar(140)), customer_feedback (text), status (varchar(140)), amended_from (varchar(140)), company (varchar(140)), customer_address (varchar(140)), contact_person (varchar(140)), territory (varchar(140)), customer_group (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMaintenance Visit Purpose
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), service_person (varchar(140)), serial_no (varchar(140)), description (longtext), work_done (text), prevdoc_doctype (varchar(140)), prevdoc_docname (varchar(140)), maintenance_schedule_detail (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabmanish
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), manish (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabManufacturer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), short_name (varchar(140)), full_name (varchar(140)), website (varchar(140)), country (varchar(140)), logo (text), notes (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMarket Segment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), market_segment (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMarketing Campaign
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), campaign_description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMaterial Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), title (varchar(140)), material_request_type (varchar(140)), customer (varchar(140)), company (varchar(140)), transaction_date (date), schedule_date (date), buying_price_list (varchar(140)), amended_from (varchar(140)), scan_barcode (varchar(140)), set_from_warehouse (varchar(140)), set_warehouse (varchar(140)), tc_name (varchar(140)), terms (longtext), status (varchar(140)), per_ordered (decimal(21,9)), transfer_status (varchar(140)), per_received (decimal(21,9)), letter_head (varchar(140)), select_print_heading (varchar(140)), job_card (varchar(140)), work_order (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMaterial Request Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), schedule_date (date), description (longtext), item_group (varchar(140)), brand (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), from_warehouse (varchar(140)), warehouse (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), min_order_qty (decimal(21,9)), projected_qty (decimal(21,9)), actual_qty (decimal(21,9)), ordered_qty (decimal(21,9)), received_qty (decimal(21,9)), rate (decimal(21,9)), price_list_rate (decimal(21,9)), amount (decimal(21,9)), expense_account (varchar(140)), wip_composite_asset (varchar(140)), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), bom_no (varchar(140)), project (varchar(140)), cost_center (varchar(140)), lead_time_date (date), sales_order (varchar(140)), sales_order_item (varchar(140)), production_plan (varchar(140)), material_request_plan_item (varchar(140)), job_card_item (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabMaterial Request Plan Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), from_warehouse (varchar(140)), warehouse (varchar(140)), item_name (varchar(140)), material_request_type (varchar(140)), quantity (decimal(21,9)), required_bom_qty (decimal(21,9)), schedule_date (date), uom (varchar(140)), conversion_factor (decimal(21,9)), description (longtext), min_order_qty (decimal(21,9)), sales_order (varchar(140)), actual_qty (decimal(21,9)), requested_qty (decimal(21,9)), reserved_qty_for_production (decimal(21,9)), ordered_qty (decimal(21,9)), projected_qty (decimal(21,9)), safety_stock (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabMilestone
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_type (varchar(140)), reference_name (varchar(140)), track_field (varchar(140)), value (varchar(140)), milestone_tracker (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMilestone Tracker
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), track_field (varchar(140)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMiscellaneous Commit
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_number (varchar(140)), applicant_webmail (varchar(140)), applicant_department (varchar(140)), applicant_designation (varchar(140)), budget_head (varchar(140)), commit_decommit (varchar(140)), module (varchar(140)), commit_amount (decimal(21,9)), commit_particular (varchar(140)), linked_application (varchar(140)), workflow_state (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), ref_details (varchar(140))

## tabMode of Payment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), mode_of_payment (varchar(140)), enabled (int(1)), type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMode of Payment Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), default_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabModule Def
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), module_name (varchar(140)), custom (int(1)), package (varchar(140)), app_name (varchar(140)), restrict_to_domain (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabModule Onboarding
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), subtitle (varchar(140)), module (varchar(140)), success_message (varchar(140)), documentation_url (varchar(140)), is_complete (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabModule Profile
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), module_profile_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabModule Registry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), page (varchar(140)), page_1 (varchar(140)), page_name (varchar(140)), visibility (int(1))

## tabModule Registry Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), doctype_name (varchar(140)), mod_vis (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabMonthly Distribution
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), distribution_id (varchar(140)), fiscal_year (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabMonthly Distribution Percentage
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), month (varchar(140)), percentage_allocation (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabmyProjects
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_title (varchar(140)), project_id (varchar(24)), status (varchar(140)), project_proposal (varchar(140)), principal_investigator (varchar(140)), department (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNavbar Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_label (varchar(140)), item_type (varchar(140)), route (varchar(140)), action (varchar(140)), hidden (int(1)), is_standard (int(1)), condition (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabNetwork Printer Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), server_ip (varchar(140)), port (int(11)), printer_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNewsletter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_sent_at (datetime(6)), total_recipients (int(11)), total_views (int(11)), email_sent (int(1)), sender_name (varchar(140)), sender_email (varchar(140)), send_from (varchar(140)), subject (text), content_type (varchar(140)), message (longtext), message_md (longtext), message_html (longtext), campaign (varchar(140)), send_unsubscribe_link (int(1)), send_webview_link (int(1)), scheduled_to_send (int(11)), schedule_sending (int(1)), schedule_send (datetime(6)), published (int(1)), route (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNewsletter Attachment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), attachment (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabNewsletter Email Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_group (varchar(140)), total_subscribers (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabNIQ
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_no (varchar(140)), direct_purchase_ref (varchar(140)), niq_data (longtext)

## tabNIQ_data
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNon Conformance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (varchar(140)), procedure (varchar(140)), process_owner (varchar(140)), full_name (varchar(140)), status (varchar(140)), details (longtext), corrective_action (longtext), preventive_action (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNote
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), public (int(1)), notify_on_login (int(1)), notify_on_every_login (int(1)), expire_notification_on (date), content (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNote Seen By
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabNotification
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), is_standard (int(1)), module (varchar(140)), channel (varchar(140)), slack_webhook_url (varchar(140)), subject (varchar(140)), event (varchar(140)), document_type (varchar(140)), method (varchar(140)), date_changed (varchar(140)), days_in_advance (int(11)), value_changed (varchar(140)), sender (varchar(140)), send_system_notification (int(1)), sender_email (varchar(140)), condition (longtext), set_property_after_alert (varchar(140)), property_value (varchar(140)), send_to_all_assignees (int(1)), message_type (varchar(140)), message (longtext), attach_print (int(1)), print_format (varchar(140)), attach_files (varchar(140)), from_attach_field (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNotification Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (text), for_user (varchar(140)), type (varchar(140)), email_content (longtext), document_type (varchar(140)), read (int(1)), document_name (varchar(140)), attached_file (longtext), from_user (varchar(140)), link (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabNotification Recipient
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), receiver_by_document_field (varchar(140)), receiver_by_role (varchar(140)), cc (longtext), bcc (longtext), condition (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabNotification Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), enable_email_notifications (int(1)), enable_email_mention (int(1)), enable_email_assignment (int(1)), enable_email_threads_on_assigned_document (int(1)), enable_email_energy_point (int(1)), enable_email_share (int(1)), enable_email_event_reminders (int(1)), user (varchar(140)), seen (int(1)), energy_points_system_notifications (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabNotification Subscribed Document
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabNumber Card
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_standard (int(1)), module (varchar(140)), label (varchar(140)), type (varchar(140)), report_name (varchar(140)), method (varchar(140)), function (varchar(140)), aggregate_function_based_on (varchar(140)), document_type (varchar(140)), parent_document_type (varchar(140)), report_field (varchar(140)), report_function (varchar(140)), is_public (int(1)), currency (varchar(140)), filters_config (longtext), show_percentage_stats (int(1)), stats_time_interval (varchar(140)), filters_json (longtext), dynamic_filters_json (longtext), color (varchar(140)), background_color (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), show_full_number (int(1))

## tabNumber Card Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), card (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabOAuth Authorization Code
(columns omitted)

## tabOAuth Bearer Token
(columns omitted)

## tabOAuth Client
(columns omitted)

## tabOAuth Client Role
(columns omitted)

## tabOAuth Scope
(columns omitted)

## tabOffer Term
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), offer_term (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabOnboarding Permission
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), role (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabOnboarding Step
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), is_complete (int(1)), is_skipped (int(1)), description (longtext), intro_video_url (varchar(140)), action (varchar(140)), action_label (varchar(140)), reference_document (varchar(140)), show_full_form (int(1)), show_form_tour (int(1)), form_tour (varchar(140)), is_single (int(1)), reference_report (varchar(140)), report_reference_doctype (varchar(140)), report_type (varchar(140)), report_description (varchar(140)), path (varchar(140)), callback_title (varchar(140)), callback_message (text), validate_action (int(1)), field (varchar(140)), value_to_validate (varchar(140)), video_url (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabOnboarding Step Map
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), step (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabOpening Invoice Creation Tool Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), invoice_number (varchar(140)), party_type (varchar(140)), party (varchar(140)), temporary_opening_account (varchar(140)), posting_date (date), due_date (date), item_name (varchar(140)), outstanding_amount (decimal(21,9)), qty (varchar(140)), cost_center (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabOperation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workstation (varchar(140)), is_corrective_operation (int(1)), create_job_card_based_on_batch_size (int(1)), quality_inspection_template (varchar(140)), batch_size (int(11)), total_operation_time (decimal(21,9)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabOpportunity
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), opportunity_from (varchar(140)), party_name (varchar(140)), customer_name (varchar(140)), status (varchar(140)), opportunity_type (varchar(140)), source (varchar(140)), opportunity_owner (varchar(140)), sales_stage (varchar(140)), expected_closing (date), probability (decimal(21,9)), no_of_employees (varchar(140)), annual_revenue (decimal(21,9)), customer_group (varchar(140)), industry (varchar(140)), market_segment (varchar(140)), website (varchar(140)), city (varchar(140)), state (varchar(140)), country (varchar(140)), territory (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), opportunity_amount (decimal(21,9)), base_opportunity_amount (decimal(21,9)), company (varchar(140)), campaign (varchar(140)), transaction_date (date), language (varchar(140)), amended_from (varchar(140)), title (varchar(140)), first_response_time (decimal(21,9)), order_lost_reason (text), contact_person (varchar(140)), job_title (varchar(140)), contact_email (varchar(140)), contact_mobile (varchar(140)), whatsapp (varchar(140)), phone (varchar(140)), phone_ext (varchar(140)), customer_address (varchar(140)), address_display (text), contact_display (text), base_total (decimal(21,9)), total (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabOpportunity Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), uom (varchar(140)), qty (decimal(21,9)), brand (varchar(140)), item_group (varchar(140)), description (longtext), image (text), base_rate (decimal(21,9)), base_amount (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabOpportunity Lost Reason
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), lost_reason (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabOpportunity Lost Reason Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), lost_reason (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabOpportunity Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabOther Event Deposit Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), event_title (varchar(140)), principal_organizer (varchar(140)), client (varchar(140)), funding_agency (varchar(140)), gstin_no (varchar(140)), ecs_ac_no (varchar(140)), bank (varchar(140)), amount_inclusive_of_gst (decimal(21,9)), gst_multiplier (decimal(21,9)), gst_amount (decimal(21,9)), training_fee (decimal(21,9)), overhead_amount (decimal(21,9)), gst_final (decimal(21,9)), total (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), fund_received_ref (varchar(140)), overhead_source_head (varchar(140)), gst_source_head (varchar(140))

## tabOverdue Payment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_invoice (varchar(140)), payment_schedule (varchar(140)), dunning_level (int(11)), payment_term (varchar(140)), description (text), due_date (date), overdue_days (varchar(140)), mode_of_payment (varchar(140)), invoice_portion (decimal(21,9)), payment_amount (decimal(21,9)), outstanding (decimal(21,9)), paid_amount (decimal(21,9)), discounted_amount (decimal(21,9)), interest (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPackage
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), package_name (varchar(140)), readme (longtext), license_type (varchar(140)), license (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPackage Import
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), attach_package (text), activate (int(1)), force (int(1)), log (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPackage Release
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), package (varchar(140)), publish (int(1)), path (text), major (int(11)), minor (int(11)), patch (int(11)), release_notes (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPacked Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parent_item (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), description (longtext), warehouse (varchar(140)), target_warehouse (varchar(140)), conversion_factor (decimal(21,9)), qty (decimal(21,9)), rate (decimal(21,9)), uom (varchar(140)), use_serial_batch_fields (int(1)), serial_and_batch_bundle (varchar(140)), delivered_by_supplier (int(1)), serial_no (text), batch_no (varchar(140)), actual_batch_qty (decimal(21,9)), actual_qty (decimal(21,9)), projected_qty (decimal(21,9)), ordered_qty (decimal(21,9)), packed_qty (decimal(21,9)), incoming_rate (decimal(21,9)), picked_qty (decimal(21,9)), page_break (int(1)), prevdoc_doctype (varchar(140)), parent_detail_docname (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPacking Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), delivery_note (varchar(140)), naming_series (varchar(140)), from_case_no (int(11)), to_case_no (int(11)), net_weight_pkg (decimal(21,9)), net_weight_uom (varchar(140)), gross_weight_pkg (decimal(21,9)), gross_weight_uom (varchar(140)), letter_head (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPacking Slip Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), batch_no (varchar(140)), description (longtext), qty (decimal(21,9)), net_weight (decimal(21,9)), stock_uom (varchar(140)), weight_uom (varchar(140)), page_break (int(1)), dn_detail (varchar(140)), pi_detail (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPage
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), system_page (int(1)), page_name (varchar(140)), title (varchar(140)), icon (varchar(140)), module (varchar(140)), restrict_to_domain (varchar(140)), standard (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabParticulars of Items Reimbursement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), r_date (date), vendors_name (varchar(140)), particulars (varchar(140)), amount (varchar(140)), uploads (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabParticulars of Items VP
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), date (date), vendor_name (varchar(140)), particulars (varchar(140)), amount (varchar(140)), attach (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabParty Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), account (varchar(140)), advance_account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabParty Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), primary_role (varchar(140)), secondary_role (varchar(140)), primary_party (varchar(140)), secondary_party (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabParty Specific Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), party_type (varchar(140)), party (varchar(140)), restrict_based_on (varchar(140)), based_on_value (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabParty Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), party_type (varchar(140)), account_type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPatch Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), patch (longtext), skipped (int(1)), traceback (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPause SLA On Status
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPayment Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), payment_type (varchar(140)), payment_order_status (varchar(140)), posting_date (date), company (varchar(140)), mode_of_payment (varchar(140)), party_type (varchar(140)), party (varchar(140)), party_name (varchar(140)), book_advance_payments_in_separate_party_account (int(1)), reconcile_on_advance_payment_date (int(1)), bank_account (varchar(140)), party_bank_account (varchar(140)), contact_person (varchar(140)), contact_email (varchar(140)), party_balance (decimal(21,9)), paid_from (varchar(140)), paid_from_account_type (varchar(140)), paid_from_account_currency (varchar(140)), paid_from_account_balance (decimal(21,9)), paid_to (varchar(140)), paid_to_account_type (varchar(140)), paid_to_account_currency (varchar(140)), paid_to_account_balance (decimal(21,9)), paid_amount (decimal(21,9)), paid_amount_after_tax (decimal(21,9)), source_exchange_rate (decimal(21,9)), base_paid_amount (decimal(21,9)), base_paid_amount_after_tax (decimal(21,9)), received_amount (decimal(21,9)), received_amount_after_tax (decimal(21,9)), target_exchange_rate (decimal(21,9)), base_received_amount (decimal(21,9)), base_received_amount_after_tax (decimal(21,9)), total_allocated_amount (decimal(21,9)), base_total_allocated_amount (decimal(21,9)), unallocated_amount (decimal(21,9)), difference_amount (decimal(21,9)), purchase_taxes_and_charges_template (varchar(140)), sales_taxes_and_charges_template (varchar(140)), apply_tax_withholding_amount (int(1)), tax_withholding_category (varchar(140)), base_total_taxes_and_charges (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), reference_no (varchar(140)), reference_date (date), clearance_date (date), project (varchar(140)), cost_center (varchar(140)), status (varchar(140)), custom_remarks (int(1)), remarks (text), base_in_words (text), is_opening (varchar(140)), letter_head (varchar(140)), print_heading (varchar(140)), bank (varchar(140)), bank_account_no (varchar(140)), payment_order (varchar(140)), in_words (text), auto_repeat (varchar(140)), amended_from (varchar(140)), title (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayment Entry Deduction
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), cost_center (varchar(140)), amount (decimal(21,9)), is_exchange_gain_loss (int(1)), description (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPayment Entry Reference
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_name (varchar(140)), due_date (date), bill_no (varchar(140)), payment_term (varchar(140)), payment_term_outstanding (decimal(21,9)), account_type (varchar(140)), payment_type (varchar(140)), reconcile_effect_on (date), total_amount (decimal(21,9)), outstanding_amount (decimal(21,9)), allocated_amount (decimal(21,9)), exchange_rate (decimal(21,9)), exchange_gain_loss (decimal(21,9)), account (varchar(140)), payment_request (varchar(140)), advance_voucher_type (varchar(140)), advance_voucher_no (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPayment Gateway Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), payment_gateway (varchar(140)), payment_channel (varchar(140)), company (varchar(140)), is_default (int(1)), payment_account (varchar(140)), currency (varchar(140)), message (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayment Ledger Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), posting_date (date), company (varchar(140)), account_type (varchar(140)), account (varchar(140)), party_type (varchar(140)), party (varchar(140)), due_date (date), voucher_detail_no (varchar(140)), cost_center (varchar(140)), finance_book (varchar(140)), voucher_type (varchar(140)), voucher_no (varchar(140)), against_voucher_type (varchar(140)), against_voucher_no (varchar(140)), amount (decimal(21,9)), account_currency (varchar(140)), amount_in_account_currency (decimal(21,9)), delinked (int(1)), remarks (text), project (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayment Order
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), payment_order_type (varchar(140)), party (varchar(140)), posting_date (date), company_bank (varchar(140)), company_bank_account (varchar(140)), account (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayment Order Reference
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_doctype (varchar(140)), reference_name (varchar(140)), amount (decimal(21,9)), supplier (varchar(140)), payment_request (varchar(140)), mode_of_payment (varchar(140)), bank_account (varchar(140)), account (varchar(140)), payment_reference (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPayment Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), payment_request_type (varchar(140)), transaction_date (date), naming_series (varchar(140)), company (varchar(140)), mode_of_payment (varchar(140)), party_type (varchar(140)), party (varchar(140)), party_name (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), grand_total (decimal(21,9)), currency (varchar(140)), is_a_subscription (int(1)), outstanding_amount (decimal(21,9)), party_account_currency (varchar(140)), bank_account (varchar(140)), bank (varchar(140)), bank_account_no (varchar(140)), account (varchar(140)), iban (varchar(140)), branch_code (varchar(140)), swift_number (varchar(140)), cost_center (varchar(140)), project (varchar(140)), print_format (varchar(140)), email_to (varchar(140)), subject (varchar(140)), payment_gateway_account (varchar(140)), status (varchar(140)), make_sales_invoice (int(1)), message (text), mute_email (int(1)), payment_url (varchar(500)), payment_gateway (varchar(140)), payment_account (varchar(140)), payment_channel (varchar(140)), payment_order (varchar(140)), amended_from (varchar(140)), phone_number (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayment Schedule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), payment_term (varchar(140)), description (text), due_date (date), invoice_portion (decimal(21,9)), mode_of_payment (varchar(140)), due_date_based_on (varchar(140)), credit_days (int(11)), credit_months (int(11)), discount_date (date), discount (decimal(21,9)), discount_type (varchar(140)), discount_validity_based_on (varchar(140)), discount_validity (int(11)), payment_amount (decimal(21,9)), outstanding (decimal(21,9)), paid_amount (decimal(21,9)), discounted_amount (decimal(21,9)), base_payment_amount (decimal(21,9)), base_outstanding (decimal(21,9)), base_paid_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPayment Term
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), payment_term_name (varchar(140)), invoice_portion (decimal(21,9)), mode_of_payment (varchar(140)), due_date_based_on (varchar(140)), credit_days (int(11)), credit_months (int(11)), discount_type (varchar(140)), discount (decimal(21,9)), discount_validity_based_on (varchar(140)), discount_validity (int(11)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayment Terms Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template_name (varchar(140)), allocate_payment_based_on_payment_terms (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayment Terms Template Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), payment_term (varchar(140)), description (text), invoice_portion (decimal(21,9)), mode_of_payment (varchar(140)), due_date_based_on (varchar(140)), credit_days (int(11)), credit_months (int(11)), discount_type (varchar(140)), discount (decimal(21,9)), discount_validity_based_on (varchar(140)), discount_validity (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabpayments
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_id (varchar(140)), applicant (varchar(140)), application_type (varchar(140)), bmr_no (varchar(140)), description (varchar(140)), verify_fund_available (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayroll Employee Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), designation (varchar(140)), is_salary_withheld (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPayroll Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), posting_date (date), company (varchar(140)), currency (varchar(140)), exchange_rate (decimal(21,9)), payroll_payable_account (varchar(140)), status (varchar(140)), salary_slip_based_on_timesheet (int(1)), payroll_frequency (varchar(140)), start_date (date), end_date (date), deduct_tax_for_unclaimed_employee_benefits (int(1)), deduct_tax_for_unsubmitted_tax_exemption_proof (int(1)), branch (varchar(140)), department (varchar(140)), designation (varchar(140)), grade (varchar(140)), number_of_employees (int(11)), validate_attendance (int(1)), cost_center (varchar(140)), project (varchar(140)), payment_account (varchar(140)), bank_account (varchar(140)), salary_slips_created (int(1)), salary_slips_submitted (int(1)), error_message (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayroll Period
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), start_date (date), end_date (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPayroll Period Date
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), start_date (date), end_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPDF Credit Distribution
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), select_copi_id (varchar(140)), pdf_percentage (decimal(21,9)), pdf_amount (decimal(21,9)), employee_id (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPegged Currency Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), source_currency (varchar(140)), pegged_against (varchar(140)), pegged_exchange_rate (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPeriod Closing Voucher
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), transaction_date (date), company (varchar(140)), fiscal_year (varchar(140)), period_start_date (date), period_end_date (date), amended_from (varchar(140)), closing_account_head (varchar(140)), gle_processing_status (varchar(140)), remarks (text), error_message (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPersonal Data Deletion Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email (varchar(140)), status (varchar(140)), anonymization_matrix (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPersonal Data Deletion Step
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), status (varchar(140)), partial (int(1)), fields (text), filtered_by (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPersonal Data Download Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), user_name (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPersonal Experience__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), organization_u_r (varchar(140)), employment_type_u_r (varchar(140)), designation_u_r (varchar(140)), department_u_r (varchar(140)), from_date_u_r (date), to_date_u_r (date), total_experience_u_r (int(11)), nature_of_work__responsibilities_u_r (text), currently_working_u_r (int(1)), exp_certificate_u_r (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPersonal Qualification__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), level_u_r (varchar(140)), course_name_u_r (varchar(140)), specialization_u_r (varchar(140)), institution_u_r (varchar(140)), university_u_r (varchar(140)), year_of_passing_u_r (int(11)), result_type_u_r (varchar(140)), score_u_r (varchar(140)), certificate_file_u_r (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), division_u_r (varchar(140))

## tabPick List
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), purpose (varchar(140)), customer (varchar(140)), customer_name (varchar(140)), work_order (varchar(140)), material_request (varchar(140)), for_qty (decimal(21,9)), parent_warehouse (varchar(140)), consider_rejected_warehouses (int(1)), pick_manually (int(1)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), scan_mode (int(1)), prompt_qty (int(1)), amended_from (varchar(140)), group_same_items (int(1)), status (varchar(140)), delivery_status (varchar(140)), per_delivered (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPick List Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), description (text), item_group (varchar(140)), warehouse (varchar(140)), qty (decimal(21,9)), stock_qty (decimal(21,9)), picked_qty (decimal(21,9)), stock_reserved_qty (decimal(21,9)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_uom (varchar(140)), delivered_qty (decimal(21,9)), actual_qty (decimal(21,9)), company_total_stock (decimal(21,9)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), serial_no (text), batch_no (varchar(140)), sales_order (varchar(140)), sales_order_item (varchar(140)), product_bundle_item (varchar(140)), material_request (varchar(140)), material_request_item (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPlant Floor
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), floor_name (varchar(140)), company (varchar(140)), warehouse (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPo Commit Adjustment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), purchase_order_number (varchar(140)), po_total_value (decimal(21,9)), total_committed_till_now (decimal(21,9)), account_head (varchar(140)), purchase_settlement_amount (decimal(21,9)), customer_delivery (varchar(140)), workflow_state (varchar(140)), amended_from (varchar(140)), upload_attachments (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), other_expenses (varchar(140)), particulars (varchar(140)), ref_details (int(11))

## tabPortal Menu Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), enabled (int(1)), route (varchar(140)), reference_doctype (varchar(140)), role (varchar(140)), target (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPortal User
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Closing Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), period_start_date (datetime(6)), period_end_date (datetime(6)), posting_date (date), posting_time (time(6)), pos_opening_entry (varchar(140)), status (varchar(140)), company (varchar(140)), pos_profile (varchar(140)), user (varchar(140)), grand_total (decimal(21,9)), net_total (decimal(21,9)), total_quantity (decimal(21,9)), error_message (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPOS Closing Entry Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), mode_of_payment (varchar(140)), opening_amount (decimal(21,9)), expected_amount (decimal(21,9)), closing_amount (decimal(21,9)), difference (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Closing Entry Taxes
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_head (varchar(140)), rate (decimal(21,9)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Customer Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), customer_group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fieldname (varchar(140)), label (varchar(140)), fieldtype (varchar(140)), options (text), default_value (varchar(140)), reqd (int(1)), read_only (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), customer (varchar(140)), customer_name (varchar(140)), tax_id (varchar(140)), pos_profile (varchar(140)), consolidated_invoice (varchar(140)), is_pos (int(1)), is_return (int(1)), update_billed_amount_in_sales_order (int(1)), update_billed_amount_in_delivery_note (int(1)), company (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), due_date (date), amended_from (varchar(140)), return_against (varchar(140)), project (varchar(140)), cost_center (varchar(140)), po_no (varchar(140)), po_date (date), customer_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (varchar(140)), contact_email (varchar(140)), territory (varchar(140)), shipping_address_name (varchar(140)), shipping_address (text), company_address (varchar(140)), company_address_display (text), company_contact_person (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), selling_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), set_warehouse (varchar(140)), scan_barcode (varchar(140)), total_billing_amount (decimal(21,9)), total_qty (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), total_net_weight (decimal(21,9)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), tax_category (varchar(140)), other_charges_calculation (longtext), base_total_taxes_and_charges (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), loyalty_points (int(11)), loyalty_amount (decimal(21,9)), redeem_loyalty_points (int(1)), loyalty_program (varchar(140)), loyalty_redemption_account (varchar(140)), loyalty_redemption_cost_center (varchar(140)), coupon_code (varchar(140)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (varchar(140)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), rounded_total (decimal(21,9)), in_words (varchar(140)), total_advance (decimal(21,9)), outstanding_amount (decimal(21,9)), allocate_advances_automatically (int(1)), payment_terms_template (varchar(140)), cash_bank_account (varchar(140)), base_paid_amount (decimal(21,9)), paid_amount (decimal(21,9)), base_change_amount (decimal(21,9)), change_amount (decimal(21,9)), account_for_change_amount (varchar(140)), write_off_amount (decimal(21,9)), base_write_off_amount (decimal(21,9)), write_off_outstanding_amount_automatically (int(1)), write_off_account (varchar(140)), write_off_cost_center (varchar(140)), tc_name (varchar(140)), terms (longtext), letter_head (varchar(140)), group_same_items (int(1)), language (varchar(140)), select_print_heading (varchar(140)), inter_company_invoice_reference (varchar(140)), customer_group (varchar(140)), campaign (varchar(140)), is_discounted (int(1)), status (varchar(140)), source (varchar(140)), debit_to (varchar(140)), party_account_currency (varchar(140)), is_opening (varchar(140)), remarks (text), sales_partner (varchar(140)), amount_eligible_for_commission (decimal(21,9)), commission_rate (decimal(21,9)), total_commission (decimal(21,9)), from_date (date), to_date (date), auto_repeat (varchar(140)), against_income_account (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPOS Invoice Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), barcode (varchar(140)), has_item_scanned (int(1)), item_code (varchar(140)), item_name (varchar(140)), customer_item_code (varchar(140)), description (longtext), item_group (varchar(140)), brand (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), price_list_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,2)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), item_tax_template (varchar(140)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), is_free_item (int(1)), grant_commission (int(1)), net_rate (decimal(21,9)), net_amount (decimal(21,9)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), delivered_by_supplier (int(1)), income_account (varchar(140)), is_fixed_asset (int(1)), asset (varchar(140)), finance_book (varchar(140)), expense_account (varchar(140)), deferred_revenue_account (varchar(140)), service_stop_date (date), enable_deferred_revenue (int(1)), service_start_date (date), service_end_date (date), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), warehouse (varchar(140)), target_warehouse (varchar(140)), quality_inspection (varchar(140)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), allow_zero_valuation_rate (int(1)), item_tax_rate (text), actual_batch_qty (decimal(21,9)), actual_qty (decimal(21,9)), serial_no (text), batch_no (varchar(140)), sales_order (varchar(140)), so_detail (varchar(140)), pos_invoice_item (varchar(140)), delivery_note (varchar(140)), dn_detail (varchar(140)), delivered_qty (decimal(21,9)), cost_center (varchar(140)), project (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Invoice Merge Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), posting_date (date), posting_time (time(6)), merge_invoices_based_on (varchar(140)), pos_closing_entry (varchar(140)), customer (varchar(140)), customer_group (varchar(140)), consolidated_invoice (varchar(140)), consolidated_credit_note (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPOS Invoice Reference
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), pos_invoice (varchar(140)), posting_date (date), customer (varchar(140)), grand_total (decimal(21,9)), is_return (int(1)), return_against (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Item Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Opening Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), period_start_date (datetime(6)), period_end_date (date), status (varchar(140)), posting_date (date), set_posting_date (int(1)), company (varchar(140)), pos_profile (varchar(140)), pos_closing_entry (varchar(140)), user (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPOS Opening Entry Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), mode_of_payment (varchar(140)), opening_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Payment Method
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), default (int(1)), allow_in_returns (int(1)), mode_of_payment (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Profile
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), customer (varchar(140)), country (varchar(140)), disabled (int(1)), warehouse (varchar(140)), campaign (varchar(140)), company_address (varchar(140)), hide_images (int(1)), hide_unavailable_items (int(1)), auto_add_item_to_cart (int(1)), validate_stock_on_save (int(1)), print_receipt_on_order_complete (int(1)), ignore_pricing_rule (int(1)), allow_rate_change (int(1)), allow_discount_change (int(1)), disable_grand_total_to_default_mop (int(1)), allow_partial_payment (int(1)), print_format (varchar(140)), letter_head (varchar(140)), tc_name (varchar(140)), select_print_heading (varchar(140)), selling_price_list (varchar(140)), currency (varchar(140)), write_off_account (varchar(140)), write_off_cost_center (varchar(140)), write_off_limit (decimal(21,9)), account_for_change_amount (varchar(140)), disable_rounded_total (int(1)), income_account (varchar(140)), expense_account (varchar(140)), taxes_and_charges (varchar(140)), tax_category (varchar(140)), apply_discount_on (varchar(140)), cost_center (varchar(140)), project (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPOS Profile User
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), default (int(1)), user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPOS Search Fields
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), field (varchar(140)), fieldname (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPrepared Report
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), report_name (varchar(140)), job_id (varchar(140)), report_end_time (datetime(6)), peak_memory_usage (int(11)), error_message (text), filters (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPrice List
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), price_list_name (varchar(140)), currency (varchar(140)), buying (int(1)), selling (int(1)), price_not_uom_dependent (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPrice List Country
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), country (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPricing Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), title (varchar(140)), disable (int(1)), apply_on (varchar(140)), price_or_product_discount (varchar(140)), warehouse (varchar(140)), mixed_conditions (int(1)), is_cumulative (int(1)), coupon_code_based (int(1)), apply_rule_on_other (varchar(140)), other_item_code (varchar(140)), other_item_group (varchar(140)), other_brand (varchar(140)), selling (int(1)), buying (int(1)), applicable_for (varchar(140)), customer (varchar(140)), customer_group (varchar(140)), territory (varchar(140)), sales_partner (varchar(140)), campaign (varchar(140)), supplier (varchar(140)), supplier_group (varchar(140)), min_qty (decimal(21,9)), max_qty (decimal(21,9)), min_amt (decimal(21,9)), max_amt (decimal(21,9)), same_item (int(1)), free_item (varchar(140)), free_qty (decimal(21,9)), free_item_rate (decimal(21,9)), free_item_uom (varchar(140)), round_free_qty (int(1)), dont_enforce_free_item_qty (int(1)), is_recursive (int(1)), recurse_for (decimal(21,9)), apply_recursion_over (decimal(21,9)), valid_from (date), valid_upto (date), company (varchar(140)), currency (varchar(140)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_or_discount (varchar(140)), apply_discount_on (varchar(140)), rate (decimal(21,9)), discount_amount (decimal(21,9)), discount_percentage (decimal(21,9)), for_price_list (varchar(140)), condition (longtext), apply_multiple_pricing_rules (int(1)), apply_discount_on_rate (int(1)), threshold_percentage (decimal(21,9)), validate_applied_rule (int(1)), rule_description (text), has_priority (int(1)), priority (varchar(140)), promotional_scheme_id (varchar(140)), promotional_scheme (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPricing Rule Brand
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), brand (varchar(140)), uom (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPricing Rule Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), pricing_rule (varchar(140)), item_code (varchar(140)), margin_type (varchar(140)), rate_or_discount (varchar(140)), child_docname (varchar(140)), rule_applied (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPricing Rule Item Code
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), uom (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPricing Rule Item Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_group (varchar(140)), uom (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPrincipal Supplier
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), principal_supplier_name (varchar(140)), addres (text), item_type (varchar(140)), agreement_no (varchar(140)), email (varchar(140)), status (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPrint Format
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), doc_type (varchar(140)), module (varchar(140)), default_print_language (varchar(140)), standard (varchar(140)), custom_format (int(1)), disabled (int(1)), pdf_generator (varchar(140)), print_format_type (varchar(140)), raw_printing (int(1)), html (longtext), raw_commands (longtext), margin_top (decimal(21,9)), margin_bottom (decimal(21,9)), margin_left (decimal(21,9)), margin_right (decimal(21,9)), align_labels_right (int(1)), show_section_headings (int(1)), line_breaks (int(1)), absolute_value (int(1)), font_size (int(11)), font (varchar(140)), page_number (varchar(140)), css (longtext), format_data (longtext), print_format_builder (int(1)), print_format_builder_beta (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), print_format_for (varchar(140)), report (varchar(140))

## tabPrint Format Field Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), field (varchar(140)), template_file (varchar(140)), module (varchar(140)), standard (int(1)), template (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPrint Heading
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), print_heading (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPrint Style
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), print_style_name (varchar(140)), disabled (int(1)), standard (int(1)), css (longtext), preview (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProcess Deferred Accounting
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), type (varchar(140)), account (varchar(140)), posting_date (date), start_date (date), end_date (date), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProcess Payment Reconciliation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), party_type (varchar(140)), party (varchar(140)), receivable_payable_account (varchar(140)), default_advance_account (varchar(140)), from_invoice_date (date), to_invoice_date (date), from_payment_date (date), to_payment_date (date), cost_center (varchar(140)), bank_cash_account (varchar(140)), status (varchar(140)), error_log (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProcess Payment Reconciliation Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), process_pr (varchar(140)), status (varchar(140)), allocated (int(1)), reconciled (int(1)), total_allocations (int(11)), reconciled_entries (int(11)), error_log (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProcess Payment Reconciliation Log Allocations
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_type (varchar(140)), reference_name (varchar(140)), reference_row (varchar(140)), invoice_type (varchar(140)), invoice_number (varchar(140)), allocated_amount (decimal(21,9)), unreconciled_amount (decimal(21,9)), amount (decimal(21,9)), is_advance (varchar(140)), difference_amount (decimal(21,9)), gain_loss_posting_date (date), difference_account (varchar(140)), exchange_rate (decimal(21,9)), currency (varchar(140)), reconciled (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProcess Period Closing Voucher
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parent_pcv (varchar(140)), status (varchar(140)), p_l_closing_balance (longtext), bs_closing_balance (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProcess Period Closing Voucher Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), processing_date (date), report_type (varchar(140)), status (varchar(140)), closing_balance (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProcess Statement Of Accounts
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), report (varchar(140)), from_date (date), posting_date (date), company (varchar(140)), account (varchar(140)), categorize_by (varchar(140)), territory (varchar(140)), ignore_exchange_rate_revaluation_journals (int(1)), ignore_cr_dr_notes (int(1)), to_date (date), finance_book (varchar(140)), currency (varchar(140)), payment_terms_template (varchar(140)), sales_partner (varchar(140)), sales_person (varchar(140)), show_remarks (int(1)), based_on_payment_terms (int(1)), customer_collection (varchar(140)), collection_name (varchar(140)), primary_mandatory (int(1)), show_net_values_in_party_account (int(1)), orientation (varchar(140)), include_break (int(1)), include_ageing (int(1)), ageing_based_on (varchar(140)), letter_head (varchar(140)), terms_and_conditions (varchar(140)), enable_auto_email (int(1)), sender (varchar(140)), frequency (varchar(140)), filter_duration (int(11)), start_date (date), pdf_name (varchar(140)), subject (varchar(140)), body (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProcess Statement Of Accounts CC
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), cc (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProcess Statement Of Accounts Customer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), customer (varchar(140)), customer_name (varchar(140)), billing_email (varchar(140)), primary_email (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProcess Subscription
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), posting_date (date), subscription (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProduct Bundle
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), new_item_code (varchar(140)), description (varchar(140)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProduct Bundle Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), qty (decimal(21,9)), description (longtext), rate (decimal(21,9)), uom (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProduction Plan
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), get_items_from (varchar(140)), posting_date (date), item_code (varchar(140)), customer (varchar(140)), warehouse (varchar(140)), project (varchar(140)), sales_order_status (varchar(140)), from_date (date), to_date (date), from_delivery_date (date), to_delivery_date (date), combine_items (int(1)), combine_sub_items (int(1)), sub_assembly_warehouse (varchar(140)), skip_available_sub_assembly_item (int(1)), include_non_stock_items (int(1)), include_subcontracted_items (int(1)), consider_minimum_order_qty (int(1)), include_safety_stock (int(1)), ignore_existing_ordered_qty (int(1)), for_warehouse (varchar(140)), total_planned_qty (decimal(21,9)), total_produced_qty (decimal(21,9)), status (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProduction Plan Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), include_exploded_items (int(1)), item_code (varchar(140)), bom_no (varchar(140)), planned_qty (decimal(21,9)), stock_uom (varchar(140)), warehouse (varchar(140)), planned_start_date (datetime(6)), pending_qty (decimal(21,9)), ordered_qty (decimal(21,9)), description (longtext), produced_qty (decimal(21,9)), sales_order (varchar(140)), sales_order_item (varchar(140)), material_request (varchar(140)), material_request_item (varchar(140)), product_bundle_item (varchar(140)), item_reference (varchar(140)), temporary_name (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProduction Plan Item Reference
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_reference (varchar(140)), sales_order (varchar(140)), sales_order_item (varchar(140)), qty (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProduction Plan Material Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), material_request (varchar(140)), material_request_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProduction Plan Material Request Warehouse
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), warehouse (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProduction Plan Sales Order
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_order (varchar(140)), sales_order_date (date), customer (varchar(140)), grand_total (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProduction Plan Sub Assembly Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), production_item (varchar(140)), item_name (varchar(140)), fg_warehouse (varchar(140)), parent_item_code (varchar(140)), schedule_date (datetime(6)), sales_order (varchar(140)), sales_order_item (varchar(140)), qty (decimal(21,9)), bom_no (varchar(140)), bom_level (int(11)), type_of_manufacturing (varchar(140)), supplier (varchar(140)), wo_produced_qty (decimal(21,9)), purchase_order (varchar(140)), production_plan_item (varchar(140)), ordered_qty (decimal(21,9)), received_qty (decimal(21,9)), indent (int(11)), uom (varchar(140)), stock_uom (varchar(140)), description (text), actual_qty (decimal(21,9)), projected_qty (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProforma_Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_no (varchar(140)), invoice_content (longtext), invoice_attachment (text), approver_name (varchar(140)), approver_email (varchar(140)), approver_date (datetime(6)), approver_signature (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140))

## tabProject
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), project_name (varchar(140)), status (varchar(140)), project_type (varchar(140)), is_active (varchar(140)), percent_complete_method (varchar(140)), percent_complete (decimal(21,9)), project_template (varchar(140)), expected_start_date (date), expected_end_date (date), priority (varchar(140)), department (varchar(140)), customer (varchar(140)), sales_order (varchar(140)), copied_from (varchar(140)), notes (longtext), actual_start_date (date), actual_time (decimal(21,9)), actual_end_date (date), estimated_costing (decimal(21,9)), total_costing_amount (decimal(21,9)), total_purchase_cost (decimal(21,9)), company (varchar(140)), total_sales_amount (decimal(21,9)), total_billable_amount (decimal(21,9)), total_billed_amount (decimal(21,9)), total_consumed_material_cost (decimal(21,9)), cost_center (varchar(140)), gross_margin (decimal(21,9)), per_gross_margin (decimal(21,9)), collect_progress (int(1)), holiday_list (varchar(140)), frequency (varchar(140)), from_time (time(6)), to_time (time(6)), first_email (time(6)), second_email (time(6)), daily_time_to_send (time(6)), day_to_send (varchar(140)), weekly_time_to_send (time(6)), subject (varchar(140)), message (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text), total_expense_claim (decimal(21,9))

## tabProject Account and Scheme Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_the_account_type_pfms (varchar(140)), scheme_name (varchar(140)), enter_scheme_number (varchar(140)), account_number (varchar(140)), bank_name (varchar(140)), existing_project_number (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProject Additional PI
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), pi_email (varchar(140)), pi_name (varchar(140)), pi_designation (varchar(140)), pi_department (varchar(140)), pi_address (varchar(140)), pi_contact (varchar(20)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Co-Investigator
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), copi_email (varchar(140)), copi_name (varchar(140)), copi_designation (varchar(140)), copi_department (varchar(140)), copi_address (text), copi_contact (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Extension
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_ref (varchar(140)), email_id (varchar(140)), applicant_name (varchar(140)), prj_num (varchar(140)), prj_end_date (date), prj_extended_till_date (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProject Files
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_file (text), file_description (text), parent (varchar(140)), parenttype (varchar(140)), parentfield (varchar(140))

## tabProject Fund Transaction
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), transaction_number (varchar(140)), transaction_date (date), amount (decimal(21,9)), attachment (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Number Generation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), current_year1 (varchar(4)), category (varchar(3)), project_no (varchar(23)), select_department (varchar(140)), dept_initial (varchar(4)), project_type (varchar(2)), emp_id (varchar(5)), emp_initial (varchar(4)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProject Proposal
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), pi_webmail (varchar(140)), project_type (varchar(140)), other_project_type_name (varchar(140)), project_title (varchar(140)), project_objective (text), project_deliverables (text), executive_summary (text), upload_proj_prop (text), funding_agen (varchar(140)), funding_agency_schemes (text), funding_agency_type (varchar(140)), origin_of_funding_agency (varchar(140)), funding_agency_ministry (varchar(140)), fund_agen_initials (varchar(140)), address_country (varchar(140)), address_street_village_locality (varchar(140)), address_state (varchar(140)), address_postal_code (varchar(140)), implementation_department (varchar(140)), consultancy_category (varchar(140)), involves_international_travel (varchar(140)), project_duration_months (int(11)), project_duration_days (int(11)), applicant_type (varchar(140)), applicant_type_label (varchar(140)), pi_employee_id (varchar(140)), principal_investigator_name (varchar(140)), designation (varchar(140)), applicant_department (varchar(140)), pi_userid (varchar(140)), department_head (varchar(140)), head_approver (varchar(140)), is_additional_pi (varchar(140)), has_co_pi (varchar(140)), total_first_year_budget (decimal(21,9)), total_second_year_budget (decimal(21,9)), total_third_year_budget (decimal(21,9)), total_fourth_year_budget (decimal(21,9)), total_fifth_year_budget (decimal(21,9)), grand_total_proposal (decimal(21,9)), total_budget_amount (decimal(21,9)), equipment_checkbox (int(1)), manpower_checkbox (int(1)), needs_committee_clearance (varchar(140)), committees (varchar(140)), other_committee_specify (varchar(140)), ethics_committee_details (varchar(140)), ethics_other_details (varchar(140)), biosafety_category (varchar(140)), declaration_html (int(1)), workflow_status_display (varchar(140)), endorsement_status (varchar(140)), approver_signature (longtext), approver_name (varchar(140)), approver_date (datetime(6)), edited_endorsement_content (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140))

## tabProject Received Budget
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_head (varchar(140)), amount_received (decimal(21,9)), remarks (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Registration
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), pi_webmail (varchar(140)), project_type (varchar(140)), other_project_type_name (varchar(140)), consultancy_category (varchar(140)), consultancy_gstin (varchar(140)), consultancy_gst_rate (decimal(21,9)), cat_d_grand_total_input (decimal(21,9)), cat_d_project_cost_excl_gst (decimal(21,9)), cat_d_consultancy_fee_input (decimal(21,9)), operational_expense_input_inc_10_oh (decimal(21,9)), cat_d_cf_base (decimal(21,9)), cat_d_oe_base (decimal(21,9)), cat_d_total_overhead (decimal(21,9)), cat_d_institute_share (decimal(21,9)), cat_d_gst_amt (decimal(21,9)), cat_d_grand_total_calc (decimal(21,9)), cat_ef_total_amount (decimal(21,9)), cat_ef_honorarium (decimal(21,9)), cat_ef_institute_share (decimal(21,9)), cat_ef_gst (decimal(21,9)), cat_ef_grand_total (decimal(21,9)), project_title (longtext), project_objective (text), project_deliverables (text), executive_summary (text), upload_proj_prop (text), my_projects (varchar(140)), project_no (varchar(30)), funding_agen (varchar(140)), funding_agency_schemes (text), gstin_number (varchar(140)), funding_agency_type (varchar(140)), origin_of_funding_agency (varchar(140)), funding_agency_ministry (varchar(140)), fund_agen_initials (varchar(140)), funding_agency_id (varchar(140)), address_country (varchar(140)), address_street_village_locality (longtext), address_state (varchar(140)), address_postal_code (varchar(140)), funding_agency_type_other (varchar(140)), nature_funding_agency_non_govt (varchar(140)), select_funding_agency (varchar(140)), funding_agency_other (varchar(140)), implementation_department (varchar(140)), involves_international_travel (varchar(140)), prj_start_date (date), project_duration_months (int(11)), project_duration_days (int(11)), prj_end_date (date), amended_from (varchar(140)), applicant_type (varchar(140)), applicant_type_label (varchar(140)), pi_employee_id (varchar(140)), principal_investigator_name (varchar(140)), designation (varchar(140)), applicant_department (varchar(140)), pi_userid (varchar(140)), department_head (varchar(140)), head_approver (varchar(140)), is_additional_pi (varchar(140)), has_co_pi (varchar(140)), total_first_year_budget (decimal(21,9)), total_second_year_budget (decimal(21,9)), total_third_year_budget (decimal(21,9)), total_fourth_year_budget (decimal(21,9)), total_fifth_year_budget (decimal(21,9)), grand_total_proposal (decimal(21,9)), total_budget_amount (decimal(21,9)), equipment_checkbox (int(1)), manpower_checkbox (int(1)), overhead_percentage_research (decimal(21,9)), overhead_research (decimal(21,9)), budget_including_overhead_research (decimal(21,9)), service_tax_research (decimal(21,9)), grand_total_research (decimal(21,9)), needs_committee_clearance (varchar(140)), committees (varchar(140)), other_committee_specify (varchar(140)), ethics_committee_details (varchar(140)), ethics_other_details (varchar(140)), biosafety_category (varchar(140)), declaration_html (int(1)), need_endorsement_copy (varchar(140)), have_sanction_details (varchar(140)), text_editor_zwfu (longtext), total_sanctioned_amount (decimal(21,9)), sanctioned_letter_no (varchar(140)), sanctioned_letter_date (date), total_first_year_budget_1 (decimal(21,9)), total_second_year_budget_1 (decimal(21,9)), total_third_year_budget_1 (decimal(21,9)), total_fourth_year_budget_1 (decimal(21,9)), total_fifth_year_budget_1 (decimal(21,9)), grand_total_proposal_1 (decimal(21,9)), have_fund_details (varchar(140)), is_gst_invoice_issued (varchar(140)), invoice_details (varchar(140)), amount_received (decimal(21,9)), iitg_bank_account_number (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), is_the_account_type_pfms (varchar(140)), existing_project_number (varchar(140)), enter_scheme_number (varchar(140)), scheme_name (varchar(140)), account_number (varchar(140)), bank_name (varchar(140)), workflow_state (varchar(140)), e_honorariumn_30 (decimal(21,9)), e_institute_share_30 (decimal(21,9)), e_honorariumn_70 (decimal(21,9)), is_pdf_project (int(1)), pdf_employee_id (varchar(140)), is_overhead_project (int(1)), overhead_fund_type (varchar(140)), overhead_scope_id (varchar(140)), mentor_user_id (varchar(140)), money_recieved (int(1))

## tabProject Sanction File
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sanction_file (text), description (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Sanctioned Budget
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_head (varchar(140)), first_year_budget (decimal(21,9)), second_year_budget (decimal(21,9)), third_year_budget (decimal(21,9)), fourth_year_budget (decimal(21,9)), fifth_year_budget (decimal(21,9)), total_proposal_of_heads (decimal(21,9)), is_total_row (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), sixth_year_budget (decimal(21,9))

## tabProject Staff Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ps_emp_id (varchar(140)), ps_first_name (varchar(140)), ps_middle_name (varchar(140)), ps_last_name (varchar(140)), ps_email_id (varchar(140)), ps_phone_number (varchar(140)), ps_department (varchar(140)), ps_designation (varchar(140)), ps_date_of_birth (date), ps_fathers_name (varchar(140)), ps_present_address (text), ps_permanent_address (text), ps_pan (varchar(140)), ps_aadhar_number (varchar(140)), ps_blood_group (varchar(140)), ps_maritial_status (varchar(140)), ps_basic_salary (varchar(140)), ps_hra (varchar(140)), ps_ma (varchar(140)), ps_hostel (varchar(140)), ps_citizenship (varchar(140)), ps_aon (varchar(140)), ps_mro (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), scr_id (varchar(140)), pi_id (varchar(140)), ps_gender (varchar(140)), ps_joining_date (date), ps_term_completion_date (date), ps_photo (text), ps_signature (text), ps_medical_certificate (text), amended_from (varchar(140)), application_id (varchar(140)), project_no (varchar(140)), bank_account_number (varchar(140)), ps_ta (varchar(140)), ps_ta_amount (varchar(140)), erp_mail (varchar(140)), ifsc_code (varchar(140)), ps_jrn (varchar(140))

## tabProject Staff Extension
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), ex_proj_name (text), ex_proj_no (varchar(140)), ex_name (varchar(140)), ex_emp_id (varchar(140)), ex_designation (varchar(140)), department (varchar(140)), ex_doj (date), ex_date_of_expiry (date), ex_last_ex_date (date), ex_no_of_mon_worked (varchar(140)), ex_no_of_days_worked (varchar(140)), ex_period (varchar(140)), ex_period_pi (varchar(140)), ex_period_staff (varchar(140)), increment_by_pi (varchar(140)), increment_by_staff (varchar(140)), ex_current_basic (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), tenure_row_created (int(1)), ex_computed_new_joining_date (date), ex_computed_new_completion_date (date), ex_final_new_joining_date (date), ex_final_new_completion_date (date), ex_scr_id (varchar(140)), ex_order_type (varchar(140)), ex_order_html (longtext), ex_order_printed (int(1)), ex_order_printed_on (datetime(6)), ex_order_printed_by (varchar(140)), ex_order_no (varchar(140))

## tabProject Staff Resignation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), applicant_email_id (varchar(140)), applicant_name (varchar(140)), applicant_emp_id (varchar(140)), applicant_prj_num (varchar(140)), applicant_designation (varchar(140)), applicant_department (varchar(140)), resignation_date (date), reason (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140))

## tabProject Staff Tenure Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), pstd_joining_date (date), pstd_term_completion_date (date), pstd_basic_salary (varchar(140)), pstd_increment (varchar(140)), pstd_hra (varchar(140)), pstd_extension_sought (varchar(140)), pstd_joining_number (varchar(140)), pstd_pi_extension_sought (varchar(140)), pstd_staff_extension_sought (varchar(140)), pstd_tentative_joining_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), pstd_scr_id (varchar(140))

## tabProject Supporting Document
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), attachment (text), description (varchar(140)), upload_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProject Template Task
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), task (varchar(140)), subject (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_type (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProject Update
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), project (varchar(140)), sent (int(1)), date (date), time (time(6)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProject User
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), email (varchar(140)), image (varchar(140)), full_name (varchar(140)), welcome_email_sent (int(1)), view_attachments (int(1)), hide_timesheets (int(1)), project_status (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProject Verification
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project (varchar(140)), application_doctype (varchar(140)), application_name (varchar(140)), verification_status (varchar(140)), remarks (text), verified_by (varchar(140)), verified_on (datetime(6)), ip_address (varchar(140)), user_agent (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabprojectregistrationbasicdetails_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_number (varchar(140)), ref_num (varchar(140)), employee_id (varchar(140)), initiated_employee_id (varchar(140)), name_of_registrant (varchar(140)), project_registered_by (varchar(140)), pi_webmail (varchar(140)), designation (varchar(140)), department_id (int(11)), project_type (varchar(140)), project_category (varchar(140)), other_project_category_name (varchar(140)), project_title (text), project_objectives (longtext), project_deliverables (longtext), project_executive_summery (longtext), pi_from_iitg (int(1)), has_copi (int(1)), collaborating_institute (varchar(140)), funding_agency_type (varchar(140)), funding_agency (varchar(140)), project_scheme (varchar(140)), total_budget_amount (decimal(21,9)), overhead_amount_percentage (decimal(21,9)), overhead_amount (decimal(21,9)), budget_with_overhead_amount (decimal(21,9)), gst (decimal(21,9)), grand_total (decimal(21,9)), gstin_number (varchar(140)), space_required (int(1)), duration_in_month (varchar(140)), duration_in_days (varchar(140)), project_implementation_location (varchar(140)), clearance_required (varchar(140)), clearance_ethics_committee (varchar(140)), international_travel (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabprojectstaffjoiningdetails_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ref_num (varchar(140)), employee_id (varchar(140)), designation_id (int(11)), project_number (varchar(140)), department_id (int(11)), term_completion_date (date), applicant_joining_date (date), active_status (int(1)), apply_status (varchar(140)), apply_date (date), verdict_date (varchar(140)), appointment_order_number (varchar(140)), office_order_generated (int(1)), applied_basic (decimal(21,9)), increment (decimal(21,9)), hra (decimal(21,9)), medical_allowance (int(1)), travel_allowance (int(1)), medical_deduction (int(1)), funding_agency_id (varchar(140)), sent_to_director_time (int(11)), director_approval_time (date), director_approval_uploaded (int(1)), duration_pi_extension_sought (int(11)), current_basic (decimal(21,9)), staff_extension_sought (int(11)), pi_increment (int(1)), staff_increment (int(1)), tentative_joining_date (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabproject_fund_recive_details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabproject_registration_equipment_details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_name (varchar(140)), item_description (text), item_quantity (varchar(140)), equip_unit_cost (decimal(21,9)), equip_total_unit_cost (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabproject_registration_manpower_details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), designation_name (varchar(140)), vacancies (varchar(140)), manpower_salary (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabproject_sanction_details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), total_sanction_amount (decimal(21,9)), sanction_letter_no (varchar(140)), sanction_letter_date (date), total_first_year_budget_1 (decimal(21,9)), total_second_year_budget_1 (decimal(21,9)), total_third_year_budget_1 (decimal(21,9)), total_fourth_year_budget_1 (decimal(21,9)), total_fifth_year_budget_1 (decimal(21,9)), grand_total_proposal_1 (decimal(21,9)), have_fund_detail (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabproject_staff_details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ps_emp_id (varchar(140)), ps_first_name (varchar(140)), ps_middle_name (varchar(140)), ps_last_name (varchar(140)), ps_email_id (varchar(140)), ps_phone_number (varchar(140)), ps_department (varchar(140)), ps_designation (varchar(140)), ps_date_of_birth (date), ps_fathers_name (varchar(140)), ps_present_address (text), ps_permanent_address (text), ps_pan (varchar(140)), ps_aadhar_number (varchar(140)), ps_blood_group (varchar(140)), ps_maritial_status (varchar(140)), ps_basic_salary (varchar(140)), ps_hra (varchar(140)), ps_ma (varchar(140)), ps_hostel (varchar(140)), ps_citizenship (varchar(140)), ps_aon (varchar(140)), ps_mro (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabproject_staff_tenure_details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), pstd_joining_date (date), pstd_term_completion_date (date), pstd_basic_salary (varchar(140)), pstd_increment (varchar(140)), pstd_hra (varchar(140)), pstd_extension_sought (varchar(140)), pstd_joining_number (varchar(140)), pstd_pi_extension_sought (varchar(140)), pstd_staff_extension_sought (varchar(140)), pstd_tentative_joining_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPromotional Scheme
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), apply_on (varchar(140)), disable (int(1)), mixed_conditions (int(1)), is_cumulative (int(1)), apply_rule_on_other (varchar(140)), other_item_code (varchar(140)), other_item_group (varchar(140)), other_brand (varchar(140)), selling (int(1)), buying (int(1)), applicable_for (varchar(140)), valid_from (date), valid_upto (date), company (varchar(140)), currency (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPromotional Scheme Price Discount
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disable (int(1)), apply_multiple_pricing_rules (int(1)), rule_description (text), min_qty (decimal(21,9)), max_qty (decimal(21,9)), min_amount (decimal(21,9)), max_amount (decimal(21,9)), rate_or_discount (varchar(140)), rate (decimal(21,9)), discount_amount (decimal(21,9)), discount_percentage (decimal(21,9)), for_price_list (varchar(140)), warehouse (varchar(140)), threshold_percentage (decimal(21,9)), validate_applied_rule (int(1)), priority (varchar(140)), apply_discount_on_rate (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPromotional Scheme Product Discount
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disable (int(1)), apply_multiple_pricing_rules (int(1)), rule_description (text), min_qty (decimal(21,9)), max_qty (decimal(21,9)), min_amount (decimal(21,9)), max_amount (decimal(21,9)), same_item (int(1)), free_item (varchar(140)), free_qty (decimal(21,9)), free_item_uom (varchar(140)), free_item_rate (decimal(21,9)), round_free_qty (int(1)), warehouse (varchar(140)), threshold_percentage (decimal(21,9)), priority (varchar(140)), is_recursive (int(1)), recurse_for (decimal(21,9)), apply_recursion_over (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProperty Setter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_system_generated (int(1)), doctype_or_field (varchar(140)), doc_type (varchar(140)), field_name (varchar(140)), row_name (varchar(140)), module (varchar(140)), property (varchar(140)), property_type (varchar(140)), value (text), default_value (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabproposed budget breakup
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), budget_of_year (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabproprietary_purchase
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_no (varchar(140)), project_ref (varchar(140)), pp_manufacturer_name (varchar(140)), pp_estimated_basic_value (varchar(140)), pp_pack_and_forward (varchar(140)), pp_freight (varchar(140)), pp_other_charges (varchar(140)), pp_grand_total (varchar(140)), pp_mode_of_payment (varchar(140)), pp_delivery_period (varchar(140)), pp_warranty (varchar(140)), pp_supplier_details (longtext), pp_supplier_email (varchar(140)), pp_indenter_contact_number (varchar(140)), pp_sanctioned_by_funding_agency (varchar(140)), pp_proprietary_certificate (text), pp_upload_quotation (text), pp_dec_1 (int(1)), pp_dec_2 (int(1)), pp_dec_3 (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), indent_cum_sanction_sheet_id (varchar(140)), indent_type (varchar(140)), workflow_state (varchar(140))

## tabProRnd Admin Access Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), timestamp (datetime(6)), user (varchar(140)), event_type (varchar(140)), target_user (varchar(140)), status (varchar(140)), ip_address (varchar(140)), user_agent (varchar(140)), details (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), client_reported_ip (varchar(140)), action_doctype (varchar(140)), action_docname (varchar(140)), action_type (varchar(140))

## tabProspect
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company_name (varchar(140)), customer_group (varchar(140)), no_of_employees (varchar(140)), annual_revenue (decimal(21,9)), market_segment (varchar(140)), industry (varchar(140)), territory (varchar(140)), prospect_owner (varchar(140)), website (varchar(140)), fax (varchar(140)), company (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabProspect Lead
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), lead (varchar(140)), lead_name (varchar(140)), email (varchar(140)), mobile_no (varchar(140)), lead_owner (varchar(140)), status (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabProspect Opportunity
name (bigint(20)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), opportunity (varchar(140)), amount (decimal(21,9)), stage (varchar(140)), deal_owner (varchar(140)), probability (decimal(21,9)), expected_closing (date), currency (varchar(140)), contact_person (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPSOA Cost Center
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), cost_center_name (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPSOA Project
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_name (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Committee
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), webmail_id (varchar(140)), pc_name (varchar(140)), designation (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), supplier (varchar(140)), supplier_name (varchar(140)), tax_id (varchar(140)), company (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), due_date (date), is_paid (int(1)), is_return (int(1)), return_against (varchar(140)), update_outstanding_for_self (int(1)), update_billed_amount_in_purchase_order (int(1)), update_billed_amount_in_purchase_receipt (int(1)), apply_tds (int(1)), tax_withholding_category (varchar(140)), amended_from (varchar(140)), bill_no (varchar(140)), bill_date (date), cost_center (varchar(140)), project (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), use_transaction_date_exchange_rate (int(1)), buying_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), update_stock (int(1)), set_warehouse (varchar(140)), set_from_warehouse (varchar(140)), is_subcontracted (int(1)), rejected_warehouse (varchar(140)), supplier_warehouse (varchar(140)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_withholding_net_total (decimal(21,9)), base_tax_withholding_net_total (decimal(21,9)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_taxes_and_charges_added (decimal(21,9)), base_taxes_and_charges_deducted (decimal(21,9)), base_total_taxes_and_charges (decimal(21,9)), taxes_and_charges_added (decimal(21,9)), taxes_and_charges_deducted (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (varchar(240)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), use_company_roundoff_cost_center (int(1)), rounded_total (decimal(21,9)), in_words (varchar(240)), total_advance (decimal(21,9)), outstanding_amount (decimal(21,9)), disable_rounded_total (int(1)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), other_charges_calculation (longtext), mode_of_payment (varchar(140)), base_paid_amount (decimal(21,9)), clearance_date (date), cash_bank_account (varchar(140)), paid_amount (decimal(21,9)), allocate_advances_automatically (int(1)), only_include_allocated_payments (int(1)), write_off_amount (decimal(21,9)), base_write_off_amount (decimal(21,9)), write_off_account (varchar(140)), write_off_cost_center (varchar(140)), supplier_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (text), dispatch_address (varchar(140)), dispatch_address_display (longtext), shipping_address (varchar(140)), shipping_address_display (text), billing_address (varchar(140)), billing_address_display (text), payment_terms_template (varchar(140)), ignore_default_payment_terms_template (int(1)), tc_name (varchar(140)), terms (longtext), status (varchar(140)), per_received (decimal(21,9)), credit_to (varchar(140)), party_account_currency (varchar(140)), is_opening (varchar(140)), against_expense_account (text), unrealized_profit_loss_account (varchar(140)), subscription (varchar(140)), auto_repeat (varchar(140)), from_date (date), to_date (date), letter_head (varchar(140)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(140)), on_hold (int(1)), release_date (date), hold_comment (text), is_internal_supplier (int(1)), represents_company (varchar(140)), supplier_group (varchar(140)), inter_company_invoice_reference (varchar(140)), is_old_subcontracting_flow (int(1)), remarks (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPurchase Invoice Advance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_type (varchar(140)), reference_name (varchar(140)), remarks (text), reference_row (varchar(140)), advance_amount (decimal(21,9)), allocated_amount (decimal(21,9)), exchange_gain_loss (decimal(21,9)), ref_exchange_rate (decimal(21,9)), difference_posting_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Invoice Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), product_bundle (varchar(140)), item_name (varchar(140)), description (longtext), brand (varchar(140)), item_group (varchar(140)), image (text), received_qty (decimal(21,9)), qty (decimal(21,9)), rejected_qty (decimal(21,9)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_uom (varchar(140)), stock_qty (decimal(21,9)), price_list_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), item_tax_template (varchar(140)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), stock_uom_rate (decimal(21,9)), is_free_item (int(1)), apply_tds (int(1)), net_rate (decimal(21,9)), net_amount (decimal(21,9)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), valuation_rate (decimal(21,6)), sales_incoming_rate (decimal(21,9)), item_tax_amount (decimal(21,9)), landed_cost_voucher_amount (decimal(21,9)), rm_supp_cost (decimal(21,9)), warehouse (varchar(140)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), from_warehouse (varchar(140)), quality_inspection (varchar(140)), rejected_warehouse (varchar(140)), rejected_serial_and_batch_bundle (varchar(140)), serial_no (text), rejected_serial_no (text), batch_no (varchar(140)), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), expense_account (varchar(140)), wip_composite_asset (varchar(140)), is_fixed_asset (int(1)), asset_location (varchar(140)), asset_category (varchar(140)), deferred_expense_account (varchar(140)), service_stop_date (date), enable_deferred_expense (int(1)), service_start_date (date), service_end_date (date), allow_zero_valuation_rate (int(1)), item_tax_rate (longtext), bom (varchar(140)), include_exploded_items (int(1)), purchase_invoice_item (varchar(140)), purchase_order (varchar(140)), po_detail (varchar(140)), purchase_receipt (varchar(140)), pr_detail (varchar(140)), sales_invoice_item (varchar(140)), material_request (varchar(140)), material_request_item (varchar(140)), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), project (varchar(140)), cost_center (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Order
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), supplier (varchar(140)), supplier_name (varchar(140)), order_confirmation_no (varchar(140)), order_confirmation_date (date), transaction_date (date), schedule_date (date), company (varchar(140)), apply_tds (int(1)), tax_withholding_category (varchar(140)), is_subcontracted (int(1)), has_unit_price_items (int(1)), supplier_warehouse (varchar(140)), amended_from (varchar(140)), cost_center (varchar(140)), project (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), buying_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), set_from_warehouse (varchar(140)), set_warehouse (varchar(140)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_withholding_net_total (decimal(21,9)), base_tax_withholding_net_total (decimal(21,9)), set_reserve_warehouse (varchar(140)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_taxes_and_charges_added (decimal(21,9)), base_taxes_and_charges_deducted (decimal(21,9)), base_total_taxes_and_charges (decimal(21,9)), taxes_and_charges_added (decimal(21,9)), taxes_and_charges_deducted (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_in_words (varchar(240)), base_rounded_total (decimal(21,9)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), rounded_total (decimal(21,9)), disable_rounded_total (int(1)), in_words (varchar(240)), advance_paid (decimal(21,9)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), other_charges_calculation (longtext), supplier_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (text), dispatch_address (varchar(140)), dispatch_address_display (longtext), shipping_address (varchar(140)), shipping_address_display (text), billing_address (varchar(140)), billing_address_display (text), customer (varchar(140)), customer_name (varchar(140)), customer_contact_person (varchar(140)), customer_contact_display (text), customer_contact_mobile (text), customer_contact_email (longtext), payment_terms_template (varchar(140)), tc_name (varchar(140)), terms (longtext), status (varchar(140)), per_billed (decimal(21,9)), per_received (decimal(21,9)), letter_head (varchar(140)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(140)), from_date (date), to_date (date), auto_repeat (varchar(140)), is_internal_supplier (int(1)), represents_company (varchar(140)), ref_sq (varchar(140)), party_account_currency (varchar(140)), inter_company_order_reference (varchar(140)), is_old_subcontracting_flow (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPurchase Order Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fg_item (varchar(140)), fg_item_qty (decimal(21,9)), item_code (varchar(140)), supplier_part_no (varchar(140)), item_name (varchar(140)), brand (varchar(140)), product_bundle (varchar(140)), schedule_date (date), expected_delivery_date (date), item_group (varchar(140)), description (longtext), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), subcontracted_quantity (decimal(21,9)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), price_list_rate (decimal(21,9)), last_purchase_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), item_tax_template (varchar(140)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), stock_uom_rate (decimal(21,9)), is_free_item (int(1)), apply_tds (int(1)), net_rate (decimal(21,9)), net_amount (decimal(21,9)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), from_warehouse (varchar(140)), warehouse (varchar(140)), actual_qty (decimal(21,9)), company_total_stock (decimal(21,9)), material_request (varchar(140)), material_request_item (varchar(140)), sales_order (varchar(140)), sales_order_item (varchar(140)), sales_order_packed_item (varchar(140)), supplier_quotation (varchar(140)), supplier_quotation_item (varchar(140)), delivered_by_supplier (int(1)), against_blanket_order (int(1)), blanket_order (varchar(140)), blanket_order_rate (decimal(21,9)), received_qty (decimal(21,9)), returned_qty (decimal(21,9)), billed_amt (decimal(21,9)), expense_account (varchar(140)), wip_composite_asset (varchar(140)), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), bom (varchar(140)), include_exploded_items (int(1)), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), project (varchar(140)), cost_center (varchar(140)), is_fixed_asset (int(1)), item_tax_rate (longtext), production_plan (varchar(140)), production_plan_item (varchar(140)), production_plan_sub_assembly_item (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Order Item Supplied
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), main_item_code (varchar(140)), rm_item_code (varchar(140)), stock_uom (varchar(140)), reserve_warehouse (varchar(140)), conversion_factor (decimal(21,9)), bom_detail_no (varchar(140)), reference_name (varchar(140)), rate (decimal(21,9)), amount (decimal(21,9)), required_qty (decimal(21,9)), supplied_qty (decimal(21,9)), consumed_qty (decimal(21,9)), returned_qty (decimal(21,9)), total_supplied_qty (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Receipt
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), supplier (varchar(140)), supplier_name (varchar(140)), supplier_delivery_note (varchar(140)), subcontracting_receipt (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), company (varchar(140)), apply_putaway_rule (int(1)), is_return (int(1)), return_against (varchar(140)), cost_center (varchar(140)), project (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), buying_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), set_warehouse (varchar(140)), set_from_warehouse (varchar(140)), rejected_warehouse (varchar(140)), is_subcontracted (int(1)), supplier_warehouse (varchar(140)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_withholding_net_total (decimal(21,9)), base_tax_withholding_net_total (decimal(21,9)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_taxes_and_charges_added (decimal(21,9)), base_taxes_and_charges_deducted (decimal(21,9)), base_total_taxes_and_charges (decimal(21,9)), taxes_and_charges_added (decimal(21,9)), taxes_and_charges_deducted (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (varchar(240)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), rounded_total (decimal(21,9)), in_words (varchar(240)), disable_rounded_total (int(1)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), other_charges_calculation (longtext), supplier_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (text), dispatch_address (varchar(140)), dispatch_address_display (longtext), shipping_address (varchar(140)), shipping_address_display (text), billing_address (varchar(140)), billing_address_display (text), tc_name (varchar(140)), terms (longtext), status (varchar(140)), per_billed (decimal(21,9)), per_returned (decimal(21,9)), auto_repeat (varchar(140)), letter_head (varchar(140)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(140)), transporter_name (varchar(140)), lr_no (varchar(140)), lr_date (date), instructions (text), is_internal_supplier (int(1)), represents_company (varchar(140)), inter_company_reference (varchar(140)), remarks (text), range (varchar(140)), amended_from (varchar(140)), is_old_subcontracting_flow (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPurchase Receipt Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), barcode (varchar(140)), has_item_scanned (int(1)), item_code (varchar(140)), product_bundle (varchar(140)), supplier_part_no (varchar(140)), item_name (varchar(140)), description (longtext), brand (varchar(140)), item_group (varchar(140)), image (text), received_qty (decimal(21,9)), qty (decimal(21,9)), rejected_qty (decimal(21,9)), uom (varchar(140)), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), retain_sample (int(1)), sample_quantity (int(11)), received_stock_qty (decimal(21,9)), stock_qty (decimal(21,9)), returned_qty (decimal(21,9)), price_list_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), stock_uom_rate (decimal(21,9)), is_free_item (int(1)), apply_tds (int(1)), net_rate (decimal(21,9)), net_amount (decimal(21,9)), item_tax_template (varchar(140)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), valuation_rate (decimal(21,6)), sales_incoming_rate (decimal(21,9)), item_tax_amount (decimal(21,9)), rm_supp_cost (decimal(21,9)), landed_cost_voucher_amount (decimal(21,9)), amount_difference_with_purchase_invoice (decimal(21,9)), billed_amt (decimal(21,9)), warehouse (varchar(140)), rejected_warehouse (varchar(140)), from_warehouse (varchar(140)), material_request (varchar(140)), purchase_order (varchar(140)), purchase_invoice (varchar(140)), allow_zero_valuation_rate (int(1)), return_qty_from_rejected_warehouse (int(1)), is_fixed_asset (int(1)), asset_location (varchar(140)), asset_category (varchar(140)), schedule_date (date), quality_inspection (varchar(140)), material_request_item (varchar(140)), purchase_order_item (varchar(140)), purchase_invoice_item (varchar(140)), purchase_receipt_item (varchar(140)), delivery_note_item (varchar(140)), putaway_rule (varchar(140)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), rejected_serial_and_batch_bundle (varchar(140)), serial_no (text), rejected_serial_no (text), batch_no (varchar(140)), include_exploded_items (int(1)), bom (varchar(140)), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), expense_account (varchar(140)), item_tax_rate (longtext), wip_composite_asset (varchar(140)), provisional_expense_account (varchar(140)), project (varchar(140)), cost_center (varchar(140)), page_break (int(1)), sales_order (varchar(140)), sales_order_item (varchar(140)), subcontracting_receipt_item (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Receipt Item Supplied
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), main_item_code (varchar(140)), rm_item_code (varchar(140)), item_name (varchar(140)), bom_detail_no (varchar(140)), description (longtext), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), reference_name (varchar(140)), rate (decimal(21,9)), amount (decimal(21,9)), required_qty (decimal(21,9)), consumed_qty (decimal(21,9)), current_stock (decimal(21,9)), batch_no (varchar(140)), serial_no (text), purchase_order (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Taxes and Charges
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), category (varchar(140)), add_deduct_tax (varchar(140)), charge_type (varchar(140)), row_id (varchar(140)), included_in_print_rate (int(1)), included_in_paid_amount (int(1)), account_head (varchar(140)), description (text), is_tax_withholding_account (int(1)), rate (decimal(21,9)), cost_center (varchar(140)), project (varchar(140)), account_currency (varchar(140)), tax_amount (decimal(21,9)), tax_amount_after_discount_amount (decimal(21,9)), total (decimal(21,9)), base_tax_amount (decimal(21,9)), base_total (decimal(21,9)), base_tax_amount_after_discount_amount (decimal(21,9)), item_wise_tax_detail (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabPurchase Taxes and Charges Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), is_default (int(1)), disabled (int(1)), company (varchar(140)), tax_category (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPurpose of Travel
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), purpose_of_travel (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPut Back Registry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_no (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), document_owner (varchar(140)), owner_full_name (varchar(140)), owner_email (varchar(140)), put_back_by (varchar(140)), session_user (varchar(140)), put_back_by_roles (text), from_state (varchar(140)), to_state (varchar(140)), put_back_on (datetime(6)), reason (text), is_read (int(1)), read_on (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPutaway Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disable (int(1)), item_code (varchar(140)), item_name (varchar(140)), warehouse (varchar(140)), priority (int(11)), company (varchar(140)), capacity (decimal(21,9)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_uom (varchar(140)), stock_capacity (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabPWA Notification
name (bigint(20)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), to_user (varchar(140)), from_user (varchar(140)), message (longtext), read (int(1)), reference_document_type (varchar(140)), reference_document_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabP_11 Form
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), the_purchase_committe_recommends_purchase_of_the_items_from_ms (longtext), quotation_recieved_for_purchase_of_the__items_from_ms (varchar(140)), currency (varchar(140)), total_basic_value (varchar(140)), packing_and_forwarding (varchar(140)), freight (varchar(140)), other_charges (varchar(140)), grand_total (varchar(140)), declaration (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_no (varchar(140)), app_id (varchar(140)), workflow_status (varchar(140)), attachment_if_any (text), declaration_satisfied (int(1))

## tabp_11_item_table
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_name (varchar(140)), item_make (varchar(140)), item_model (varchar(140)), item_description (text), item_quantity (varchar(140)), item_unit_price (varchar(140)), item_discount (varchar(140)), item_gst (varchar(140)), dp_total_price (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Action
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), corrective_preventive (varchar(140)), review (varchar(140)), feedback (varchar(140)), status (varchar(140)), date (date), goal (varchar(140)), procedure (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Action Resolution
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), problem (longtext), resolution (longtext), status (varchar(140)), responsible (varchar(140)), completion_by (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Feedback
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template (varchar(140)), document_type (varchar(140)), document_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Feedback Parameter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parameter (varchar(140)), rating (varchar(140)), feedback (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Feedback Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), template (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Feedback Template Parameter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parameter (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Goal
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), goal (varchar(140)), frequency (varchar(140)), procedure (varchar(140)), weekday (varchar(140)), date (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Goal Objective
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), objective (text), target (varchar(140)), uom (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Inspection
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), report_date (date), status (varchar(140)), child_row_reference (varchar(140)), inspection_type (varchar(140)), reference_type (varchar(140)), reference_name (varchar(140)), item_code (varchar(140)), item_serial_no (varchar(140)), batch_no (varchar(140)), sample_size (decimal(21,9)), item_name (varchar(140)), description (text), bom_no (varchar(140)), quality_inspection_template (varchar(140)), manual_inspection (int(1)), inspected_by (varchar(140)), verified_by (varchar(140)), remarks (text), amended_from (varchar(140)), letter_head (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Inspection Parameter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parameter (varchar(140)), parameter_group (varchar(140)), description (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Inspection Parameter Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), group_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Inspection Reading
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), specification (varchar(140)), parameter_group (varchar(140)), status (varchar(140)), value (varchar(140)), numeric (int(1)), manual_inspection (int(1)), min_value (decimal(21,9)), max_value (decimal(21,9)), formula_based_criteria (int(1)), acceptance_formula (longtext), reading_value (varchar(140)), reading_1 (varchar(140)), reading_2 (varchar(140)), reading_3 (varchar(140)), reading_4 (varchar(140)), reading_5 (varchar(140)), reading_6 (varchar(140)), reading_7 (varchar(140)), reading_8 (varchar(140)), reading_9 (varchar(140)), reading_10 (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Inspection Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), quality_inspection_template_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Meeting
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Meeting Agenda
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), agenda (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Meeting Minutes
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), document_name (varchar(140)), minute (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Procedure
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), quality_procedure_name (varchar(140)), process_owner (varchar(140)), process_owner_full_name (varchar(140)), parent_quality_procedure (varchar(140)), is_group (int(1)), rgt (int(11)), lft (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Procedure Process
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), process_description (longtext), procedure (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuality Review
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), goal (varchar(140)), date (date), procedure (varchar(140)), status (varchar(140)), additional_information (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuality Review Objective
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), objective (text), target (varchar(140)), uom (varchar(140)), status (varchar(140)), review (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuery Parameters
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), key (varchar(140)), value (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuotation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), quotation_to (varchar(140)), party_name (varchar(140)), customer_name (varchar(140)), transaction_date (date), valid_till (date), order_type (varchar(140)), company (varchar(140)), has_unit_price_items (int(1)), amended_from (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), selling_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_total_taxes_and_charges (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (varchar(240)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), rounded_total (decimal(21,9)), disable_rounded_total (int(1)), in_words (varchar(240)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), coupon_code (varchar(140)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), referral_sales_partner (varchar(140)), other_charges_calculation (longtext), customer_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (varchar(140)), shipping_address_name (varchar(140)), shipping_address (text), company_address (varchar(140)), company_address_display (text), company_contact_person (varchar(140)), payment_terms_template (varchar(140)), tc_name (varchar(140)), terms (longtext), auto_repeat (varchar(140)), letter_head (varchar(140)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(140)), order_lost_reason (text), status (varchar(140)), customer_group (varchar(140)), territory (varchar(140)), campaign (varchar(140)), source (varchar(140)), opportunity (varchar(140)), supplier_quotation (varchar(140)), enq_det (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuotation Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), customer_item_code (varchar(140)), item_name (varchar(140)), description (longtext), item_group (varchar(140)), brand (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), ordered_qty (decimal(21,9)), actual_qty (decimal(21,9)), company_total_stock (decimal(21,9)), price_list_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), net_rate (decimal(21,9)), amount (decimal(21,9)), net_amount (decimal(21,9)), item_tax_template (varchar(140)), base_rate (decimal(21,9)), base_net_rate (decimal(21,9)), base_amount (decimal(21,9)), base_net_amount (decimal(21,9)), pricing_rules (text), stock_uom_rate (decimal(21,9)), is_free_item (int(1)), is_alternative (int(1)), has_alternative_item (int(1)), valuation_rate (decimal(21,9)), gross_profit (decimal(21,9)), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), warehouse (varchar(140)), against_blanket_order (int(1)), blanket_order (varchar(140)), blanket_order_rate (decimal(21,9)), prevdoc_doctype (varchar(140)), prevdoc_docname (varchar(140)), projected_qty (decimal(21,9)), item_tax_rate (longtext), additional_notes (text), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabQuotation Lost Reason
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), order_lost_reason (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabQuotation Lost Reason Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), lost_reason (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRate Contract
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), select_form_type (varchar(140)), email_id (varchar(140)), employee_class (varchar(140)), indentor (varchar(140)), applicant_designation (varchar(140)), applicant_department (varchar(140)), is_project_of_other_pi (varchar(140)), pi_head_mentor_user_id (varchar(140)), current_approver (varchar(140)), project_number (varchar(140)), account_head (varchar(140)), other_account_head (varchar(140)), other_pi_email (varchar(140)), name_other_pi (varchar(140)), piheadmentor_user_id_other_pi (varchar(140)), emp_class_other_pi (varchar(140)), other_pi_dept (varchar(140)), item_type (varchar(140)), principal_supplier (varchar(140)), principal_address (text), agreement_no (varchar(140)), local_supplier (varchar(140)), local_address (text), local_email (varchar(140)), certify_authorized_firm (int(1)), certify_current_prices (int(1)), certify_delivery_time (int(1)), justification (text), p4_item_type (varchar(140)), select_vendor (varchar(140)), vendor_address (text), vendor_email (varchar(140)), rate_contract_total (decimal(21,9)), rate_contract_packing (decimal(21,9)), rate_contract_grand_total (decimal(21,9)), amount_in_words (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), indent_cum_sanction_sheet_id (varchar(140)), project_no (varchar(140)), project_ref (varchar(140)), indent_type (varchar(140)), rc_other_pi (varchar(140))

## tabRate Contract Purchase Item Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_description (text), cat_no (varchar(140)), page_no (int(11)), unit_rate (decimal(21,9)), quantity (decimal(21,9)), discount_percentage (decimal(21,9)), gst_percentage (decimal(21,9)), amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRecruitment Adhoc Contractual
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), upfa_appointment_type (varchar(140)), webmail_id (varchar(140)), head (varchar(140)), upfa_project_title (longtext), upfa_project_code (varchar(140)), upfa_department (varchar(140)), upfa_project_duration (varchar(140)), upfa_funds_sanctioned (decimal(21,9)), upfa_funds_received (decimal(21,9)), upfa_interview_date (date), upfa_interview_time (time(6)), upfa_interview_venue (varchar(140)), upfa_pi_contact (varchar(140)), upfa_declaration_pi (int(1)), upfa_declaration_any (int(1)), upfa_declaration_if (int(1)), upfa_declaration_advertisement (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), mode_of_interview (varchar(140)), chairperson_webmail_id (varchar(140)), chairperson (varchar(140)), chairperson_name (varchar(140)), last_date_of_appllication (datetime(6)), walk_in (varchar(140)), workflow_state (varchar(140)), account_head (varchar(140)), send_to_director (int(1)), director_signed_pdf (text)

## tabRecruitment Advertisment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), recruitment_adhoc_contractual (varchar(140)), project_no (varchar(140)), publish (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabregularemployee_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee_id (varchar(140)), first_name (varchar(140)), middle_name (varchar(140)), last_name (varchar(140)), full_name (varchar(140)), designation (varchar(140)), department_id (varchar(140)), gender (varchar(140)), pay_scale (varchar(140)), contact_number (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabReimbursement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), self_other (varchar(140)), reimbursement_for_id (varchar(140)), reimbursement_for_department (varchar(140)), reimbursement_for_designation (varchar(140)), applicant_webmail (varchar(140)), applicant_department (varchar(140)), applicant_designation (varchar(140)), bank_name (varchar(140)), account_holder_name (varchar(140)), bank_account_number (varchar(140)), ifsc_code (varchar(140)), project_name (varchar(140)), project_number (varchar(140)), account_head (varchar(140)), other_head (varchar(140)), comment (text), dec1 (int(1)), dec2 (int(1)), dec3 (int(1)), dec4 (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), reimb_applying_for (varchar(140)), reimb_applying_for_mail (varchar(140)), reimb_applying_for_name (varchar(140)), reimb_applying_for_department (varchar(140)), reimb_applying_for_designation (varchar(140))

## tabReminder
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), remind_at (datetime(6)), description (text), reminder_doctype (varchar(140)), reminder_docname (varchar(140)), notified (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabrepair_replacement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_no (varchar(140)), project_ref (varchar(140)), rr_item_name (varchar(140)), rr_po_number (varchar(140)), rr_justification (varchar(140)), rr_dimmension_and_weight (varchar(140)), rr_is_warranty (varchar(140)), rr_vendor_address (text), rr_vendor_email (varchar(140)), rr_indentor_contact (varchar(140)), rr_proposed_carrier (varchar(140)), rr_repair_expenditure (decimal(21,9)), rr_grand_total (decimal(21,9)), rr_mode_of_payment (varchar(140)), rr_original_purchase_order (text), rr_upload_estimate (text), rr_upload_service_report (text), rr_dec_1 (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), indent_cum_sanction_sheet_id (varchar(140)), indent_type (varchar(140)), rr_other_charges (decimal(21,9))

## tabReport
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), report_name (varchar(140)), ref_doctype (varchar(140)), reference_report (varchar(140)), is_standard (varchar(140)), module (varchar(140)), report_type (varchar(140)), letter_head (varchar(140)), add_total_row (int(1)), disabled (int(1)), prepared_report (int(1)), add_translate_data (int(1)), timeout (int(11)), query (longtext), report_script (longtext), javascript (longtext), json (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabReport Column
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fieldname (varchar(140)), label (varchar(140)), fieldtype (varchar(140)), options (varchar(140)), width (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabReport Filter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), fieldtype (varchar(140)), fieldname (varchar(140)), mandatory (int(1)), wildcard_filter (int(1)), options (text), default (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRepost Accounting Ledger
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), delete_cancelled_entries (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRepost Accounting Ledger Items
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), voucher_type (varchar(140)), voucher_no (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRepost Allowed Types
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), allowed (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRepost Item Valuation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), based_on (varchar(140)), voucher_type (varchar(140)), voucher_no (varchar(140)), item_code (varchar(140)), warehouse (varchar(140)), posting_date (date), posting_time (time(6)), status (varchar(140)), company (varchar(140)), allow_negative_stock (int(1)), via_landed_cost_voucher (int(1)), allow_zero_rate (int(1)), recreate_stock_ledgers (int(1)), amended_from (varchar(140)), error_log (longtext), reposting_data_file (text), items_to_be_repost (longtext), distinct_item_and_warehouse (longtext), total_reposting_count (int(11)), current_index (int(11)), gl_reposting_index (int(11)), affected_transactions (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRepost Payment Ledger
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), posting_date (date), voucher_type (varchar(140)), add_manually (int(1)), repost_status (varchar(140)), repost_error_log (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRepost Payment Ledger Items
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), voucher_type (varchar(140)), voucher_no (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRequest for Quotation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), billing_address (varchar(140)), billing_address_display (text), vendor (varchar(140)), transaction_date (date), schedule_date (date), status (varchar(140)), has_unit_price_items (int(1)), amended_from (varchar(140)), email_template (varchar(140)), send_attached_files (int(1)), send_document_print (int(1)), subject (varchar(140)), use_html (int(1)), message_for_supplier (longtext), mfs_html (longtext), incoterm (varchar(140)), named_place (varchar(140)), tc_name (varchar(140)), terms (longtext), select_print_heading (varchar(140)), letter_head (varchar(140)), opportunity (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRequest for Quotation Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), supplier_part_no (varchar(140)), item_name (varchar(140)), schedule_date (date), description (longtext), item_group (varchar(140)), brand (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), warehouse (varchar(140)), material_request (varchar(140)), material_request_item (varchar(140)), project_name (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRequest for Quotation Supplier
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), supplier (varchar(140)), contact (varchar(140)), quote_status (varchar(140)), supplier_name (varchar(140)), email_id (varchar(140)), send_email (int(1)), email_sent (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabResearch Consultancy Deposit Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_title (varchar(140)), principal_investigator (varchar(140)), client (varchar(140)), funding_agency (varchar(140)), gstin_of_funding_agency (varchar(140)), fund_received_ref (varchar(140)), workflow_state (varchar(140)), ecs_ac_no (varchar(140)), bank (varchar(140)), amount_inclusive_gst_capital (decimal(21,9)), cgst_9 (decimal(21,9)), sgst_9 (decimal(21,9)), project_balance_after_gst (decimal(21,9)), overhead_amount (decimal(21,9)), idf_amount (varchar(140)), dpf_cle_amount (varchar(140)), staff_welfare_amount (varchar(140)), student_welfare_amount (varchar(140)), project_number (varchar(140)), prj_amount (decimal(21,9)), total_gst (decimal(21,9)), total_budget (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), overhead_source_head (varchar(140)), gst_source_head (varchar(140)), igst_18_on_consultancy_fee (decimal(21,9))

## tabResearch Deposit Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), principal_investigator (varchar(140)), project_title (varchar(140)), funding_agency (varchar(140)), deposit_date (date), workflow_state (varchar(140)), fund_received_ref (varchar(140)), total_amount (decimal(21,9)), overhead_amount (decimal(21,9)), ecs_scheme_no (varchar(140)), bank_name (varchar(140)), account_number (varchar(140)), idf_percentage (decimal(21,9)), idf_amount (decimal(21,9)), staff_welfare_fund_percent (decimal(21,9)), staff_welfare_amount (decimal(21,9)), student_welfare_fund_percent (decimal(21,9)), student_welfare_fund (varchar(140)), project_no (varchar(140)), project_account_balance (decimal(21,9)), grand_total (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), overhead_source_head (varchar(140))

## tabRetention Bonus
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), company (varchar(140)), date_of_joining (varchar(140)), salary_component (varchar(140)), bonus_amount (decimal(21,9)), bonus_payment_date (date), currency (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabReview Level
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), level_name (varchar(140)), role (varchar(140)), review_points (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRole
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), role_name (varchar(140)), home_page (varchar(140)), restrict_to_domain (varchar(140)), disabled (int(1)), is_custom (int(1)), desk_access (int(1)), two_factor_auth (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRole Delegation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), delegator (varchar(140)), delegate (varchar(140)), from_datetime (datetime(6)), to_datetime (datetime(6)), reason (text), status (varchar(140)), revoked_by (varchar(140)), revoked_at (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRole Delegation Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), event (varchar(140)), actual_user (varchar(140)), delegator (varchar(140)), delegated_roles (text), delegation (varchar(140)), endpoint (varchar(140)), ref_doctype (varchar(140)), ref_name (varchar(140)), workflow_action (varchar(140)), result (varchar(140)), message (text), ip_address (varchar(140)), superseded (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRole Delegation Role
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), role (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabRole Profile
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), role_profile (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRoute History
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), route (varchar(140)), user (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabRouting
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), routing_name (varchar(140)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSalary Component
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), salary_component (varchar(140)), salary_component_abbr (varchar(140)), type (varchar(140)), description (text), depends_on_payment_days (int(1)), is_tax_applicable (int(1)), deduct_full_tax_on_selected_payroll_date (int(1)), variable_based_on_taxable_salary (int(1)), is_income_tax_component (int(1)), exempted_from_income_tax (int(1)), round_to_the_nearest_integer (int(1)), statistical_component (int(1)), do_not_include_in_total (int(1)), do_not_include_in_accounts (int(1)), remove_if_zero_valued (int(1)), disabled (int(1)), condition (longtext), amount (decimal(21,9)), amount_based_on_formula (int(1)), formula (longtext), is_flexible_benefit (int(1)), max_benefit_amount (decimal(21,9)), pay_against_benefit_claim (int(1)), only_tax_impact (int(1)), create_separate_payment_entry_against_benefit_claim (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), component_type (varchar(140))

## tabSalary Component Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSalary Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), salary_component (varchar(140)), abbr (varchar(140)), amount (decimal(21,9)), year_to_date (decimal(21,9)), additional_salary (varchar(140)), is_recurring_additional_salary (int(1)), statistical_component (int(1)), depends_on_payment_days (int(1)), exempted_from_income_tax (int(1)), is_tax_applicable (int(1)), is_flexible_benefit (int(1)), variable_based_on_taxable_salary (int(1)), do_not_include_in_total (int(1)), do_not_include_in_accounts (int(1)), deduct_full_tax_on_selected_payroll_date (int(1)), condition (longtext), amount_based_on_formula (int(1)), formula (longtext), default_amount (decimal(21,9)), additional_amount (decimal(21,9)), tax_on_flexible_benefit (decimal(21,9)), tax_on_additional_salary (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSalary Draft
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), salary_year_month (varchar(140)), draft_data (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text), research_draft_data (longtext), consultancy_draft_data (longtext)

## tabSalary Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), company (varchar(140)), department (varchar(140)), designation (varchar(140)), branch (varchar(140)), posting_date (date), letter_head (varchar(140)), status (varchar(140)), salary_withholding (varchar(140)), salary_withholding_cycle (varchar(140)), currency (varchar(140)), exchange_rate (decimal(21,9)), payroll_frequency (varchar(140)), start_date (date), end_date (date), salary_structure (varchar(140)), payroll_entry (varchar(140)), mode_of_payment (varchar(140)), salary_slip_based_on_timesheet (int(1)), deduct_tax_for_unclaimed_employee_benefits (int(1)), deduct_tax_for_unsubmitted_tax_exemption_proof (int(1)), total_working_days (decimal(21,9)), unmarked_days (decimal(21,9)), leave_without_pay (decimal(21,9)), absent_days (decimal(21,9)), payment_days (decimal(21,9)), total_working_hours (decimal(21,9)), hour_rate (decimal(21,9)), base_hour_rate (decimal(21,9)), gross_pay (decimal(21,9)), base_gross_pay (decimal(21,9)), gross_year_to_date (decimal(21,9)), base_gross_year_to_date (decimal(21,9)), total_deduction (decimal(21,9)), base_total_deduction (decimal(21,9)), net_pay (decimal(21,9)), base_net_pay (decimal(21,9)), rounded_total (decimal(21,9)), base_rounded_total (decimal(21,9)), year_to_date (decimal(21,9)), base_year_to_date (decimal(21,9)), month_to_date (decimal(21,9)), base_month_to_date (decimal(21,9)), total_in_words (varchar(240)), base_total_in_words (varchar(240)), ctc (decimal(21,9)), income_from_other_sources (decimal(21,9)), total_earnings (decimal(21,9)), non_taxable_earnings (decimal(21,9)), standard_tax_exemption_amount (decimal(21,9)), tax_exemption_declaration (decimal(21,9)), deductions_before_tax_calculation (decimal(21,9)), annual_taxable_amount (decimal(21,9)), income_tax_deducted_till_date (decimal(21,9)), current_month_income_tax (decimal(21,9)), future_income_tax_deductions (decimal(21,9)), total_income_tax (decimal(21,9)), journal_entry (varchar(140)), amended_from (varchar(140)), bank_name (varchar(140)), bank_account_no (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSalary Slip Leave
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), leave_type (varchar(140)), total_allocated_leaves (decimal(21,9)), expired_leaves (decimal(21,9)), used_leaves (decimal(21,9)), pending_leaves (decimal(21,9)), available_leaves (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSalary Slip Loan
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), loan (varchar(140)), loan_product (varchar(140)), loan_account (varchar(140)), interest_income_account (varchar(140)), principal_amount (decimal(21,9)), interest_amount (decimal(21,9)), total_payment (decimal(21,9)), loan_repayment_entry (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSalary Slip Timesheet
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), time_sheet (varchar(140)), working_hours (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSalary Staging
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), year_month (varchar(140)), salary_record (longtext)

## tabSalary Structure
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), letter_head (varchar(140)), is_active (varchar(140)), is_default (varchar(140)), currency (varchar(140)), amended_from (varchar(140)), leave_encashment_amount_per_day (decimal(21,9)), max_benefits (decimal(21,9)), salary_slip_based_on_timesheet (int(1)), payroll_frequency (varchar(140)), salary_component (varchar(140)), hour_rate (decimal(21,9)), total_earning (decimal(21,9)), total_deduction (decimal(21,9)), net_pay (decimal(21,9)), mode_of_payment (varchar(140)), payment_account (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSalary Structure Assignment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), designation (varchar(140)), grade (varchar(140)), salary_structure (varchar(140)), from_date (date), income_tax_slab (varchar(140)), company (varchar(140)), payroll_payable_account (varchar(140)), currency (varchar(140)), base (decimal(21,9)), variable (decimal(21,9)), amended_from (varchar(140)), leave_encashment_amount_per_day (decimal(21,9)), taxable_earnings_till_date (decimal(21,9)), tax_deducted_till_date (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSalary Withholding
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), company (varchar(140)), posting_date (date), payroll_frequency (varchar(140)), number_of_withholding_cycles (int(11)), status (varchar(140)), from_date (date), to_date (date), date_of_joining (date), relieving_date (date), reason_for_withholding_salary (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSalary Withholding Cycle
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_date (date), to_date (date), is_salary_released (int(1)), journal_entry (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSales Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), customer (varchar(140)), customer_name (text), tax_id (varchar(140)), company (varchar(140)), company_tax_id (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), due_date (date), is_pos (int(1)), pos_profile (varchar(140)), is_consolidated (int(1)), is_return (int(1)), return_against (varchar(140)), update_outstanding_for_self (int(1)), update_billed_amount_in_sales_order (int(1)), update_billed_amount_in_delivery_note (int(1)), is_debit_note (int(1)), amended_from (varchar(140)), cost_center (varchar(140)), project (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), selling_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), update_stock (int(1)), set_warehouse (varchar(140)), set_target_warehouse (varchar(140)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_total_taxes_and_charges (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (text), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), use_company_roundoff_cost_center (int(1)), rounded_total (decimal(21,9)), in_words (text), total_advance (decimal(21,9)), outstanding_amount (decimal(21,9)), disable_rounded_total (int(1)), apply_discount_on (varchar(15)), base_discount_amount (decimal(21,9)), is_cash_or_non_trade_discount (int(1)), additional_discount_account (varchar(140)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), other_charges_calculation (longtext), total_billing_hours (decimal(21,9)), total_billing_amount (decimal(21,9)), cash_bank_account (varchar(140)), base_paid_amount (decimal(21,9)), paid_amount (decimal(21,9)), base_change_amount (decimal(21,9)), change_amount (decimal(21,9)), account_for_change_amount (varchar(140)), allocate_advances_automatically (int(1)), only_include_allocated_payments (int(1)), write_off_amount (decimal(21,9)), base_write_off_amount (decimal(21,9)), write_off_outstanding_amount_automatically (int(1)), write_off_account (varchar(140)), write_off_cost_center (varchar(140)), redeem_loyalty_points (int(1)), loyalty_points (int(11)), loyalty_amount (decimal(21,9)), loyalty_program (varchar(140)), loyalty_redemption_account (varchar(140)), loyalty_redemption_cost_center (varchar(140)), customer_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (varchar(140)), territory (varchar(140)), shipping_address_name (varchar(140)), shipping_address (text), dispatch_address_name (varchar(140)), dispatch_address (text), company_address (varchar(140)), company_address_display (text), company_contact_person (varchar(140)), ignore_default_payment_terms_template (int(1)), payment_terms_template (varchar(140)), tc_name (varchar(140)), terms (longtext), po_no (varchar(140)), po_date (date), debit_to (varchar(140)), party_account_currency (varchar(140)), is_opening (varchar(4)), unrealized_profit_loss_account (varchar(140)), against_income_account (text), sales_partner (varchar(140)), amount_eligible_for_commission (decimal(21,9)), commission_rate (decimal(21,9)), total_commission (decimal(21,9)), letter_head (varchar(140)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(6)), subscription (varchar(140)), from_date (date), auto_repeat (varchar(140)), to_date (date), status (varchar(30)), inter_company_invoice_reference (varchar(140)), campaign (varchar(140)), represents_company (varchar(140)), source (varchar(140)), customer_group (varchar(140)), is_internal_customer (int(1)), is_discounted (int(1)), remarks (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabSales Invoice Advance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), reference_type (varchar(140)), reference_name (varchar(140)), remarks (text), reference_row (varchar(140)), advance_amount (decimal(21,9)), allocated_amount (decimal(21,9)), exchange_gain_loss (decimal(21,9)), ref_exchange_rate (decimal(21,9)), difference_posting_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSales Invoice Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), barcode (varchar(140)), has_item_scanned (int(1)), item_code (varchar(140)), item_name (varchar(140)), customer_item_code (varchar(140)), description (longtext), item_group (varchar(140)), brand (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), price_list_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), item_tax_template (varchar(140)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), stock_uom_rate (decimal(21,9)), is_free_item (int(1)), grant_commission (int(1)), net_rate (decimal(21,9)), net_amount (decimal(21,9)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), delivered_by_supplier (int(1)), income_account (varchar(140)), is_fixed_asset (int(1)), asset (varchar(140)), finance_book (varchar(140)), expense_account (varchar(140)), discount_account (varchar(140)), deferred_revenue_account (varchar(140)), service_stop_date (date), enable_deferred_revenue (int(1)), service_start_date (date), service_end_date (date), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), warehouse (varchar(140)), target_warehouse (varchar(140)), quality_inspection (varchar(140)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), allow_zero_valuation_rate (int(1)), incoming_rate (decimal(21,9)), item_tax_rate (text), actual_batch_qty (decimal(21,9)), serial_no (text), batch_no (varchar(140)), actual_qty (decimal(21,9)), company_total_stock (decimal(21,9)), sales_order (varchar(140)), so_detail (varchar(140)), sales_invoice_item (varchar(140)), delivery_note (varchar(140)), dn_detail (varchar(140)), delivered_qty (decimal(21,9)), pos_invoice (varchar(140)), pos_invoice_item (varchar(140)), purchase_order (varchar(140)), purchase_order_item (varchar(140)), cost_center (varchar(140)), project (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSales Invoice Payment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), default (int(1)), mode_of_payment (varchar(140)), amount (decimal(21,9)), reference_no (varchar(140)), account (varchar(140)), type (varchar(140)), base_amount (decimal(21,9)), clearance_date (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSales Invoice Timesheet
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), activity_type (varchar(140)), description (text), from_time (datetime(6)), to_time (datetime(6)), billing_hours (decimal(21,9)), billing_amount (decimal(21,9)), time_sheet (varchar(140)), timesheet_detail (varchar(140)), project_name (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSales Order
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), customer (varchar(140)), customer_name (varchar(140)), tax_id (varchar(140)), order_type (varchar(140)), transaction_date (date), delivery_date (date), po_no (varchar(140)), po_date (date), company (varchar(140)), skip_delivery_note (int(1)), has_unit_price_items (int(1)), amended_from (varchar(140)), cost_center (varchar(140)), project (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), selling_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), scan_barcode (varchar(140)), set_warehouse (varchar(140)), reserve_stock (int(1)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_total_taxes_and_charges (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (varchar(240)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), rounded_total (decimal(21,9)), in_words (varchar(240)), advance_paid (decimal(21,9)), disable_rounded_total (int(1)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), coupon_code (varchar(140)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), other_charges_calculation (longtext), customer_address (varchar(140)), address_display (text), customer_group (varchar(140)), territory (varchar(140)), contact_person (varchar(140)), contact_display (text), contact_phone (varchar(140)), contact_mobile (text), contact_email (varchar(140)), shipping_address_name (varchar(140)), shipping_address (text), dispatch_address_name (varchar(140)), dispatch_address (text), company_address (varchar(140)), company_address_display (text), company_contact_person (varchar(140)), payment_terms_template (varchar(140)), tc_name (varchar(140)), terms (longtext), status (varchar(140)), delivery_status (varchar(140)), per_delivered (decimal(21,9)), per_billed (decimal(21,9)), per_picked (decimal(21,9)), billing_status (varchar(140)), sales_partner (varchar(140)), amount_eligible_for_commission (decimal(21,9)), commission_rate (decimal(21,9)), total_commission (decimal(21,9)), loyalty_points (int(11)), loyalty_amount (decimal(21,9)), from_date (date), to_date (date), auto_repeat (varchar(140)), letter_head (varchar(140)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(140)), is_internal_customer (int(1)), represents_company (varchar(140)), source (varchar(140)), inter_company_order_reference (varchar(140)), campaign (varchar(140)), party_account_currency (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text), ignore_default_payment_terms_template (int(1))

## tabSales Order Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), customer_item_code (varchar(140)), ensure_delivery_based_on_produced_serial_no (int(1)), is_stock_item (int(1)), reserve_stock (int(1)), delivery_date (date), item_name (varchar(140)), description (longtext), item_group (varchar(140)), brand (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), stock_reserved_qty (decimal(21,9)), price_list_rate (decimal(21,9)), base_price_list_rate (decimal(21,9)), margin_type (varchar(140)), margin_rate_or_amount (decimal(21,9)), rate_with_margin (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_rate_with_margin (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), item_tax_template (varchar(140)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), stock_uom_rate (decimal(21,9)), is_free_item (int(1)), grant_commission (int(1)), net_rate (decimal(21,9)), net_amount (decimal(21,9)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), billed_amt (decimal(21,9)), valuation_rate (decimal(21,9)), gross_profit (decimal(21,9)), delivered_by_supplier (int(1)), supplier (varchar(140)), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), warehouse (varchar(140)), target_warehouse (varchar(140)), prevdoc_docname (varchar(140)), quotation_item (varchar(140)), against_blanket_order (int(1)), blanket_order (varchar(140)), blanket_order_rate (decimal(21,9)), actual_qty (decimal(21,9)), company_total_stock (decimal(21,9)), bom_no (varchar(140)), projected_qty (decimal(21,9)), ordered_qty (decimal(21,9)), planned_qty (decimal(21,9)), production_plan_qty (decimal(21,9)), work_order_qty (decimal(21,9)), delivered_qty (decimal(21,9)), produced_qty (decimal(21,9)), returned_qty (decimal(21,9)), picked_qty (decimal(21,9)), additional_notes (text), page_break (int(1)), item_tax_rate (longtext), transaction_date (date), material_request (varchar(140)), purchase_order (varchar(140)), material_request_item (varchar(140)), purchase_order_item (varchar(140)), cost_center (varchar(140)), project (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), requested_qty (decimal(21,9)), subcontracted_qty (decimal(21,9)), fg_item (varchar(140)), fg_item_qty (decimal(21,9))

## tabSales Partner
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), partner_name (varchar(140)), partner_type (varchar(140)), territory (varchar(140)), commission_rate (decimal(21,9)), show_in_website (int(1)), referral_code (varchar(64)), route (varchar(140)), logo (text), partner_website (varchar(140)), introduction (text), description (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSales Partner Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_partner (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSales Partner Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_partner_type (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSales Person
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_person_name (varchar(140)), parent_sales_person (varchar(140)), commission_rate (varchar(140)), is_group (int(1)), enabled (int(1)), employee (varchar(140)), department (varchar(140)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSales Stage
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), stage_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSales Taxes and Charges
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), charge_type (varchar(140)), row_id (varchar(140)), account_head (varchar(140)), description (text), included_in_print_rate (int(1)), included_in_paid_amount (int(1)), cost_center (varchar(140)), project (varchar(140)), rate (decimal(21,9)), account_currency (varchar(140)), tax_amount (decimal(21,9)), total (decimal(21,9)), tax_amount_after_discount_amount (decimal(21,9)), base_tax_amount (decimal(21,9)), base_total (decimal(21,9)), base_tax_amount_after_discount_amount (decimal(21,9)), item_wise_tax_detail (longtext), dont_recompute_tax (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSales Taxes and Charges Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), is_default (int(1)), disabled (int(1)), company (varchar(140)), tax_category (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSales Team
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sales_person (varchar(140)), contact_no (varchar(140)), allocated_percentage (decimal(21,9)), allocated_amount (decimal(21,9)), commission_rate (varchar(140)), incentives (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSalutation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), salutation (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabsanction_sheet
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), ss_file_number (varchar(140)), ss_applicant_name (varchar(140)), ss_year_period_of_sanction (varchar(140)), ss_department_for_purchase (varchar(140)), ss_account_head (varchar(140)), ss_funding_agency (varchar(140)), ss_funds_allocated (varchar(140)), ss_balance_available (varchar(140)), ss_actual_expenditure (varchar(140)), ss_name_of_firms (text), ss_total_es_basic_value (varchar(140)), ss_pack_forward (varchar(140)), ss_freight (varchar(140)), ss_other_charges (varchar(140)), ss_grand_total (varchar(140)), ss_other_charges_from (varchar(140)), small_text_adcz (text), ss_warranty (text), ss_delivery (text), ss_payment (text), additional_terms_and_conditions_if_any (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_no (varchar(140)), app_id (varchar(140)), p11_no (varchar(140)), file_path (varchar(140)), check_the_below_declaration (int(1))

## tabsanction_sheet_details_of_purchase
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabScheduled Job Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), scheduled_job_type (varchar(140)), details (longtext), debug_log (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabScheduled Job Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), stopped (int(1)), method (varchar(140)), server_script (varchar(140)), scheduler_event (varchar(140)), frequency (varchar(140)), cron_format (varchar(140)), create_log (int(1)), last_execution (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabScheduler Event
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), scheduled_against (varchar(140)), method (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSCL Transaction Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), transaction_date (date), transaction_type (varchar(140)), days (int(11)), reference_doctype (varchar(140)), reference_name (varchar(140)), remarks (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSelection Candidate Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), candidate_id (int(11)), interview_id (varchar(140)), application_id (int(11)), post_id (varchar(140)), selection_status (varchar(140)), wl_number (varchar(140)), candidate_name (varchar(140)), candidate_surname (varchar(140)), father_name (varchar(140)), gender (varchar(140)), marital_status (varchar(140)), date_of_birth (varchar(140)), citizenship (varchar(140)), phone_num (varchar(140)), email (varchar(140)), permanent_address (text), correspondence_address (text), educational_details_id (varchar(140)), employment_details_id (varchar(140)), basic_pay_recommended_by_committee (varchar(140)), increment_by_committee (varchar(140)), duration_of_appointment_by_committee (varchar(140)), hra_required_by_committee (varchar(140)), hra_amount_by_committee (varchar(140)), medical_amount_by_committee (varchar(140)), total_amount_by_committee (varchar(140)), justification_by_committee (text), appointment_order_number (varchar(140)), medical_report_number (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), scr_id (varchar(140)), joining_report_number (varchar(140))

## tabSelection Committee Report
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), interview_id (varchar(140)), recruitment_type (varchar(140)), project_name (longtext), project_number (varchar(140)), department (varchar(140)), principal_investigator (varchar(140)), sponsoring_agency (varchar(140)), date_of_interview (date), total_posts (int(11)), candidates_json (longtext), committee_members_json (longtext), attendance_report (text), chk_original_attendance (int(1)), chk_printout_scr (int(1)), chk_photocopy_docs (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), upfa_department (varchar(140)), candidates (longtext), committee_members (longtext), workflow_state (varchar(140)), send_to_director (int(1)), director_signed_pdf (text)

## tabSerial and Batch Bundle
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), item_name (varchar(140)), has_serial_no (int(1)), has_batch_no (int(1)), item_code (varchar(140)), warehouse (varchar(140)), type_of_transaction (varchar(140)), total_qty (decimal(21,9)), item_group (varchar(140)), avg_rate (decimal(21,9)), total_amount (decimal(21,9)), voucher_type (varchar(140)), voucher_no (varchar(140)), voucher_detail_no (varchar(140)), posting_date (date), posting_time (time(6)), returned_against (varchar(140)), is_cancelled (int(1)), is_rejected (int(1)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSerial and Batch Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), serial_no (varchar(140)), batch_no (varchar(140)), qty (decimal(21,9)), warehouse (varchar(140)), delivered_qty (decimal(21,9)), incoming_rate (decimal(21,9)), outgoing_rate (decimal(21,9)), stock_value_difference (decimal(21,9)), is_outward (int(1)), stock_queue (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSerial No
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), serial_no (varchar(140)), item_code (varchar(140)), batch_no (varchar(140)), warehouse (varchar(140)), purchase_rate (decimal(21,9)), customer (varchar(140)), status (varchar(140)), item_name (varchar(140)), description (text), item_group (varchar(140)), brand (varchar(140)), asset (varchar(140)), asset_status (varchar(140)), location (varchar(140)), employee (varchar(140)), warranty_expiry_date (date), amc_expiry_date (date), maintenance_status (varchar(140)), warranty_period (int(11)), company (varchar(140)), work_order (varchar(140)), purchase_document_no (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSeries
name (varchar(100)), current (int(10))

## tabServer Script
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), script_type (varchar(140)), reference_doctype (varchar(140)), event_frequency (varchar(140)), cron_format (varchar(140)), doctype_event (varchar(140)), api_method (varchar(140)), allow_guest (int(1)), module (varchar(140)), disabled (int(1)), script (longtext), enable_rate_limit (int(1)), rate_limit_count (int(11)), rate_limit_seconds (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabService Day
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workday (varchar(140)), start_time (time(6)), end_time (time(6)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabService Level Agreement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), default_priority (varchar(140)), service_level (varchar(140)), enabled (int(1)), default_service_level_agreement (int(1)), entity_type (varchar(140)), entity (varchar(140)), condition (longtext), start_date (date), end_date (date), apply_sla_for_resolution (int(1)), holiday_list (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabService Level Priority
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), default_priority (int(1)), priority (varchar(140)), response_time (decimal(21,9)), resolution_time (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSession Default
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ref_doctype (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSessions
(columns omitted)

## tabSettlement Accounts
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account_head (varchar(140)), amount (decimal(21,9)), particulars (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabShare Balance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), share_type (varchar(140)), from_no (int(11)), rate (decimal(21,9)), no_of_shares (int(11)), to_no (int(11)), amount (decimal(21,9)), is_company (int(1)), current_state (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabShare Transfer
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), transfer_type (varchar(140)), date (date), from_shareholder (varchar(140)), from_folio_no (varchar(140)), to_shareholder (varchar(140)), to_folio_no (varchar(140)), equity_or_liability_account (varchar(140)), asset_account (varchar(140)), share_type (varchar(140)), from_no (int(11)), rate (decimal(21,9)), no_of_shares (int(11)), to_no (int(11)), amount (decimal(21,9)), company (varchar(140)), remarks (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShare Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), description (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShareholder
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), folio_no (varchar(140)), company (varchar(140)), is_company (int(1)), contact_list (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShift Assignment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), company (varchar(140)), department (varchar(140)), shift_type (varchar(140)), shift_location (varchar(140)), status (varchar(140)), start_date (date), end_date (date), shift_request (varchar(140)), shift_schedule_assignment (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShift Location
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), location_name (varchar(140)), checkin_radius (int(11)), latitude (decimal(21,9)), longitude (decimal(21,9)), geolocation (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShift Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), shift_type (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), status (varchar(140)), company (varchar(140)), approver (varchar(140)), from_date (date), to_date (date), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShift Schedule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), shift_type (varchar(140)), frequency (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShift Schedule Assignment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), company (varchar(140)), shift_schedule (varchar(140)), shift_location (varchar(140)), shift_status (varchar(140)), enabled (int(1)), create_shifts_after (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShift Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), start_time (time(6)), end_time (time(6)), holiday_list (varchar(140)), color (varchar(140)), enable_auto_attendance (int(1)), determine_check_in_and_check_out (varchar(140)), working_hours_calculation_based_on (varchar(140)), begin_check_in_before_shift_start_time (int(11)), allow_check_out_after_shift_end_time (int(11)), mark_auto_attendance_on_holidays (int(1)), working_hours_threshold_for_half_day (decimal(21,2)), working_hours_threshold_for_absent (decimal(21,2)), process_attendance_after (date), last_sync_of_checkin (datetime(6)), auto_update_last_sync (int(1)), enable_late_entry_marking (int(1)), late_entry_grace_period (int(11)), enable_early_exit_marking (int(1)), early_exit_grace_period (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShipment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), pickup_from_type (varchar(140)), pickup_company (varchar(140)), pickup_customer (varchar(140)), pickup_supplier (varchar(140)), pickup (varchar(140)), pickup_address_name (varchar(140)), pickup_address (text), pickup_contact_person (varchar(140)), pickup_contact_name (varchar(140)), pickup_contact_email (varchar(140)), pickup_contact (text), delivery_to_type (varchar(140)), delivery_company (varchar(140)), delivery_customer (varchar(140)), delivery_supplier (varchar(140)), delivery_to (varchar(140)), delivery_address_name (varchar(140)), delivery_address (text), delivery_contact_name (varchar(140)), delivery_contact_email (varchar(140)), delivery_contact (text), parcel_template (varchar(140)), total_weight (decimal(21,9)), pallets (varchar(140)), value_of_goods (decimal(21,2)), pickup_date (date), pickup_from (time(6)), pickup_to (time(6)), shipment_type (varchar(140)), pickup_type (varchar(140)), incoterm (varchar(140)), description_of_content (text), service_provider (varchar(140)), shipment_id (varchar(140)), shipment_amount (decimal(21,2)), status (varchar(140)), tracking_url (text), carrier (varchar(140)), carrier_service (varchar(140)), awb_number (varchar(140)), tracking_status (varchar(140)), tracking_status_info (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShipment Delivery Note
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), delivery_note (varchar(140)), grand_total (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabShipment Parcel
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), length (decimal(21,9)), width (decimal(21,9)), height (decimal(21,9)), weight (decimal(21,9)), count (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabShipment Parcel Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parcel_template_name (varchar(140)), length (decimal(21,9)), width (decimal(21,9)), height (decimal(21,9)), weight (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShipping Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), disabled (int(1)), shipping_rule_type (varchar(140)), company (varchar(140)), account (varchar(140)), cost_center (varchar(140)), project (varchar(140)), calculate_based_on (varchar(140)), shipping_amount (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabShipping Rule Condition
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_value (decimal(21,9)), to_value (decimal(21,9)), shipping_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabShipping Rule Country
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), country (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSidebar Tab Role
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), role (varchar(140))

## tabSingles
doctype (varchar(255)), field (varchar(255)), value (longtext)

## tabSkill
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), skill_name (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSkill Assessment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), skill (varchar(140)), rating (decimal(3,2)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSLA Fulfilled On Status
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSlack Webhook URL
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), webhook_name (varchar(140)), webhook_url (varchar(140)), show_document_link (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSMS Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), sender_name (varchar(140)), sent_on (date), message (text), no_of_requested_sms (int(11)), requested_numbers (longtext), no_of_sent_sms (int(11)), sent_to (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSMS Parameter
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parameter (varchar(140)), value (varchar(255)), header (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSocial Link Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), social_link_type (varchar(140)), color (varchar(140)), background_color (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSocial Login Key
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enable_social_login (int(1)), social_login_provider (varchar(140)), client_id (varchar(140)), provider_name (varchar(140)), client_secret (text), icon (varchar(140)), base_url (varchar(140)), sign_ups (varchar(140)), authorize_url (varchar(140)), access_token_url (varchar(140)), redirect_url (varchar(140)), api_endpoint (varchar(140)), custom_base_url (int(1)), api_endpoint_args (longtext), auth_url_data (longtext), user_id_property (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSouth Africa VAT Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSouth Africa VAT Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabspecial_leave_balance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee_id (varchar(140)), total_leave_balance (date), utilized_balance (int(11)), available_balance (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), employee (varchar(140)), year (int(11)), total_credited (int(11)), last_credit_date (date)

## tabStaff Activity Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), timestamp (datetime(6)), doctype_name (varchar(140)), document_name (varchar(140)), form_category (varchar(140)), from_state (varchar(140)), to_state (varchar(140)), action (varchar(140)), time_in_queue (decimal(21,9)), project_no (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabStaffing Plan
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), department (varchar(140)), from_date (date), to_date (date), total_estimated_budget (decimal(21,9)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabStaffing Plan Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), designation (varchar(140)), vacancies (int(11)), estimated_cost_per_position (decimal(21,9)), total_estimated_cost (decimal(21,9)), current_count (int(11)), current_openings (int(11)), number_of_positions (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabstanderdized_purchase
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_no (varchar(140)), project_ref (varchar(140)), sp_manufacturer_name (varchar(140)), sp_reasons_not_accept (text), sp_total_basic_value (varchar(140)), sp_pack_and_frwd (varchar(140)), sp_freight (varchar(140)), sp_other_charges (varchar(140)), sp_grand_total (varchar(140)), sp_mode_of_payment (varchar(140)), sp_delivery_period (varchar(140)), sp_warranty (varchar(140)), sp_supplier_name_address (varchar(140)), sp_supplier_email (varchar(140)), sp_contact_number (varchar(140)), were_the_above_items_sanctioned_by_the_funding_agency (varchar(140)), sp_original_puchase_order (text), attach_ykvy (text), sp_dec_1 (int(1)), sp_dec_2 (int(1)), sp_dec_3 (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), indent_cum_sanction_sheet_id (varchar(140)), indent_type (varchar(140)), workflow_state (varchar(140))

## tabStock Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), stock_entry_type (varchar(140)), outgoing_stock_entry (varchar(140)), purpose (varchar(140)), add_to_transit (int(1)), work_order (varchar(140)), purchase_order (varchar(140)), subcontracting_order (varchar(140)), delivery_note_no (varchar(140)), sales_invoice_no (varchar(140)), pick_list (varchar(140)), purchase_receipt_no (varchar(140)), asset_repair (varchar(140)), company (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), inspection_required (int(1)), apply_putaway_rule (int(1)), from_bom (int(1)), use_multi_level_bom (int(1)), bom_no (varchar(140)), fg_completed_qty (decimal(21,9)), process_loss_percentage (decimal(21,9)), process_loss_qty (decimal(21,9)), from_warehouse (varchar(140)), source_warehouse_address (varchar(140)), source_address_display (text), to_warehouse (varchar(140)), target_warehouse_address (varchar(140)), target_address_display (text), scan_barcode (varchar(140)), total_outgoing_value (decimal(21,9)), total_incoming_value (decimal(21,9)), value_difference (decimal(21,9)), total_additional_costs (decimal(21,9)), supplier (varchar(140)), supplier_name (varchar(140)), supplier_address (varchar(140)), address_display (text), project (varchar(140)), select_print_heading (varchar(140)), letter_head (varchar(140)), is_opening (varchar(140)), remarks (text), per_transferred (decimal(21,9)), total_amount (decimal(21,9)), job_card (varchar(140)), amended_from (varchar(140)), credit_note (varchar(140)), is_return (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), cost_center (varchar(140))

## tabStock Entry Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), barcode (varchar(140)), has_item_scanned (int(1)), s_warehouse (varchar(140)), t_warehouse (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), is_finished_item (int(1)), is_scrap_item (int(1)), quality_inspection (varchar(140)), subcontracted_item (varchar(140)), description (longtext), item_group (varchar(140)), image (text), qty (decimal(21,9)), transfer_qty (decimal(21,9)), retain_sample (int(1)), uom (varchar(140)), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), sample_quantity (int(11)), basic_rate (decimal(21,9)), additional_cost (decimal(21,9)), valuation_rate (decimal(21,9)), allow_zero_valuation_rate (int(1)), set_basic_rate_manually (int(1)), basic_amount (decimal(21,9)), amount (decimal(21,9)), use_serial_batch_fields (int(1)), serial_and_batch_bundle (varchar(140)), serial_no (text), batch_no (varchar(140)), expense_account (varchar(140)), cost_center (varchar(140)), project (varchar(140)), actual_qty (decimal(21,9)), transferred_qty (decimal(21,9)), bom_no (varchar(140)), allow_alternative_item (int(1)), material_request (varchar(140)), material_request_item (varchar(140)), original_item (varchar(140)), against_stock_entry (varchar(140)), ste_detail (varchar(140)), po_detail (varchar(140)), sco_rm_detail (varchar(140)), putaway_rule (varchar(140)), reference_purchase_receipt (varchar(140)), job_card_item (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabStock Entry Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), purpose (varchar(140)), add_to_transit (int(1)), is_standard (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabStock Ledger Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), warehouse (varchar(140)), posting_date (date), posting_time (time(6)), posting_datetime (datetime(6)), is_adjustment_entry (int(1)), auto_created_serial_and_batch_bundle (int(1)), voucher_type (varchar(140)), voucher_no (varchar(140)), voucher_detail_no (varchar(140)), serial_and_batch_bundle (varchar(140)), dependant_sle_voucher_detail_no (varchar(140)), recalculate_rate (int(1)), actual_qty (decimal(21,9)), qty_after_transaction (decimal(21,9)), incoming_rate (decimal(21,9)), outgoing_rate (decimal(21,9)), valuation_rate (decimal(21,9)), stock_value (decimal(21,9)), stock_value_difference (decimal(21,9)), stock_queue (longtext), company (varchar(140)), stock_uom (varchar(140)), project (varchar(140)), fiscal_year (varchar(140)), has_batch_no (int(1)), has_serial_no (int(1)), is_cancelled (int(1)), to_rename (int(1)), serial_no (longtext), batch_no (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabStock Reconciliation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), company (varchar(140)), purpose (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), set_warehouse (varchar(140)), scan_barcode (varchar(140)), scan_mode (int(1)), expense_account (varchar(140)), difference_amount (decimal(21,9)), amended_from (varchar(140)), cost_center (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabStock Reconciliation Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), barcode (varchar(140)), has_item_scanned (varchar(140)), item_code (varchar(140)), item_name (varchar(140)), item_group (varchar(140)), warehouse (varchar(140)), qty (decimal(21,9)), stock_uom (varchar(140)), valuation_rate (decimal(21,9)), amount (decimal(21,9)), allow_zero_valuation_rate (int(1)), use_serial_batch_fields (int(1)), reconcile_all_serial_batch (int(1)), serial_and_batch_bundle (varchar(140)), current_serial_and_batch_bundle (varchar(140)), serial_no (longtext), batch_no (varchar(140)), current_qty (decimal(21,9)), current_amount (decimal(21,9)), current_valuation_rate (decimal(21,9)), current_serial_no (longtext), quantity_difference (varchar(140)), amount_difference (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabStock Reservation Entry
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), warehouse (varchar(140)), has_serial_no (int(1)), has_batch_no (int(1)), voucher_type (varchar(140)), voucher_no (varchar(140)), voucher_detail_no (varchar(140)), from_voucher_type (varchar(140)), from_voucher_no (varchar(140)), from_voucher_detail_no (varchar(140)), stock_uom (varchar(140)), available_qty (decimal(21,9)), voucher_qty (decimal(21,9)), reserved_qty (decimal(21,9)), delivered_qty (decimal(21,9)), reservation_based_on (varchar(140)), company (varchar(140)), project (varchar(140)), status (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabstudentdetails_
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), student_id (varchar(140)), pi_employee_id (varchar(140)), department_id (int(11)), designation_or_program (varchar(140)), project_number (varchar(140)), basic (decimal(21,9)), hra (varchar(140)), hostel (varchar(140)), medical_allowance (varchar(140)), medical_deduction (varchar(140)), transport_allowance (varchar(140)), dob (date), gender (varchar(140)), contact_number (varchar(140)), permanent_address (varchar(140)), present_address (varchar(140)), blood_group (varchar(140)), account_number (varchar(140)), ifsc_number (varchar(140)), bank_name (varchar(140)), pan (varchar(140)), adhar (varchar(140)), father_name (varchar(140)), marital_status (varchar(140)), citizenship (varchar(140)), roll_no (varchar(140)), email_id (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSub Operation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), operation (varchar(140)), time_in_mins (decimal(21,9)), description (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSubcontracting BOM
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_active (int(1)), finished_good (varchar(140)), finished_good_qty (decimal(21,9)), finished_good_uom (varchar(140)), finished_good_bom (varchar(140)), service_item (varchar(140)), service_item_qty (decimal(21,9)), service_item_uom (varchar(140)), conversion_factor (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSubcontracting Order
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), purchase_order (varchar(140)), supplier (varchar(140)), supplier_name (varchar(140)), supplier_warehouse (varchar(140)), company (varchar(140)), transaction_date (date), schedule_date (date), amended_from (varchar(140)), cost_center (varchar(140)), project (varchar(140)), set_warehouse (varchar(140)), total_qty (decimal(21,9)), total (decimal(21,9)), set_reserve_warehouse (varchar(140)), supplier_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (text), shipping_address (varchar(140)), shipping_address_display (text), billing_address (varchar(140)), billing_address_display (text), distribute_additional_costs_based_on (varchar(140)), total_additional_costs (decimal(21,9)), status (varchar(140)), per_received (decimal(21,9)), select_print_heading (varchar(140)), letter_head (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSubcontracting Order Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), bom (varchar(140)), include_exploded_items (int(1)), schedule_date (date), expected_delivery_date (date), description (longtext), image (text), qty (decimal(21,9)), received_qty (decimal(21,9)), returned_qty (decimal(21,9)), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), rm_cost_per_qty (decimal(21,9)), service_cost_per_qty (decimal(21,9)), additional_cost_per_qty (decimal(21,9)), warehouse (varchar(140)), expense_account (varchar(140)), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), material_request (varchar(140)), material_request_item (varchar(140)), cost_center (varchar(140)), project (varchar(140)), purchase_order_item (varchar(140)), page_break (int(1)), subcontracting_conversion_factor (decimal(21,9)), job_card (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSubcontracting Order Service Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), qty (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), fg_item (varchar(140)), fg_item_qty (decimal(21,9)), purchase_order_item (varchar(140)), material_request (varchar(140)), material_request_item (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSubcontracting Order Supplied Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), main_item_code (varchar(140)), rm_item_code (varchar(140)), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), reserve_warehouse (varchar(140)), bom_detail_no (varchar(140)), reference_name (varchar(140)), rate (decimal(21,9)), amount (decimal(21,9)), required_qty (decimal(21,9)), supplied_qty (decimal(21,9)), consumed_qty (decimal(21,9)), returned_qty (decimal(21,9)), total_supplied_qty (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSubcontracting Receipt
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), supplier (varchar(140)), supplier_name (varchar(140)), supplier_delivery_note (varchar(140)), company (varchar(140)), posting_date (date), posting_time (time(6)), set_posting_time (int(1)), is_return (int(1)), return_against (varchar(140)), cost_center (varchar(140)), project (varchar(140)), set_warehouse (varchar(140)), rejected_warehouse (varchar(140)), supplier_warehouse (varchar(140)), total_qty (decimal(21,9)), total (decimal(21,9)), in_words (varchar(240)), bill_no (varchar(140)), bill_date (date), supplier_address (varchar(140)), contact_person (varchar(140)), address_display (text), contact_display (text), contact_mobile (text), contact_email (text), shipping_address (varchar(140)), shipping_address_display (text), billing_address (varchar(140)), billing_address_display (text), distribute_additional_costs_based_on (varchar(140)), total_additional_costs (decimal(21,9)), amended_from (varchar(140)), range (varchar(140)), represents_company (varchar(140)), status (varchar(140)), per_returned (decimal(21,9)), auto_repeat (varchar(140)), letter_head (varchar(140)), language (varchar(140)), instructions (text), select_print_heading (varchar(140)), remarks (text), transporter_name (varchar(140)), lr_no (varchar(140)), lr_date (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSubcontracting Receipt Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), item_name (varchar(140)), is_scrap_item (int(1)), description (longtext), brand (varchar(140)), image (text), received_qty (decimal(21,9)), qty (decimal(21,9)), rejected_qty (decimal(21,9)), returned_qty (decimal(21,9)), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), rm_cost_per_qty (decimal(21,9)), service_cost_per_qty (decimal(21,9)), additional_cost_per_qty (decimal(21,9)), scrap_cost_per_qty (decimal(21,9)), rm_supp_cost (decimal(21,9)), warehouse (varchar(140)), subcontracting_order (varchar(140)), subcontracting_order_item (varchar(140)), subcontracting_receipt_item (varchar(140)), rejected_warehouse (varchar(140)), bom (varchar(140)), include_exploded_items (int(1)), quality_inspection (varchar(140)), schedule_date (date), reference_name (varchar(140)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), rejected_serial_and_batch_bundle (varchar(140)), serial_no (text), rejected_serial_no (text), batch_no (varchar(140)), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), expense_account (varchar(140)), service_expense_account (varchar(140)), cost_center (varchar(140)), project (varchar(140)), page_break (int(1)), purchase_order (varchar(140)), purchase_order_item (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSubcontracting Receipt Supplied Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), main_item_code (varchar(140)), rm_item_code (varchar(140)), item_name (varchar(140)), bom_detail_no (varchar(140)), description (longtext), stock_uom (varchar(140)), conversion_factor (decimal(21,9)), reference_name (varchar(140)), rate (decimal(21,9)), amount (decimal(21,9)), available_qty_for_consumption (decimal(21,9)), required_qty (decimal(21,9)), consumed_qty (decimal(21,9)), current_stock (decimal(21,9)), serial_and_batch_bundle (varchar(140)), use_serial_batch_fields (int(1)), subcontracting_order (varchar(140)), serial_no (text), batch_no (varchar(140)), expense_account (varchar(140)), cost_center (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSubmission Queue
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), job_id (varchar(140)), ended_at (datetime(6)), ref_doctype (varchar(140)), ref_docname (varchar(140)), exception (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSubscription
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), party_type (varchar(140)), party (varchar(140)), company (varchar(140)), status (varchar(140)), start_date (date), end_date (date), cancelation_date (date), trial_period_start (date), trial_period_end (date), follow_calendar_months (int(1)), generate_new_invoices_past_due_date (int(1)), submit_invoice (int(1)), current_invoice_start (date), current_invoice_end (date), days_until_due (int(11)), generate_invoice_at (varchar(140)), number_of_days (int(11)), cancel_at_period_end (int(1)), sales_tax_template (varchar(140)), purchase_tax_template (varchar(140)), apply_additional_discount (varchar(140)), additional_discount_percentage (decimal(21,9)), additional_discount_amount (decimal(21,9)), cost_center (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSubscription Invoice
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), invoice (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSubscription Plan
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), plan_name (varchar(140)), currency (varchar(140)), item (varchar(140)), price_determination (varchar(140)), cost (decimal(21,9)), price_list (varchar(140)), billing_interval (varchar(140)), billing_interval_count (int(11)), product_price_id (varchar(140)), payment_gateway (varchar(140)), cost_center (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSubscription Plan Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), plan (varchar(140)), qty (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSuccess Action
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ref_doctype (varchar(140)), first_success_message (varchar(140)), message (varchar(140)), next_actions (varchar(140)), action_timeout (int(11)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), supplier_name (varchar(140)), country (varchar(140)), supplier_group (varchar(140)), supplier_type (varchar(140)), is_transporter (int(1)), image (text), default_currency (varchar(140)), default_bank_account (varchar(140)), default_price_list (varchar(140)), is_internal_supplier (int(1)), represents_company (varchar(140)), supplier_details (text), website (varchar(140)), language (varchar(140)), tax_id (varchar(140)), tax_category (varchar(140)), tax_withholding_category (varchar(140)), supplier_primary_address (varchar(140)), primary_address (text), supplier_primary_contact (varchar(140)), mobile_no (varchar(140)), email_id (varchar(140)), payment_terms (varchar(140)), allow_purchase_invoice_creation_without_purchase_order (int(1)), allow_purchase_invoice_creation_without_purchase_receipt (int(1)), is_frozen (int(1)), disabled (int(1)), warn_rfqs (int(1)), warn_pos (int(1)), prevent_rfqs (int(1)), prevent_pos (int(1)), on_hold (int(1)), hold_type (varchar(140)), release_date (date), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), supplier_group_name (varchar(140)), parent_supplier_group (varchar(140)), is_group (int(1)), payment_terms (varchar(140)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier Group Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), supplier_group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSupplier Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), supplier (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSupplier Quotation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), supplier (varchar(140)), supplier_name (varchar(140)), company (varchar(140)), status (varchar(140)), transaction_date (date), valid_till (date), quotation_number (varchar(140)), has_unit_price_items (int(1)), amended_from (varchar(140)), cost_center (varchar(140)), project (varchar(140)), currency (varchar(140)), conversion_rate (decimal(21,9)), buying_price_list (varchar(140)), price_list_currency (varchar(140)), plc_conversion_rate (decimal(21,9)), ignore_pricing_rule (int(1)), total_qty (decimal(21,9)), total_net_weight (decimal(21,9)), base_total (decimal(21,9)), base_net_total (decimal(21,9)), total (decimal(21,9)), net_total (decimal(21,9)), tax_category (varchar(140)), taxes_and_charges (varchar(140)), shipping_rule (varchar(140)), incoterm (varchar(140)), named_place (varchar(140)), base_taxes_and_charges_added (decimal(21,9)), base_taxes_and_charges_deducted (decimal(21,9)), base_total_taxes_and_charges (decimal(21,9)), taxes_and_charges_added (decimal(21,9)), taxes_and_charges_deducted (decimal(21,9)), total_taxes_and_charges (decimal(21,9)), apply_discount_on (varchar(140)), base_discount_amount (decimal(21,9)), additional_discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), base_grand_total (decimal(21,9)), base_rounding_adjustment (decimal(21,9)), base_rounded_total (decimal(21,9)), base_in_words (varchar(240)), grand_total (decimal(21,9)), rounding_adjustment (decimal(21,9)), rounded_total (decimal(21,9)), in_words (varchar(240)), disable_rounded_total (int(1)), other_charges_calculation (longtext), supplier_address (varchar(140)), address_display (text), contact_person (varchar(140)), contact_display (text), contact_mobile (text), contact_email (varchar(140)), shipping_address (varchar(140)), shipping_address_display (text), billing_address (varchar(140)), billing_address_display (text), tc_name (varchar(140)), terms (longtext), letter_head (varchar(140)), group_same_items (int(1)), select_print_heading (varchar(140)), language (varchar(140)), auto_repeat (varchar(140)), is_subcontracted (int(1)), opportunity (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier Quotation Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_code (varchar(140)), supplier_part_no (varchar(140)), item_name (varchar(140)), lead_time_days (int(11)), expected_delivery_date (date), is_free_item (int(1)), description (longtext), item_group (varchar(140)), brand (varchar(140)), image (text), qty (decimal(21,9)), stock_uom (varchar(140)), uom (varchar(140)), conversion_factor (decimal(21,9)), stock_qty (decimal(21,9)), price_list_rate (decimal(21,9)), discount_percentage (decimal(21,9)), discount_amount (decimal(21,9)), distributed_discount_amount (decimal(21,9)), base_price_list_rate (decimal(21,9)), rate (decimal(21,9)), amount (decimal(21,9)), item_tax_template (varchar(140)), base_rate (decimal(21,9)), base_amount (decimal(21,9)), pricing_rules (text), net_rate (decimal(21,9)), net_amount (decimal(21,9)), base_net_rate (decimal(21,9)), base_net_amount (decimal(21,9)), weight_per_unit (decimal(21,9)), total_weight (decimal(21,9)), weight_uom (varchar(140)), warehouse (varchar(140)), prevdoc_doctype (varchar(140)), material_request (varchar(140)), sales_order (varchar(140)), request_for_quotation (varchar(140)), material_request_item (varchar(140)), request_for_quotation_item (varchar(140)), item_tax_rate (longtext), manufacturer (varchar(140)), manufacturer_part_no (varchar(140)), cost_center (varchar(140)), project (varchar(140)), page_break (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSupplier Scorecard
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), supplier (varchar(140)), supplier_score (varchar(140)), indicator_color (varchar(140)), status (varchar(140)), period (varchar(140)), weighting_function (text), warn_rfqs (int(1)), warn_pos (int(1)), prevent_rfqs (int(1)), prevent_pos (int(1)), notify_supplier (int(1)), notify_employee (int(1)), employee (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier Scorecard Criteria
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), criteria_name (varchar(140)), max_score (decimal(21,9)), formula (text), weight (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier Scorecard Period
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), supplier (varchar(140)), naming_series (varchar(140)), total_score (decimal(21,9)), start_date (date), end_date (date), scorecard (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier Scorecard Scoring Criteria
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), criteria_name (varchar(140)), score (decimal(21,9)), weight (decimal(21,9)), max_score (decimal(21,9)), formula (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSupplier Scorecard Scoring Standing
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), standing_name (varchar(140)), standing_color (varchar(140)), min_grade (decimal(21,9)), max_grade (decimal(21,9)), warn_rfqs (int(1)), warn_pos (int(1)), prevent_rfqs (int(1)), prevent_pos (int(1)), notify_supplier (int(1)), notify_employee (int(1)), employee_link (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSupplier Scorecard Scoring Variable
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), variable_label (varchar(140)), description (text), value (decimal(21,9)), param_name (varchar(140)), path (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabSupplier Scorecard Standing
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), standing_name (varchar(140)), standing_color (varchar(140)), min_grade (decimal(21,9)), max_grade (decimal(21,9)), warn_rfqs (int(1)), warn_pos (int(1)), prevent_rfqs (int(1)), prevent_pos (int(1)), notify_supplier (int(1)), notify_employee (int(1)), employee_link (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupplier Scorecard Variable
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), variable_label (varchar(140)), is_custom (int(1)), param_name (varchar(140)), path (varchar(140)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabSupport Search Source
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), source_name (varchar(140)), source_type (varchar(140)), base_url (varchar(140)), query_route (varchar(140)), search_term_param_name (varchar(140)), response_result_key_path (varchar(140)), post_route (varchar(140)), post_route_key_list (varchar(140)), post_title_key (varchar(140)), post_description_key (varchar(140)), source_doctype (varchar(140)), result_title_field (varchar(140)), result_preview_field (varchar(140)), result_route_field (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabT Testing Deposit Slip
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), project_title (varchar(140)), principal_investigator (varchar(140)), client (varchar(140)), gstin_of_funding_agency (varchar(140)), ecs_ac_no (varchar(140)), bank (varchar(140)), amount_inclusive_of_gst (decimal(21,9)), cgst_9 (decimal(21,9)), sgst_9 (decimal(21,9)), consultancy_fee_x (decimal(21,9)), overhead_multiplier (decimal(21,9)), overhead_amount (decimal(21,9)), idf_t_testing_fee (varchar(140)), dpf_t_testing_fee (varchar(140)), staff_welfare_t_testing_fund (varchar(140)), student_welfare_t_testing_fund (varchar(140)), total_gst (decimal(21,9)), total_budget (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), fund_received_ref (varchar(140)), overhead_source_head (varchar(140)), gst_source_head (varchar(140))

## tabTA DA Journey Particular
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), departure_station (varchar(140)), departure_date (date), arrival_station (varchar(140)), arrival_date (date), mode_of_journey (varchar(140)), mode_of_journey_other (varchar(140)), fare (decimal(21,9)), ticket_pnr_no (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTA DA Local Conveyance Particular
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), conveyance_date (date), conveyance_time (time(6)), from_location (varchar(140)), to_location (varchar(140)), distance_traveled_km (decimal(21,9)), mode_of_journey (varchar(140)), mode_of_journey_other (varchar(140)), fare (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTA DA Other Expense
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ta_da_expense_type_other_expense (varchar(140)), ta_da_amount_other_expense (decimal(21,9)), ta_da_proof_other_expense (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTA DA Settlement
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), ta_da_travel_application (varchar(140)), ta_da_name (varchar(140)), webmail_id (varchar(140)), ta_da_designation (varchar(140)), ta_da_department_section (varchar(140)), ta_da_employee_number (varchar(140)), project_no (varchar(140)), ta_da_contact (varchar(140)), ta_da_ifsc_code (varchar(140)), ta_da_scale_of_pay (int(11)), ta_da_bank_account_number (varchar(140)), ta_da_bank_account_holder (varchar(140)), ta_da_purpose_of_journey (text), ta_da_journey_particulars (varchar(140)), ta_da_local_conveyance_used (varchar(140)), ta_da_total_claimed (decimal(21,9)), ta_da_advance_taken (decimal(21,9)), ta_da_net_claimed (decimal(21,9)), ta_da_comment (text), ta_da_additional_comment (text), ta_da_check (int(1)), ta_da_entitled_class (int(1)), ta_da_shortest_route (int(1)), ta_da_not_paid_elsewhere (int(1)), boarding_and_lodging_status (varchar(500)), ta_da_free_transport (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), applicant_category (varchar(140)), workflow_state (varchar(140)), ta_da_account_head (varchar(140)), railways_air_steamer_busfare (decimal(21,9)), road_mileage (decimal(21,9)), local_conveyance (decimal(21,9)), food_charges (decimal(21,9)), cccommodation_charges (decimal(21,9)), registration_fee_other (decimal(21,9)), total_admissible_amount (decimal(21,9)), less_advance_paid_to_applicant (decimal(21,9)), net_amount (decimal(21,9))

## tabTA DA Supporting Document
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), file_description (text), supporting_file (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTag
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTag Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), document_name (varchar(140)), tag (varchar(140)), title (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTarget Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_group (varchar(140)), fiscal_year (varchar(140)), target_qty (decimal(21,9)), target_amount (decimal(21,9)), distribution_id (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTask
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), subject (varchar(140)), project (varchar(140)), issue (varchar(140)), type (varchar(140)), color (varchar(140)), is_group (int(1)), is_template (int(1)), status (varchar(140)), priority (varchar(140)), task_weight (decimal(21,9)), parent_task (varchar(140)), completed_by (varchar(140)), completed_on (date), exp_start_date (date), expected_time (decimal(21,9)), start (int(11)), exp_end_date (date), progress (decimal(21,9)), duration (int(11)), is_milestone (int(1)), description (longtext), depends_on_tasks (longtext), act_start_date (date), actual_time (decimal(21,9)), act_end_date (date), total_costing_amount (decimal(21,9)), total_billing_amount (decimal(21,9)), review_date (date), closing_date (date), department (varchar(140)), company (varchar(140)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), template_task (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text), total_expense_claim (decimal(21,9))

## tabTask Depends On
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), task (varchar(140)), subject (text), project (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTask Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), weight (decimal(21,9)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTax Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), disabled (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTax Rule
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), tax_type (varchar(140)), use_for_shopping_cart (int(1)), sales_tax_template (varchar(140)), purchase_tax_template (varchar(140)), customer (varchar(140)), supplier (varchar(140)), item (varchar(140)), billing_city (varchar(140)), billing_county (varchar(140)), billing_state (varchar(140)), billing_zipcode (varchar(140)), billing_country (varchar(140)), tax_category (varchar(140)), customer_group (varchar(140)), supplier_group (varchar(140)), item_group (varchar(140)), shipping_city (varchar(140)), shipping_county (varchar(140)), shipping_state (varchar(140)), shipping_zipcode (varchar(140)), shipping_country (varchar(140)), from_date (date), to_date (date), priority (int(11)), company (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTax Withheld Vouchers
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), voucher_type (varchar(140)), voucher_name (varchar(140)), taxable_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTax Withholding Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTax Withholding Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), category_name (varchar(140)), round_off_tax_amount (int(1)), consider_party_ledger_amount (int(1)), tax_on_excess_amount (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTax Withholding Rate
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_date (date), to_date (date), tax_withholding_rate (decimal(21,9)), single_threshold (decimal(21,9)), cumulative_threshold (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTaxable Salary Slab
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), from_amount (decimal(21,9)), to_amount (decimal(21,9)), percent_deduction (decimal(21,9)), condition (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTelephony Call Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), call_type (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTemporary Advance
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), applying_for_select (varchar(140)), advance_for_id (varchar(140)), advance_for_department (varchar(140)), advance_for_designation (varchar(140)), other_applicant_category (varchar(140)), applicant_webmail (varchar(140)), applicant_department (varchar(140)), applicant_designation (varchar(140)), applicant_category (varchar(140)), pi_mentor_user (varchar(140)), bank_name (varchar(140)), account (varchar(140)), bank_account_number (varchar(140)), ifsc_code (varchar(140)), project_code (varchar(140)), project_name (longtext), account_head (varchar(140)), amount (decimal(21,9)), amount_in_words (varchar(140)), justification (text), documents (text), comments (text), declaration_settlement (int(1)), declaration_rate_contract (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140))

## tabTerms and Conditions
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), disabled (int(1)), selling (int(1)), buying (int(1)), terms (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text), hr (int(1))

## tabTerritory
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), territory_name (varchar(140)), parent_territory (varchar(140)), is_group (int(1)), territory_manager (varchar(140)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTerritory Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), territory (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTimesheet
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), naming_series (varchar(140)), company (varchar(140)), customer (varchar(140)), currency (varchar(140)), exchange_rate (decimal(21,9)), sales_invoice (varchar(140)), status (varchar(140)), parent_project (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), user (varchar(140)), start_date (date), end_date (date), total_hours (decimal(21,9)), total_billable_hours (decimal(21,9)), base_total_billable_amount (decimal(21,9)), base_total_billed_amount (decimal(21,9)), base_total_costing_amount (decimal(21,9)), total_billed_hours (decimal(21,9)), total_billable_amount (decimal(21,9)), total_billed_amount (decimal(21,9)), total_costing_amount (decimal(21,9)), per_billed (decimal(21,9)), note (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), salary_slip (varchar(140))

## tabTimesheet Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), activity_type (varchar(140)), from_time (datetime(6)), description (text), expected_hours (decimal(21,9)), to_time (datetime(6)), hours (decimal(21,9)), completed (int(1)), project (varchar(140)), project_name (varchar(140)), task (varchar(140)), is_billable (int(1)), sales_invoice (varchar(140)), billing_hours (decimal(21,9)), base_billing_rate (decimal(21,9)), base_billing_amount (decimal(21,9)), base_costing_rate (decimal(21,9)), base_costing_amount (decimal(21,9)), billing_rate (decimal(21,9)), billing_amount (decimal(21,9)), costing_rate (decimal(21,9)), costing_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabToDo
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), priority (varchar(140)), color (varchar(140)), date (date), allocated_to (varchar(140)), description (longtext), reference_type (varchar(140)), reference_name (varchar(140)), role (varchar(140)), assigned_by (varchar(140)), assigned_by_full_name (varchar(140)), sender (varchar(140)), assignment_rule (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabToken Cache
(columns omitted)

## tabTop Bar Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), url (varchar(140)), open_in_new_tab (int(1)), right (int(1)), parent_label (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTop Up Fellowship
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), name_of_student (text), roll_number (text), dept_centre (varchar(140)), contact_number (text), account_number (text), bank_name (text), ifsc (text), branch_code (text), account_holder_name (text), programme (varchar(140)), webmail (varchar(140)), pi_webmail (varchar(140)), checkbox1 (int(1)), checkbox2 (int(1)), checkbox3 (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_code (varchar(140)), project_title (longtext), account_head (varchar(140)), period_from (date), period_to (date), hours_per_month (int(11)), rate_per_hour (int(11)), total_amount_per_month (decimal(21,9)), coordinating_pi_webmail (varchar(140)), workflow_state (varchar(140)), faculty_admission_pdf (text), send_to_faculty_admission (int(1)), project_no (varchar(140))

## tabTop Up Fellowship Student
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), name_of_student (varchar(140)), roll_number (varchar(140)), dept_centre (varchar(140)), programme (varchar(140)), webmail (varchar(140)), contact_number (varchar(140)), account_holder_name (varchar(140)), account_number (varchar(140)), bank_name (varchar(140)), ifsc (varchar(140)), branch_code (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), period_from (date), period_to (date), hours_per_month (int(11)), rate_per_hour (int(11)), total_amount_per_month (decimal(21,9)), email_of_student (varchar(140)), name_of_the_student (varchar(140)), stipend_or_scholarship (varchar(140))

## tabTraining Event
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), event_name (varchar(140)), training_program (varchar(140)), event_status (varchar(140)), has_certificate (int(1)), type (varchar(140)), level (varchar(140)), company (varchar(140)), trainer_name (varchar(140)), trainer_email (varchar(140)), supplier (varchar(140)), contact_number (varchar(140)), course (varchar(140)), location (varchar(140)), start_time (datetime(6)), end_time (datetime(6)), introduction (longtext), amended_from (varchar(140)), employee_emails (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTraining Event Employee
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), status (varchar(140)), attendance (varchar(140)), is_mandatory (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTraining Feedback
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), course (varchar(140)), training_event (varchar(140)), event_name (varchar(140)), trainer_name (varchar(140)), feedback (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTraining Program
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), training_program (varchar(140)), status (varchar(140)), company (varchar(140)), trainer_name (varchar(140)), trainer_email (varchar(140)), supplier (varchar(140)), contact_number (varchar(140)), description (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTraining Result
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), training_event (varchar(140)), amended_from (varchar(140)), employee_emails (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTraining Result Employee
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), employee (varchar(140)), employee_name (varchar(140)), department (varchar(140)), hours (decimal(21,9)), grade (varchar(140)), comments (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTransaction Deletion Record
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), status (varchar(140)), error_log (longtext), delete_bin_data (int(1)), delete_leads_and_addresses (int(1)), reset_company_default_values (int(1)), clear_notifications (int(1)), initialize_doctypes_table (int(1)), delete_transactions (int(1)), amended_from (varchar(140)), process_in_single_transaction (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTransaction Deletion Record Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), doctype_name (varchar(140)), docfield_name (varchar(140)), no_of_docs (int(11)), done (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTransaction Deletion Record Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), doctype_name (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTransaction Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), row_index (varchar(140)), reference_doctype (varchar(140)), document_name (varchar(140)), timestamp (datetime(6)), checksum_version (varchar(140)), previous_hash (text), transaction_hash (text), chaining_hash (text), data (longtext), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTranslation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), contributed (int(1)), language (varchar(140)), source_text (longtext), context (varchar(140)), translated_text (longtext), contribution_status (varchar(140)), contribution_docname (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTravel
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), if_traveler (varchar(140)), travel_supporting_documents (text), webmail_id_travel (varchar(140)), applicant_name_travel (varchar(140)), designation_travel (varchar(140)), department_travel (varchar(140)), traveler_webmail_id (varchar(140)), other_traveler (varchar(140)), other_traveler_address (varchar(140)), visit_type_travel (varchar(140)), specify_type_of_visit (varchar(140)), nature_of_travel (varchar(140)), venue_address (text), organizing_authority (text), purpose_of_visit (text), travel_project_title (varchar(140)), travel_project_number (varchar(140)), from_date (date), to_date (date), travel_financial_assistance (varchar(140)), do_you_need_advance (varchar(140)), contingency_head (int(1)), travel_head (int(1)), other_acc_head (int(1)), specify_other_acc_head (varchar(140)), bank_account_holder (varchar(140)), bank_account_number (varchar(140)), ifsc_code (varchar(140)), travel_mode_of_travel (varchar(140)), est_travel_amt (decimal(21,9)), est_reg_amt (decimal(21,9)), est_accom_amt (decimal(21,9)), est_other_amt (decimal(21,9)), total_estimate (decimal(21,9)), est_travel_file (text), est_reg_file (text), est_accom_file (text), est_other_desc (varchar(140)), travel_special_casual_leave (varchar(140)), travel_leave_from_date (date), travel_leave_to_date (date), station_leave_required (varchar(140)), travel_station_leave_from_date (date), travel_station_leave_to_date (date), travel_station_leave_from_session (varchar(140)), travel_station_leave_to_session (varchar(140)), travel_additional_responsibility (varchar(140)), travel_additional_responsibility_details (text), travel_classes_arrangement (int(11)), alternative_arrangement (varchar(140)), travel_comment_if_any (text), travel_declaration_accepted (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), workflow_state (varchar(140)), account_head (varchar(140)), selection_arrangement (varchar(140)), director_signed_pdf (text), travel_other_pi (varchar(140)), travel_other_pi_id (varchar(140)), travel_head_approver_id (varchar(140)), upload_supporting_docs (text)

## tabTravel Itinerary
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), travel_from (varchar(140)), travel_to (varchar(140)), mode_of_travel (varchar(140)), meal_preference (varchar(140)), travel_advance_required (int(1)), advance_amount (varchar(140)), departure_date (datetime(6)), arrival_date (datetime(6)), lodging_required (int(1)), preferred_area_for_lodging (varchar(140)), check_in_date (date), check_out_date (date), other_details (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabTravel Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), travel_type (varchar(140)), travel_funding (varchar(140)), travel_proof (text), purpose_of_travel (varchar(140)), details_of_sponsor (varchar(140)), employee (varchar(140)), employee_name (varchar(140)), cell_number (varchar(140)), prefered_email (varchar(140)), company (varchar(140)), date_of_birth (date), personal_id_type (varchar(140)), personal_id_number (varchar(140)), passport_number (varchar(140)), description (text), cost_center (varchar(140)), name_of_organizer (varchar(140)), address_of_organizer (varchar(140)), other_details (text), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabTravel Request Costing
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), expense_type (varchar(140)), sponsored_amount (decimal(21,9)), funded_amount (decimal(21,9)), total_amount (decimal(21,9)), comments (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUAE VAT Account
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUAE VAT Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUC Request
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), project_id (varchar(140)), pi_name (text), uc_type (varchar(140)), total_sanction_amount (decimal(21,9)), prev_uc (text), uc_format (text), uc_comment_if_any (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), project_no (varchar(140)), project_title (text), principal_investigator_name (varchar(140)), pi_webmail (varchar(140)), implementation_department (varchar(140)), funding_agency (varchar(140)), funding_agency_name (varchar(140)), funding_agency_scheme (text), sanctioned_letter_no (varchar(140)), sanctioned_letter_date (date), prj_start_date (date), prj_end_date (date), staff_prepared_uc (text), staff_remarks (text), pi_verified_by (varchar(140)), pi_verified_on (datetime(6)), hos_printed_on (datetime(6)), registrar_signed_uc (text), workflow_state (varchar(140))

## tabUnhandled Email
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_account (varchar(140)), uid (varchar(140)), reason (longtext), message_id (longtext), raw (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUnified Project Post Details
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), upfa_designation (varchar(140)), upfa_vacancies (int(11)), upfa_basic_pay (decimal(21,9)), upfa_hra_percent (varchar(140)), upfa_medical_required (int(1)), upfa_total_amount (decimal(21,9)), upfa_duration_months (int(11)), upfa_qualification (text), upfa_justification (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), month_days (varchar(140))

## tabUnified Selection Committee Member
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), webmail_id__email (varchar(140)), upfa_member_name (varchar(140)), upfa_member_designation (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUniversal Address__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), address_type_u_r (varchar(140)), address_line_1_u_r (varchar(140)), address_line_2_u_r (varchar(140)), landmark_u_r (varchar(140)), pincode_u_r (varchar(140)), district_u_r (varchar(140)), city_u_r (varchar(140)), state_u_r (varchar(140)), is_same_as_permanent_u_r (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUniversal Bank Details__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), beneficiary_name_u_r (varchar(140)), account_number_u_r (varchar(140)), confirm_account_number_u_r (varchar(140)), ifsc_code_u_r (varchar(140)), bank_name_u_r (varchar(140)), branch_name_u_r (varchar(140)), account_type_u_r (varchar(140)), is_primary_u_r (int(1)), attachment_u_r (text), bank_passbook_front_page_u_r (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), bank_city_u_r (varchar(140)), bank_state_u_r (varchar(140))

## tabUniversal Documents__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_name_u_r (varchar(140)), document_type_u_r (varchar(140)), id_number_u_r (varchar(140)), file_u_r (text), expiry_date_u_r (date), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUniversal Registration__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), profile_type_u_r (varchar(140)), organization_sub_type_u_r (varchar(140)), universal_user_u_r (varchar(140)), full_name_u_r (varchar(140)), guardian_name_u_r (varchar(140)), dob_u_r (date), gender_u_r (varchar(140)), nationality_u_r (varchar(140)), mobile_number_u_r (varchar(140)), same_as_mobile_number_u_r (int(1)), whatsapp_number_u_r (varchar(140)), alternate_mobile_number_u_r (varchar(140)), email_address_u_r (varchar(140)), org_name_u_r (varchar(140)), est_date_u_r (varchar(140)), nature_of_business_u_r (text), website_u_r (varchar(140)), contact_person_u_r (varchar(140)), contact_designation (varchar(140)), email_oraganization__contact_person_u_r (varchar(140)), org_contact_number_u_r (varchar(140)), organization_mobile_number_u_r (varchar(140)), type_of_business_u_r (varchar(140)), other_business_type_u_r (varchar(140)), nature_of_org (varchar(140)), pan_number_org_u_r (varchar(140)), gst_status_u_r (varchar(140)), other_registration_u_r (varchar(140)), gst_number_u_r (varchar(140)), overhead_percentage_u_r (decimal(21,9)), discount_percentage_u_r (decimal(21,9)), agreement_number_u_r (varchar(140)), decl_info_true_u_r (int(1)), signatory_name_u_r (varchar(140)), signatory_designation_u_r (text), date_of_signing_u_r (date), naming_series (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), funding_agency_u_r (varchar(140))

## tabUniversal User__
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), full_name_u_r (varchar(140)), email_u_r (varchar(140)), profile_type_u_r (varchar(140)), username_u_r (varchar(140)), is_email_verified_u_r (int(1)), password_hash_u_r (varchar(140)), password_salt_u_r (varchar(140)), password_set_on_u_r (datetime(6)), is_password_set_u_r (int(1)), auth_user_id_u_r (varchar(140)), status_u_r (varchar(140)), is_auth_enabled_u_r (int(1)), auth_created_on_u_r (datetime(6)), created_by_ip_u_r (varchar(140)), last_login_at_u_r (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), mobile_number_u_r (varchar(140))

## tabUnreconcile Payment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), company (varchar(140)), voucher_type (varchar(140)), voucher_no (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUnreconcile Payment Entries
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), account (varchar(140)), party_type (varchar(140)), party (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), allocated_amount (decimal(21,9)), account_currency (varchar(140)), unlinked (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUOM
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), uom_name (varchar(140)), must_be_whole_number (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUOM Category
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), category_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUOM Conversion Detail
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), uom (varchar(140)), conversion_factor (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUOM Conversion Factor
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), category (varchar(140)), from_uom (varchar(140)), to_uom (varchar(140)), value (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUser
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), enabled (int(1)), email (varchar(140)), first_name (varchar(140)), middle_name (varchar(140)), last_name (varchar(140)), full_name (varchar(140)), username (varchar(140)), language (varchar(140)), time_zone (varchar(140)), send_welcome_email (int(1)), unsubscribed (int(1)), user_image (text), role_profile_name (varchar(140)), module_profile (varchar(140)), home_settings (longtext), gender (varchar(140)), birth_date (date), interest (text), phone (varchar(140)), location (varchar(140)), bio (text), mobile_no (varchar(140)), mute_sounds (int(1)), desk_theme (varchar(140)), banner_image (text), search_bar (int(1)), notifications (int(1)), list_sidebar (int(1)), bulk_actions (int(1)), view_switcher (int(1)), form_sidebar (int(1)), timeline (int(1)), dashboard (int(1)), new_password (text), logout_all_sessions (int(1)), reset_password_key (varchar(140)), last_reset_password_key_generated_on (datetime(6)), last_password_reset_date (date), redirect_url (text), document_follow_notify (int(1)), document_follow_frequency (varchar(140)), follow_created_documents (int(1)), follow_commented_documents (int(1)), follow_liked_documents (int(1)), follow_assigned_documents (int(1)), follow_shared_documents (int(1)), email_signature (text), thread_notify (int(1)), send_me_a_copy (int(1)), allowed_in_mentions (int(1)), default_workspace (varchar(140)), default_app (varchar(140)), simultaneous_sessions (int(11)), restrict_ip (text), last_ip (varchar(140)), login_after (int(11)), user_type (varchar(140)), last_active (datetime(6)), login_before (int(11)), bypass_restrict_ip_check_if_2fa_enabled (int(1)), last_login (varchar(140)), last_known_versions (text), api_key (varchar(140)), api_secret (text), onboarding_status (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), employee_id (varchar(140)), empclass (varchar(140)), department_name (varchar(140)), designation_name (varchar(140)), piheadmentor_user_id (varchar(140)), digital_signature (text), inst_name_address (longtext), pi_initials (varchar(140))

## tabUser Delegation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), delegator_user (varchar(140)), delegate_user (varchar(140)), enabled (int(1)), delegation_type (varchar(140)), scope_type (varchar(140)), valid_from (datetime(6)), valid_to (datetime(6)), project_names (longtext), applications (longtext), revoked_at (datetime(6)), revoked_by (varchar(140)), remarks (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text), allowed_doctypes (longtext)

## tabUser Document Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), is_custom (int(1)), read (int(1)), write (int(1)), create (int(1)), submit (int(1)), cancel (int(1)), amend (int(1)), delete (int(1)), email (int(1)), share (int(1)), print (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUser Email
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email_account (varchar(140)), email_id (varchar(140)), awaiting_password (int(1)), used_oauth (int(1)), enable_outgoing (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUser Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUser Group Member
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUser Invitation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), email (varchar(140)), app_name (varchar(140)), redirect_to_path (varchar(140)), status (varchar(140)), invited_by (varchar(140)), key (varchar(140)), user (varchar(140)), email_sent_at (datetime(6)), accepted_at (datetime(6)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUser Permission
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), allow (varchar(140)), for_value (varchar(140)), is_default (int(1)), apply_to_all_doctypes (int(1)), applicable_for (varchar(140)), hide_descendants (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUser Role
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), role (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUser Select Document Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUser Social Login
(columns omitted)

## tabUser Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), is_standard (int(1)), role (varchar(140)), apply_user_permission_on (varchar(140)), user_id_field (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabUser Type Module
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), module (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUtility Access
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), utility_name (varchar(140)), module_name_rndops (varchar(140)), utility_type (varchar(140)), page_url (varchar(140)), is_assigned (int(1)), utility_description (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabUtility Assignment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), assignment_type (varchar(140)), user (varchar(140)), employee_class (varchar(140)), role_profile (varchar(140)), user_full_name (varchar(140)), user_department (varchar(140)), user_designation (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabVariant Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), field_name (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabVehicle
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), license_plate (varchar(140)), make (varchar(140)), model (varchar(140)), last_odometer (int(11)), acquisition_date (date), location (varchar(140)), chassis_no (varchar(140)), vehicle_value (decimal(21,9)), employee (varchar(140)), insurance_company (varchar(140)), policy_no (varchar(140)), start_date (date), end_date (date), fuel_type (varchar(140)), uom (varchar(140)), carbon_check_date (date), color (varchar(140)), wheels (int(11)), doors (int(11)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabVehicle Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), license_plate (varchar(140)), employee (varchar(140)), model (varchar(140)), make (varchar(140)), date (date), odometer (int(11)), last_odometer (int(11)), fuel_qty (decimal(21,9)), price (decimal(21,9)), supplier (varchar(140)), invoice (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabVehicle Service
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), service_item (varchar(140)), type (varchar(140)), frequency (varchar(140)), expense_amount (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabVehicle Service Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), service_item (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabVendor Payment
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), amended_from (varchar(140)), webmail_id (varchar(140)), department (varchar(140)), designation (varchar(140)), acc_holder_name (varchar(140)), bank_name (varchar(140)), bank_acc_number (varchar(140)), ifsc_code (varchar(140)), project_number (varchar(140)), project_name (varchar(140)), account_head (varchar(140)), date (date), invoice_bill_no (varchar(140)), name_of_vendor (varchar(140)), gst_no (varchar(140)), total_amt (varchar(140)), upload_approval_for_the_procurement_upload_pdf (text), dec1 (int(1)), dec2 (int(1)), dec3 (int(1)), dec4 (int(1)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabVersion
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), ref_doctype (varchar(140)), docname (varchar(140)), data (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabVideo
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), provider (varchar(140)), url (varchar(140)), youtube_video_id (varchar(140)), publish_date (date), duration (decimal(21,9)), like_count (decimal(21,9)), view_count (decimal(21,9)), dislike_count (decimal(21,9)), comment_count (decimal(21,9)), description (longtext), image (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabView Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), viewed_by (varchar(140)), reference_doctype (varchar(140)), reference_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabVoice Call Settings
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), user (varchar(140)), call_receiving_device (varchar(140)), greeting_message (varchar(140)), agent_busy_message (varchar(140)), agent_unavailable_message (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWarehouse
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), disabled (int(1)), warehouse_name (varchar(140)), is_group (int(1)), parent_warehouse (varchar(140)), is_rejected_warehouse (int(1)), account (varchar(140)), company (varchar(140)), email_id (varchar(140)), phone_no (varchar(140)), mobile_no (varchar(140)), address_line_1 (varchar(140)), address_line_2 (varchar(140)), city (varchar(140)), state (varchar(140)), pin (varchar(140)), warehouse_type (varchar(140)), default_in_transit_warehouse (varchar(140)), lft (int(11)), rgt (int(11)), old_parent (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWarehouse Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWarranty Claim
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), status (varchar(140)), complaint_date (date), customer (varchar(140)), serial_no (varchar(140)), complaint (longtext), item_code (varchar(140)), item_name (varchar(140)), description (text), warranty_amc_status (varchar(140)), warranty_expiry_date (date), amc_expiry_date (date), resolution_date (datetime(6)), resolved_by (varchar(140)), resolution_details (text), customer_name (varchar(140)), contact_person (varchar(140)), contact_display (text), contact_mobile (varchar(140)), contact_email (varchar(140)), territory (varchar(140)), customer_group (varchar(140)), customer_address (varchar(140)), address_display (text), service_address (text), company (varchar(140)), complaint_raised_by (varchar(140)), from_company (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWeb Form
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), route (varchar(140)), published (int(1)), doc_type (varchar(140)), module (varchar(140)), is_standard (int(1)), introduction_text (longtext), anonymous (int(1)), login_required (int(1)), apply_document_permissions (int(1)), allow_edit (int(1)), allow_multiple (int(1)), allow_delete (int(1)), allow_incomplete (int(1)), allow_comments (int(1)), allow_print (int(1)), print_format (varchar(140)), max_attachment_size (int(11)), show_attachments (int(1)), allowed_embedding_domains (text), condition_json (longtext), show_list (int(1)), list_title (varchar(140)), show_sidebar (int(1)), website_sidebar (varchar(140)), button_label (varchar(140)), banner_image (text), breadcrumbs (longtext), success_title (varchar(140)), success_url (varchar(140)), success_message (text), meta_title (varchar(140)), meta_description (text), meta_image (text), client_script (longtext), custom_css (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWeb Form Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fieldname (varchar(140)), fieldtype (varchar(140)), label (varchar(140)), allow_read_on_all_link_options (int(1)), reqd (int(1)), read_only (int(1)), show_in_filter (int(1)), hidden (int(1)), options (text), max_length (int(11)), max_value (int(11)), precision (varchar(140)), depends_on (longtext), mandatory_depends_on (longtext), read_only_depends_on (longtext), description (text), default (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWeb Form List Column
name (bigint(20)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fieldname (varchar(140)), fieldtype (varchar(140)), label (varchar(140)), options (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWeb Page
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), route (varchar(140)), dynamic_route (int(1)), published (int(1)), module (varchar(140)), content_type (varchar(140)), slideshow (varchar(140)), dynamic_template (int(1)), main_section (longtext), main_section_md (longtext), main_section_html (longtext), context_script (longtext), javascript (longtext), insert_style (int(1)), text_align (varchar(140)), css (longtext), full_width (int(1)), show_title (int(1)), start_date (datetime(6)), end_date (datetime(6)), meta_title (varchar(140)), meta_description (text), meta_image (text), show_sidebar (int(1)), website_sidebar (varchar(140)), enable_comments (int(1)), header (longtext), breadcrumbs (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWeb Page Block
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), web_template (varchar(140)), web_template_values (longtext), css_class (text), section_id (varchar(140)), add_container (int(1)), add_top_padding (int(1)), add_bottom_padding (int(1)), add_border_at_top (int(1)), add_border_at_bottom (int(1)), add_shade (int(1)), hide_block (int(1)), add_background_image (int(1)), background_image (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWeb Page View
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), path (varchar(140)), referrer (varchar(140)), browser (varchar(140)), browser_version (varchar(140)), is_unique (varchar(140)), time_zone (varchar(140)), user_agent (varchar(140)), source (varchar(140)), campaign (varchar(140)), medium (varchar(140)), visitor_id (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWeb Template
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), type (varchar(140)), standard (int(1)), module (varchar(140)), template (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWeb Template Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), fieldname (varchar(140)), fieldtype (varchar(140)), reqd (int(1)), options (text), default (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebhook
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), webhook_doctype (varchar(140)), webhook_docevent (varchar(140)), enabled (int(1)), condition (text), request_url (text), is_dynamic_url (int(1)), timeout (int(11)), background_jobs_queue (varchar(140)), request_method (varchar(140)), request_structure (varchar(140)), enable_security (int(1)), webhook_secret (text), webhook_json (longtext), preview_document (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWebhook Data
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fieldname (varchar(140)), key (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebhook Header
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), key (text), value (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebhook Request Log
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), webhook (varchar(140)), reference_document (varchar(140)), headers (longtext), data (longtext), user (varchar(140)), url (text), response (longtext), error (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWebsite Attribute
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), attribute (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebsite Filter Field
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), fieldname (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebsite Item Group
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), item_group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebsite Meta Tag
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), key (varchar(140)), value (text), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebsite Route Meta
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWebsite Route Redirect
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), source (text), target (text), redirect_http_status (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebsite Sidebar
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWebsite Sidebar Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), title (varchar(140)), route (varchar(140)), group (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebsite Slideshow
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), slideshow_name (varchar(140)), header (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWebsite Slideshow Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), image (text), heading (varchar(140)), description (text), url (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWebsite Theme
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), theme (varchar(140)), module (varchar(140)), custom (int(1)), google_font (varchar(140)), font_size (varchar(140)), font_properties (varchar(140)), button_rounded_corners (int(1)), button_shadows (int(1)), button_gradients (int(1)), primary_color (varchar(140)), text_color (varchar(140)), light_color (varchar(140)), dark_color (varchar(140)), background_color (varchar(140)), custom_overrides (longtext), custom_scss (longtext), theme_scss (longtext), theme_url (varchar(140)), js (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWebsite Theme Ignore App
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), app (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWork Order
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), naming_series (varchar(140)), status (varchar(140)), production_item (varchar(140)), item_name (varchar(140)), image (text), bom_no (varchar(140)), sales_order (varchar(140)), company (varchar(140)), qty (decimal(21,9)), material_transferred_for_manufacturing (decimal(21,9)), produced_qty (decimal(21,9)), disassembled_qty (decimal(21,9)), process_loss_qty (decimal(21,9)), project (varchar(140)), allow_alternative_item (int(1)), use_multi_level_bom (int(1)), skip_transfer (int(1)), from_wip_warehouse (int(1)), update_consumed_material_cost_in_project (int(1)), source_warehouse (varchar(140)), wip_warehouse (varchar(140)), fg_warehouse (varchar(140)), scrap_warehouse (varchar(140)), has_serial_no (int(1)), has_batch_no (int(1)), batch_size (decimal(21,9)), transfer_material_against (varchar(140)), planned_start_date (datetime(6)), planned_end_date (datetime(6)), expected_delivery_date (date), actual_start_date (datetime(6)), actual_end_date (datetime(6)), lead_time (decimal(21,9)), planned_operating_cost (decimal(21,9)), actual_operating_cost (decimal(21,9)), additional_operating_cost (decimal(21,9)), corrective_operation_cost (decimal(21,9)), total_operating_cost (decimal(21,9)), description (text), stock_uom (varchar(140)), material_request (varchar(140)), material_request_item (varchar(140)), sales_order_item (varchar(140)), production_plan (varchar(140)), production_plan_item (varchar(140)), production_plan_sub_assembly_item (varchar(140)), product_bundle_item (varchar(140)), amended_from (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), _seen (text)

## tabWork Order Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), operation (varchar(140)), item_code (varchar(140)), source_warehouse (varchar(140)), item_name (varchar(140)), description (text), allow_alternative_item (int(1)), include_item_in_manufacturing (int(1)), required_qty (decimal(21,9)), stock_uom (varchar(140)), rate (decimal(21,9)), amount (decimal(21,9)), transferred_qty (decimal(21,9)), consumed_qty (decimal(21,9)), returned_qty (decimal(21,9)), available_qty_at_source_warehouse (decimal(21,9)), available_qty_at_wip_warehouse (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWork Order Operation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), operation (varchar(140)), status (varchar(140)), completed_qty (decimal(21,9)), process_loss_qty (decimal(21,9)), bom (varchar(140)), workstation_type (varchar(140)), workstation (varchar(140)), sequence_id (int(11)), description (longtext), planned_start_time (datetime(6)), hour_rate (decimal(21,9)), time_in_mins (decimal(21,9)), planned_end_time (datetime(6)), batch_size (decimal(21,9)), planned_operating_cost (decimal(21,9)), actual_start_time (datetime(6)), actual_operation_time (decimal(21,9)), actual_end_time (datetime(6)), actual_operating_cost (decimal(21,9)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkflow
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workflow_name (varchar(140)), document_type (varchar(140)), is_active (int(1)), override_status (int(1)), send_email_alert (int(1)), workflow_state_field (varchar(140)), workflow_data (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWorkflow Action
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), status (varchar(140)), reference_name (varchar(140)), reference_doctype (varchar(140)), workflow_state (varchar(140)), completed_by_role (varchar(140)), completed_by (varchar(140)), user (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWorkflow Action Master
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workflow_action_name (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWorkflow Action Permitted Role
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), role (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkflow Document State
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), state (varchar(140)), doc_status (varchar(140)), update_field (varchar(140)), update_value (varchar(140)), is_optional_state (int(1)), avoid_status_override (int(1)), next_action_email_template (varchar(140)), allow_edit (varchar(140)), send_email (int(1)), message (text), workflow_builder_id (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkflow State
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workflow_state_name (varchar(140)), icon (varchar(140)), style (varchar(140)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWorkflow Status Permission
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), _user_tags (text), _comments (text), _assign (text), _liked_by (text), title (varchar(140)), workflow (varchar(140)), check_wdxc (int(1)), enabled (int(1))

## tabWorkflow Status Permission Item
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140)), status_name (varchar(140)), role (varchar(140)), user (varchar(140)), note (varchar(140))

## tabWorkflow Transition
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), state (varchar(140)), action (varchar(140)), next_state (varchar(140)), allowed (varchar(140)), allow_self_approval (int(1)), send_email_to_creator (int(1)), condition (longtext), workflow_builder_id (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkspace
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), label (varchar(140)), title (varchar(140)), sequence_id (decimal(21,9)), for_user (varchar(140)), parent_page (varchar(140)), module (varchar(140)), icon (varchar(140)), indicator_color (varchar(140)), restrict_to_domain (varchar(140)), hide_custom (int(1)), public (int(1)), is_hidden (int(1)), content (longtext), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWorkspace Chart
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), chart_name (varchar(140)), label (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkspace Custom Block
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), custom_block_name (varchar(140)), label (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkspace Link
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), type (varchar(140)), label (varchar(140)), icon (varchar(140)), description (longtext), hidden (int(1)), link_type (varchar(140)), link_to (varchar(140)), report_ref_doctype (varchar(140)), dependencies (varchar(140)), only_for (varchar(140)), onboard (int(1)), is_query_report (int(1)), link_count (int(11)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkspace Number Card
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), number_card_name (varchar(140)), label (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkspace Quick List
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), document_type (varchar(140)), label (varchar(140)), quick_list_filter (longtext), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkspace Shortcut
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), type (varchar(140)), link_to (varchar(140)), url (varchar(140)), doc_view (varchar(140)), kanban_board (varchar(140)), label (varchar(140)), icon (varchar(140)), restrict_to_domain (varchar(140)), report_ref_doctype (varchar(140)), stats_filter (longtext), color (varchar(140)), format (varchar(140)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## tabWorkstation
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workstation_name (varchar(140)), workstation_type (varchar(140)), plant_floor (varchar(140)), production_capacity (int(11)), warehouse (varchar(140)), status (varchar(140)), on_status_image (text), off_status_image (text), hour_rate_electricity (decimal(21,9)), hour_rate_consumable (decimal(21,9)), hour_rate_rent (decimal(21,9)), hour_rate_labour (decimal(21,9)), hour_rate (decimal(21,9)), description (text), holiday_list (varchar(140)), total_working_hours (decimal(21,9)), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWorkstation Type
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), workstation_type (varchar(140)), hour_rate_electricity (decimal(21,9)), hour_rate_consumable (decimal(21,9)), hour_rate_rent (decimal(21,9)), hour_rate_labour (decimal(21,9)), hour_rate (decimal(21,9)), description (text), _user_tags (text), _comments (text), _assign (text), _liked_by (text)

## tabWorkstation Working Hour
name (varchar(140)), creation (datetime(6)), modified (datetime(6)), modified_by (varchar(140)), owner (varchar(140)), docstatus (int(1)), idx (int(8)), start_time (time(6)), hours (decimal(21,9)), end_time (time(6)), enabled (int(1)), parent (varchar(140)), parentfield (varchar(140)), parenttype (varchar(140))

## web_form_list_column_id_seq
next_not_cached_value (bigint(21)), minimum_value (bigint(21)), maximum_value (bigint(21)), start_value (bigint(21)), increment (bigint(21)), cache_size (bigint(21) unsigned), cycle_option (tinyint(1) unsigned), cycle_count (bigint(21))

## __Auth
(columns omitted)

## __global_search
doctype (varchar(100)), name (varchar(140)), title (varchar(140)), content (text), route (varchar(140)), published (int(1))

## __UserSettings
user (varchar(180)), doctype (varchar(180)), data (text)
