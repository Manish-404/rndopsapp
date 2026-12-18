-- Least-privilege account for `rndopsapp.legacy.db_source`.
--
-- Exists so the legacy servers' root credentials never have to be written into
-- site_config.json. The app only ever reads `vw_project_summary`, so that view is the
-- only thing granted. Because the view is SQL SECURITY DEFINER (the MySQL default),
-- this account reaches the underlying tables through the view's definer without holding
-- any rights on them itself -- verified: SELECT on `login_information` and every other
-- base table is refused with error 1142.
--
-- Run once per legacy server, as root, AFTER vw_project_summary.sql has been applied:
--
--     mysql -h <host> -P <port> -u root -p < grant_legacy_reader.sql
--
-- Change the password below before running, and keep it in step with `legacy_db_sources`
-- in site_config.json.
--
-- Host patterns: the development bench runs in WSL and connects from a 172.x NAT address
-- that changes when WSL restarts, hence the wildcard over that private range. On the
-- production servers, replace '172.%' with the Pragati application server's own address
-- and drop the pattern entirely.

CREATE USER IF NOT EXISTS 'pragati_legacy'@'172.%'     IDENTIFIED BY '<SET_PASSWORD>';
CREATE USER IF NOT EXISTS 'pragati_legacy'@'localhost' IDENTIFIED BY '<SET_PASSWORD>';
CREATE USER IF NOT EXISTS 'pragati_legacy'@'127.0.0.1' IDENTIFIED BY '<SET_PASSWORD>';

GRANT SELECT ON rndautomation.vw_project_summary        TO 'pragati_legacy'@'172.%';
GRANT SELECT ON rndautomation.vw_project_summary        TO 'pragati_legacy'@'localhost';
GRANT SELECT ON rndautomation.vw_project_summary        TO 'pragati_legacy'@'127.0.0.1';

GRANT SELECT ON rndautomation_rndops.vw_project_summary TO 'pragati_legacy'@'172.%';
GRANT SELECT ON rndautomation_rndops.vw_project_summary TO 'pragati_legacy'@'localhost';
GRANT SELECT ON rndautomation_rndops.vw_project_summary TO 'pragati_legacy'@'127.0.0.1';

FLUSH PRIVILEGES;

-- To reverse:
--   DROP USER 'pragati_legacy'@'172.%', 'pragati_legacy'@'localhost', 'pragati_legacy'@'127.0.0.1';
