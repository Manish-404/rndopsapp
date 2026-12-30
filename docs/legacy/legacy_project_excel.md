# Legacy Project Excel (Proman / R&D OPS)

How old project spreadsheets from the two pre-Pragati systems are indexed, matched to
their project records, and served to PIs.

Code lives in [`rndopsapp/legacy/`](../../rndopsapp/legacy/).

---

## 1. The legacy project number

Every legacy Excel file carries the project number in its name. It is a fixed-slot code:

```
xxCECNLxBEL00222xxAD426
└──┘└─┘└──┘└───┘└──┘└─┘
 │   │   │    │    │   └─ serial       3  per-PI running number
 │   │   │    │    └───── PI initials 3-4
 │   │   │    └────────── employee id  5  zero-padded
 │   │   └─────────────── agency       4
 │   └─────────────────── type         3
 └─────────────────────── department   4
```

A lowercase `x` (stored uppercase) is **padding** inside a slot, not data: `xxCE` is the
Civil Engineering department, `xBEL` is agency `BEL`, `xxAD` is PI initials `AD`.

Total length is 23, or **22 when the PI initials are 3 characters** — 45 of the ~3,500
indexed codes. Anything that parses the code must therefore anchor the trailing slots to
the *end* of the string, never count forward from the left. That is what
[`decode_project_code`](../../rndopsapp/legacy/importer.py) does.

### Type codes seen in the data

| Code | Meaning | Code | Meaning |
|---|---|---|---|
| `SPN` | Sponsored research | `STC` | Short-term course |
| `ICN` | Industrial consultancy | `OET` | Training |
| `CNL` | Consultancy | `OEW` / `OEC` / `OEM` / `OES` | Workshop / Conference / Meeting / Seminar |
| `SUG` | Start-up grant | `TOT` | Transfer of technology |
| `PDR` | Post-doctoral | `ISP` | Industry-sponsored project |

### Known limitation: slot overflow

A few legacy codes overflow a slot — a 5-character department (`CHEME…`) or agency
(`…xMOCP…`). `CODE_RE` can only match those by sliding one character right, which shifts
every slot *ahead of* the employee id. Measured across both legacy databases: **16 of
3,935** codes shift, plus ~8 whose `type_code` ends up nonsense (`PNX`, `CNX`, `DRX`).

This is deliberately **not** corrected: `extract_code` has always matched this way on
*both* sides of the join, so the shift is self-consistent and the join still works.
Crucially the regex pins its two digit groups, so **`emp_id` and `serial` are correct in
every case** — which is exactly why matching keys on those two, and the alphabetic slots
are treated as display-only.

---

## 2. Where the data comes from

Two independent sources, stitched together per legacy system:

| Source | Provides | Module |
|---|---|---|
| Index workbooks → `Legacy File Index` | the Excel files themselves | [`importer.py`](../../rndopsapp/legacy/importer.py) |
| `vw_project_summary` in each legacy MySQL | title, agency, dates, amount, status | [`db_source.py`](../../rndopsapp/legacy/db_source.py) |
| The legacy file tree (local dir or Tomcat HTTP) | the file bytes | [`file_source.py`](../../rndopsapp/legacy/file_source.py) |

All three are configured from `site_config.json` (`legacy_file_sources`,
`legacy_db_sources`, `legacy_import_dir`) — moving from a developer's local MySQL to the
production servers is a config edit, no code change.

The three input workbooks are produced by a **separate toolset**, not by this app:
`D:\Office Work\merging_excel_2_pi_on_pragati_empInitials\` —
`generate_final_excels.py` (scans the file trees) and
`generate_pragati_migration_mapping.py` (matches old projects to Pragati ones). Both
carry their own copy of `decode_project_code`; **keep them in step with this app's.**

---

## 3. Matching files to project records

Joining on the full project code alone leaves roughly a third of the files untitled: the
file name and the database disagree on the padding slots often enough that the exact join
misses. So the match is tiered, most specific first:

1. exact project code
2. `(department, employee id, serial)`
3. `(employee id, serial)`

A fallback key is used **only when it identifies exactly one project**
([`build_fallback_index`](../../rndopsapp/legacy/importer.py)). `(employee id, serial)`
is ambiguous for 71 Proman and 45 R&D OPS codes; those are refused rather than guessed,
because attaching a spreadsheet to the wrong project is worse than showing it untitled.

Measured effect:

| System | Indexed codes | Exact join | Recovered by fallback | Still untitled |
|---|---:|---:|---:|---:|
| Proman | 1,318 | 1,110 | 61 | 147 |
| R&D OPS | 1,906 | 838 | 159 | 909 |

**The remaining ~1,050 are not a matching bug.** Those projects have no row in either
legacy database at all — most of the R&D OPS tree predates its database. No matching
strategy can produce a title for them; they list with their files and no metadata, which
is the intended degraded behaviour.

---

## 4. Cancelled and rejected projects

`EXCLUDED_LEGACY_STATUSES` in [`db_source.py`](../../rndopsapp/legacy/db_source.py) is
exactly `{"Cancelled", "Rejected"}`. Deliberately *not* included:

- `Canceling` — a cancellation still in flight; the project is still live.
- `Rejected Extension` — only an extension request was rejected.

A project number can carry several rows (a resubmission after a cancellation is a new row
against the same number), so a code is dropped **only when every one of its rows is
dead** — see `excluded_project_codes`.

The filter is applied in two places, on purpose:

- **At import**, in `rebuild_file_index` — so every consumer of `Legacy File Index`
  inherits it. Reported as `index_skipped_cancelled_rejected`.
- **At read time**, in `my_api._collect` — because the databases are queried live, and a
  project's status can change after the last import.

If a legacy database is unreachable at import time the filter is skipped with a warning
rather than failing the import; the read-time filter still covers the page.

---

## 5. The two endpoints

| Page | Module | Gated on | Reaches |
|---|---|---|---|
| Legacy Records tab on a project | [`api.py`](../../rndopsapp/legacy/api.py) | Project Registration read permission | only projects migrated into Pragati (via `Legacy Project Mapping`) |
| My Old Project Excel | [`my_api.py`](../../rndopsapp/legacy/my_api.py) | the caller's own employee id, plus their e-mail local part when they log in on an IITG mail domain | any legacy project the user was PI on, migrated or not |

Both refuse any `rel_path` that is not in the caller's own listing, so neither can be used
to read arbitrary files off the legacy servers.

The e-mail clause only widens the employee-id match. It applies when the login is on an
IITG mail domain (`db_source.IITG_MAIL_DOMAINS`) and the legacy `piEmail` is a bare
username or on one of those domains, so a `ravi@gmail.com` login never matches a legacy
`ravi`.

`my_api` caches its listing per user for 15 minutes (`CACHE_PREFIX` / `CACHE_TTL`); bump
`CACHE_PREFIX` whenever the payload shape or filtering changes, and call
`clear_my_legacy_cache` after a fresh import.

### What a parsed workbook contains

`get_legacy_file_data` and `get_my_legacy_file_data` return `file_name`, `source_system`,
`size`, `sheet_count` and `sheets` (`name`, `rows`, `truncated`, `column_count`), all built by
[`workbook.py`](../../rndopsapp/legacy/workbook.py). The page adds these rows into money
totals, so it has to know when something is missing:

- An Excel error cell is the text `#ERR:` plus the error, e.g. `#ERR:#REF!`.
- At most 500 rows and 40 columns of 20 worksheets are sent.
- `truncated` is true when any non-blank cell of that sheet was left out by those limits.
- `sheet_count` counts every worksheet in the file; above `len(sheets)` means some were not sent.
  Chart and macro sheets are not counted.

Parsed rows are not cached; only the `my_api` project listing is.

---

## 6. Running the import

```bash
# Paths default to `legacy_import_dir` in site_config.json when omitted.
bench --site prornd.local import-legacy-mapping --dry-run
bench --site prornd.local import-legacy-mapping
```

`Legacy File Index` and `Legacy Project Mapping` are both replaced wholesale — the
workbooks are the source of truth, and a regenerated mapping that drops a project should
drop its record too. A dry run skips the index rebuild and the stale-record prune.

Stats worth reading in the output:

| Key | Meaning |
|---|---|
| `index_rows` | rows written to `Legacy File Index` |
| `index_skipped_cancelled_rejected` | files dropped for a dead project |
| `index_skipped_unparseable_code` | files whose name yielded no valid code |
| `with_files_via_fallback` | mappings whose files were found only by a fallback key |
| `without_files` | migrated projects with no legacy spreadsheet at all |
| `removed_stale` | mappings the regenerated workbook no longer confirms |
