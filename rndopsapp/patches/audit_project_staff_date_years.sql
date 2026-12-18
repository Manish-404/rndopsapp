-- Read-only audit: every Project Staff date outside 2000..2100.
-- Run against a site database before applying
-- patches/fix_known_project_staff_date_years.sql.
SELECT doctype, record_name, fieldname, date_value, record_parent
FROM (
	SELECT 'Project Staff Extension' AS doctype, e.name AS record_name,
		v.fieldname, v.date_value, NULL AS record_parent
	FROM `tabProject Staff Extension` e
	JOIN (
		SELECT name, 'ex_doj' AS fieldname, ex_doj AS date_value FROM `tabProject Staff Extension`
		UNION ALL SELECT name, 'ex_date_of_expiry', ex_date_of_expiry FROM `tabProject Staff Extension`
		UNION ALL SELECT name, 'ex_last_ex_date', ex_last_ex_date FROM `tabProject Staff Extension`
		UNION ALL SELECT name, 'ex_computed_new_joining_date', ex_computed_new_joining_date FROM `tabProject Staff Extension`
		UNION ALL SELECT name, 'ex_computed_new_completion_date', ex_computed_new_completion_date FROM `tabProject Staff Extension`
		UNION ALL SELECT name, 'ex_final_new_joining_date', ex_final_new_joining_date FROM `tabProject Staff Extension`
		UNION ALL SELECT name, 'ex_final_new_completion_date', ex_final_new_completion_date FROM `tabProject Staff Extension`
	) v ON v.name = e.name
	WHERE v.date_value IS NOT NULL AND (YEAR(v.date_value) < 2000 OR YEAR(v.date_value) > 2100)

	UNION ALL
	SELECT 'Project Staff Details', p.name, v.fieldname, v.date_value, NULL
	FROM `tabProject Staff Details` p
	JOIN (
		SELECT name, 'ps_joining_date' AS fieldname, ps_joining_date AS date_value FROM `tabProject Staff Details`
		UNION ALL SELECT name, 'ps_term_completion_date', ps_term_completion_date FROM `tabProject Staff Details`
	) v ON v.name = p.name
	WHERE v.date_value IS NOT NULL AND (YEAR(v.date_value) < 2000 OR YEAR(v.date_value) > 2100)

	UNION ALL
	SELECT 'Project Staff Tenure Details', t.name, v.fieldname, v.date_value, t.parent
	FROM `tabProject Staff Tenure Details` t
	JOIN (
		SELECT name, 'pstd_joining_date' AS fieldname, pstd_joining_date AS date_value FROM `tabProject Staff Tenure Details`
		UNION ALL SELECT name, 'pstd_term_completion_date', pstd_term_completion_date FROM `tabProject Staff Tenure Details`
	) v ON v.name = t.name
	WHERE v.date_value IS NOT NULL AND (YEAR(v.date_value) < 2000 OR YEAR(v.date_value) > 2100)
) audit_rows
ORDER BY doctype, record_name, fieldname;
