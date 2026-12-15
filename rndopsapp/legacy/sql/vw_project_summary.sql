-- One row per legacy project, in the shape `rndopsapp.legacy.db_source` expects.
--
-- Apply this UNCHANGED to both legacy schemas -- Proman and R&D OPS carry the same
-- table and column names for everything used here:
--
--     mysql -h <host> -P <port> -u <user> -p rndautomation        < vw_project_summary.sql
--     mysql -h <host> -P <port> -u <user> -p rndautomation_rndops < vw_project_summary.sql
--
-- The view is the contract between the two old systems and Pragati: db_source.py only
-- ever selects from `vw_project_summary`, so a schema that drifts is absorbed here
-- rather than in Python.
--
-- Three things the underlying tables get wrong, corrected below:
--
--   * Dates are varchar in mixed formats -- `sanctionLetterDate` is dd-mm-yyyy while
--     `verdictDate` is a yyyy-mm-dd datetime. Both are coerced to real DATEs, NULL when
--     unparseable, so callers can sort and compare them.
--   * `totalSanctionedAmount` is varchar and occasionally holds junk; CAST yields NULL
--     rather than raising.
--   * Co-PI names carry embedded double/triple spaces ("Amaresh   Dalal"), collapsed here.
--
-- Co-PI e-mail is a bare username ("vinayak") in ~93% of rows, so it is exposed for
-- display only -- never match a user against it.

CREATE OR REPLACE VIEW vw_project_summary AS
SELECT
    p.refNum,

    -- Join keys. projectNumber is the 23-char legacy code (4 dept + 3 category +
    -- 4 agency + 5 employee id + 3-4 initials + 3 serial) that also names the Excel
    -- files, so it is what `Legacy File Index` is matched on. empId is how a PI is
    -- identified -- piEmail is too dirty to rely on.
    p.projectNumber,
    p.empId,

    p.projectTitle,

    -- PI Details
    p.piName,
    p.piEmail,

    -- Co-PI Details. Correlated subqueries rather than a GROUP BY so the view does not
    -- depend on ONLY_FULL_GROUP_BY being absent from sql_mode on the target server.
    (
        SELECT GROUP_CONCAT(
                   DISTINCT REGEXP_REPLACE(TRIM(c.coPIName), '[[:space:]]+', ' ')
                   ORDER BY c.id SEPARATOR ', '
               )
        FROM project_copi_details c
        WHERE c.refNum = p.refNum AND TRIM(COALESCE(c.coPIName, '')) <> ''
    ) AS coPIName,

    (
        SELECT GROUP_CONCAT(DISTINCT TRIM(c.coPIEmailId) ORDER BY c.id SEPARATOR ', ')
        FROM project_copi_details c
        WHERE c.refNum = p.refNum AND TRIM(COALESCE(c.coPIEmailId, '')) <> ''
    ) AS coPIEmailId,

    -- Project Details
    p.projectScheme,
    p.sanctionLetterNo,
    COALESCE(
        STR_TO_DATE(p.sanctionLetterDate, '%d-%m-%Y'),
        STR_TO_DATE(p.sanctionLetterDate, '%Y-%m-%d')
    ) AS sanctionLetterDate,
    p.projectCategory,
    p.otherProjectCategory,

    -- The projects themselves have no "type" column; the funding agency's type is the
    -- only classification available.
    fa.type AS projectType,

    -- Administrative Details. deptId/fundingAgencyId are foreign keys, resolved to the
    -- names the UI actually shows.
    d.deptName AS department,
    d.deptInitials AS departmentInitials,
    fa.name AS fundingAgency,

    -- Dates
    COALESCE(
        STR_TO_DATE(p.verdictDate, '%Y-%m-%d %H:%i:%s'),
        STR_TO_DATE(p.verdictDate, '%Y-%m-%d'),
        STR_TO_DATE(p.verdictDate, '%d-%m-%Y')
    ) AS verdictDate,
    COALESCE(
        STR_TO_DATE(p.completionDate, '%Y-%m-%d'),
        STR_TO_DATE(p.completionDate, '%d-%m-%Y')
    ) AS completionDate,

    -- Financial
    CAST(NULLIF(TRIM(COALESCE(p.totalSanctionedAmount, '')), '') AS DECIMAL(18, 2))
        AS totalSanctionedAmount,

    -- Status
    p.status AS projectStatus

FROM project_registration p

LEFT JOIN departments d
    ON d.deptId = p.deptId

LEFT JOIN funding_agencies fa
    ON fa.id = p.fundingAgencyId;
