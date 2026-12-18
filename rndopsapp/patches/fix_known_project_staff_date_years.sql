-- Production cleanup proposal. Human review required before execution.
-- Each update is idempotent and restricted to records/values found in the
-- approved audit. This script deliberately enumerates only the known rows.
START TRANSACTION;

UPDATE `tabProject Staff Details`
SET ps_joining_date = '2026-10-17'
WHERE name = '1j3a8fao1v' AND ps_joining_date = '0216-10-17';

UPDATE `tabProject Staff Tenure Details`
SET pstd_joining_date = '2026-10-17'
WHERE name = 'pp8tp5h473' AND parent = '1j3a8fao1v'
	AND pstd_joining_date = '0216-10-17';

UPDATE `tabProject Staff Extension`
SET ex_computed_new_completion_date = '2027-02-09'
WHERE name = 'qonnua77a5' AND ex_computed_new_completion_date = '0207-02-09';

UPDATE `tabProject Staff Extension`
SET ex_computed_new_joining_date = '2026-09-10'
WHERE name = 'qonnua77a5' AND ex_computed_new_joining_date = '0206-09-10';

UPDATE `tabProject Staff Extension`
SET ex_date_of_expiry = '2026-09-09'
WHERE name = 'qonnua77a5' AND ex_date_of_expiry = '0206-09-09';

UPDATE `tabProject Staff Extension`
SET ex_final_new_completion_date = '2027-02-09'
WHERE name = 'qonnua77a5' AND ex_final_new_completion_date = '0207-02-09';

UPDATE `tabProject Staff Extension`
SET ex_final_new_joining_date = '2026-09-10'
WHERE name = 'qonnua77a5' AND ex_final_new_joining_date = '0206-09-10';

-- Review affected-row counts, then COMMIT or ROLLBACK manually.
-- COMMIT;
-- ROLLBACK;
