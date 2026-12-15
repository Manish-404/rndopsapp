# Legacy Records: automatic mapping refresh

`rndopsapp/legacy/auto_mapping.py` regenerates the three workbooks the legacy importer
reads, then imports them. It does this on the server, on a schedule, so nobody has to run
the desktop scripts (`generate_final_excels.py`, `generate_pragati_migration_mapping.py`)
or `bench import-legacy-mapping` by hand after new Excel files arrive.

| Workbook | Built from |
|---|---|
| `PROJECT_Excel_Info.xlsx` | walking the Proman tree (`.../PROJECT`) |
| `RNDOPS_PROJECTS_REMOTE_Excel_Info.xlsx` | walking the R&D OPS tree (`.../RNDOPS_PROJECTS_REMOTE/PROJECT`) |
| `Pragati_Migration_Mapping.xlsx` | old projects matched to `Project Registration` on exact title |

The output columns and matching rules are the same as the desktop scripts: exact title,
PI employee id as the tie-breaker, one-to-one assignment, and cancelled/rejected projects
dropped. See [`legacy_project_excel.md`](legacy_project_excel.md) for the matching rules.

## When it runs

- **Every 30 minutes** (`scheduler_events` cron in `hooks.py`). A tick only starts a run when
  the Excel trees changed (file count, newest mtime or total size), when `Project Registration`
  changed, or when the last successful run is 24 hours old. Otherwise the tick costs one
  directory walk.
- **After an upload.** The staff upload tool should call
  `rndopsapp.legacy.auto_mapping.queue_refresh()` once it has written the file. Calls made
  while a run is already queued collapse into that one run (`job_id` with `deduplicate`).
- **By hand:**

  ```bash
  bench --site <site> generate-legacy-mapping                 # run now if anything changed
  bench --site <site> generate-legacy-mapping --force         # run now regardless
  bench --site <site> generate-legacy-mapping --no-import     # workbooks only
  bench --site <site> generate-legacy-mapping --dry-run --out-dir /tmp/legacy_dry
  ```

  `--dry-run` writes to a scratch folder and dry-runs the import; the live workbooks and the
  database are not touched.

- **From the portal (System Manager):** `rndopsapp.legacy.auto_mapping.refresh_legacy_mapping`
  queues a run, and `get_refresh_status` returns the last run's time, stats and error.

Runs go to the `long` queue with a 30-minute timeout, so a `long` worker must be running.
A file lock in the import folder stops two runs from overlapping.

## Where the old projects come from

| Situation | Old-project list |
|---|---|
| `legacy_db_sources` configured and reachable | read live from `vw_project_summary` in each old database |
| database not configured or down | the previous `Pragati_Migration_Mapping.xlsx` (or `_updated.xlsx`) in the import folder |
| neither | the run stops with an error and changes nothing |

Without the databases, the Pragati side (new registrations, renumbered projects) is still
refreshed on every run. The cancelled/rejected filter on the file index is skipped, with a
warning. With the databases, the run keeps the Approved row of a project number first, then
the longest title, then the **latest verdict date**. The desktop script used `applyDate` for
that last step, and the view does not expose `applyDate`.

## Configuration (`site_config.json`)

```json
{
  "legacy_import_dir": "/home/prornd/pragati_EXCEL_migration",
  "legacy_file_backend": "local",
  "legacy_file_sources": {
    "Proman":  {"root": "/home/prornd/pragati_EXCEL_migration/PROJECT"},
    "R&D OPS": {"root": "/home/prornd/pragati_EXCEL_migration/RNDOPS_PROJECTS_REMOTE/PROJECT"}
  },
  "legacy_db_sources": {
    "Proman":  {"host": "...", "port": 3306, "user": "pragati_legacy", "password": "...", "database": "rndautomation"},
    "R&D OPS": {"host": "...", "port": 3306, "user": "pragati_legacy", "password": "...", "database": "rndautomation_rndops"}
  },
  "legacy_auto_refresh": 1
}
```

- Both `root`s **must be folders named `PROJECT`**. The importer stores every file's path
  relative to its last `/PROJECT/` segment, and the run refuses to start if a root is named
  anything else.
- `legacy_db_sources` is optional. It is the read-only account from
  `sql/grant_legacy_reader.sql`, on databases that have `sql/vw_project_summary.sql` applied.
- `legacy_scan_roots` (optional) overrides the folder to scan for one system when its files
  are served over HTTP (`legacy_file_backend: "http"`). Without a local folder, that system's
  existing index workbook is kept as it is.
- `legacy_auto_refresh: 0` switches the scheduled run off. Manual runs still work.

## Where uploaded files must go

`<root>/<DEPARTMENT>/<INITIALS>_<EMPID>/<file>.xls`. The project number must appear in the
file name (`xEEESPNISRO01237xRDK003.xls`; suffixes like `-reconciled` are fine). A file
placed directly in `PROJECT/` cannot be served and is reported as a warning. A file with no
recognisable project number is indexed but never matched to a project.

## Files the run keeps in the import folder

| File | Purpose |
|---|---|
| `_history/` | the previous 3 versions of each workbook, copied before each overwrite |
| `.legacy_auto_refresh.json` | last success, change signature, stats, last error |
| `.legacy_auto_refresh.lock` | run lock |

The bench user needs **read** access to both trees and **write** access to the import folder.
