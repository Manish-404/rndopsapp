# My Work: pending and completed records for R&D staff

Code: `rndopsapp/rndopsapp/work_intelligence.py`

The endpoints show an R&D staff user their pending and completed records, grouped
by the forms that user actually works on. No person or form is listed in code.

- Read-only: ERP records are never changed.
- Roles decide what a user may see. Tiers sort records, and the pending list
  shows only the usual tiers unless others are asked for.
- The existing Task Registry is unchanged.

## 1. API

Base path: `/api/method/rndopsapp.rndopsapp.work_intelligence.`

All endpoints need a logged-in user with `staff, RnD` or an `RnD ...` role
(`get_staff_modules` also allows System Managers).
Frappe wraps every response in `message`.

### 1.1 `get_my_work`: documents to list

```
GET get_my_work?status=pending&page=1&page_size=50
```

| Parameter | Values | Default |
|---|---|---|
| `status` | `pending`, `completed`, `all` | `pending` |
| `page` | starts at 1 | 1 |
| `page_size` | 1 to 100 | 50 |
| `tier` | `primary`, `secondary`, `occasional`, `unclaimed`, `eligible`; several separated by commas; or `all` | pending: `primary,secondary` (all tiers if `form` is given); completed: all |
| `form` | a form name | all |
| `days` | completed only: acted on in the last N days; `0` means all | 365 |
| `user` | another user's work; System Manager only | logged-in user |

Response (values are examples):

```json
{
  "message": {
    "status": "success",
    "user": "staff@example.com",
    "history_updated_at": "2026-11-30 10:46:03",
    "forms": [
      {"form": "Selection Committee Report", "category": "HR / Staff", "tier": "primary",
       "applications": 43, "user_share": 0.157, "form_share": 0.459, "confidence": 0.9,
       "first_activity": "2026-05-06 11:00:00", "last_activity": "2026-11-06 16:00:00"}
    ],
    "pending": {
      "total_count": 94,
      "page": 1,
      "page_size": 50,
      "total_pages": 2,
      "has_next": true,
      "tiers": ["primary", "secondary"],
      "counts_by_tier": {"primary": 94, "secondary": 0, "occasional": 492,
                         "unclaimed": 46, "eligible": 261},
      "counts_by_queue": {"action_needed": 94, "follow_up": 0},
      "records": [
        {
          "form": "Selection Committee Report",
          "name": "abc123",
          "title": "abc123",
          "state": "Pending Staff Approval",
          "docstatus": 0,
          "owner": "applicant@example.com",
          "owner_name": "Applicant Name",
          "creation": "2026-05-13 15:06:49",
          "modified": "2026-05-13 15:16:52",
          "project_number": "XXXX",
          "queue": "action_needed",
          "actions": ["Forward", "Put Back"],
          "tier": "primary",
          "category": "HR / Staff"
        }
      ]
    }
  }
}
```

`status=completed` returns a `completed` block with the same paging fields and
`days`. Its records have `last_action_by_user` and no `queue` or `actions`.
With `status=all`, `page` applies to both blocks.

#### Default list and other work

Without `tier` or `form`, pending lists only the user's `primary` and
`secondary` records. `total_count` and `counts_by_queue` describe the listed
records; `counts_by_tier` covers every tier. Offer the rest separately, for
example as an "Other work I can act on" tab:

```
GET get_my_work?tier=occasional,unclaimed,eligible
```

A user with no primary or secondary form gets an empty default list, so show that
tab in this case too. Completed lists everything the user handled.

#### Record fields

| Field | Meaning |
|---|---|
| `form`, `name` | doctype and record ID; use both to open the record and as the list key |
| `title` | the form's title field, else project title, project name, applicant name, else the ID |
| `state`, `docstatus` | current workflow state |
| `owner`, `owner_name` | who created it |
| `creation`, `modified` | timestamps |
| `project_no`, `project_number`, `project_title`, `project_name`, `applicant_name` | present only when the form has the field and it is filled |
| `queue` | pending only: `action_needed` or `follow_up` |
| `actions` | pending only: workflow actions the user's roles have at this state. Check them again on the record page before showing buttons |
| `last_action_by_user` | completed only |
| `tier`, `category` | the user's tier for the form, and the form's category |

#### Order

- Pending: tier, then `action_needed` before `follow_up`, then longest waiting.
- Completed: newest action first.

#### Frontend example

```js
async function loadMyWork({ status = "pending", page = 1, tier, form } = {}) {
  const params = new URLSearchParams({ status, page, page_size: 50 });
  if (tier) params.set("tier", tier);
  if (form) params.set("form", form);
  const res = await fetch(
    `/api/method/rndopsapp.rndopsapp.work_intelligence.get_my_work?${params}`,
    { credentials: "include", headers: { Accept: "application/json" } }
  );
  if (!res.ok) throw new Error(`get_my_work failed: ${res.status}`);
  const { message } = await res.json();
  return message[status]; // { total_count, total_pages, has_next, records, ... }
}
```

Load the next page while `has_next` is true. Records can move between pages when
someone acts on them, so reset to page 1 after an action and de-duplicate by
`form` + `name` if you append pages.

### 1.2 `get_my_work_modules`: metadata only

```
GET get_my_work_modules
```

Returns the modules (form names) the user usually works on: primary and
secondary tiers. `include_all=1` adds the others. `user` works as above.

```json
{
  "message": {
    "status": "success",
    "user": "staff@example.com",
    "history_updated_at": "2026-11-30 10:46:03",
    "total_count": 1,
    "module_names": ["Selection Committee Report"],
    "modules": [
      {"module_name": "Selection Committee Report", "category": "HR / Staff",
       "tier": "primary", "applications": 43, "user_share": 0.157,
       "form_share": 0.459, "confidence": 0.9,
       "first_activity": "2026-05-06 11:00:00", "last_activity": "2026-11-06 16:00:00"}
    ]
  }
}
```

A user with little history can get an empty list.

### 1.3 `get_staff_modules`: who deals with what

```
GET get_staff_modules
GET get_staff_modules?module=Reimbursement
```

| Parameter | Values | Default |
|---|---|---|
| `module` | a form name: only that module and its staff | all |
| `include_all` | `1` also lists forms handled only occasionally | 0 |

Lists every enabled R&D staff user, with the modules they have handled as
primary or secondary, and the same data grouped by module. A user with no such
module appears with empty lists (left out when `module` is given). Role
permission alone never lists a module. Not paged. It reads only the cached
history, so it reflects the last midnight refresh.

```json
{
  "message": {
    "status": "success",
    "history_updated_at": "2026-11-30 10:46:03",
    "total_count": 1,
    "staff": [
      {"name": "Staff Name", "email": "staff@example.com",
       "module_names": ["Reimbursement"],
       "modules": [
         {"module_name": "Reimbursement", "category": "Financial", "tier": "primary",
          "applications": 244, "user_share": 0.922, "form_share": 0.895,
          "confidence": 0.98, "first_activity": "2025-12-18 15:05:34",
          "last_activity": "2026-11-18 17:24:05"}
       ]}
    ],
    "modules": [
      {"module_name": "Reimbursement", "category": "Financial", "total_staff": 1,
       "staff": [
         {"name": "Staff Name", "email": "staff@example.com", "tier": "primary",
          "applications": 244, "form_share": 0.895,
          "last_activity": "2026-11-18 17:24:05"}
       ]}
    ]
  }
}
```

### Errors

| Case | Result |
|---|---|
| Not logged in, no R&D staff role, or another user's work without System Manager | HTTP 403 |
| Unknown `status`, `tier`, `form`, `module` or user | validation error (HTTP 417) |

## 2. How it works

### 2.1 History

A user "handled" a record if they moved it through a workflow step. Four sources
are combined and each record counts once per user:

| Source | Filter |
|---|---|
| `Staff Activity Log` | all rows |
| `Workflow Action` | `status = Completed` |
| `Version` | changes mentioning `workflow_state` |
| `Comment` | `comment_type = Workflow` |

Tiers use the last 365 days.

### 2.2 Tiers

Each handled record has a weight that halves every 60 days. For a user and a form:

- `user_share`: part of the user's total weight that is on this form
- `form_share`: part of the form's total weight (all R&D staff) that is this user's
- `confidence`: `n / (n + 5)`, where `n` is records handled

| Tier | Rule |
|---|---|
| `primary` | at least 3 records, and `user_share` ≥ 0.10 or `form_share` ≥ 0.15 |
| `secondary` | at least 3 records, below both primary shares, and `user_share` ≥ 0.02 |
| `occasional` | any other handled form: 1 or 2 records, or a very small share |
| `eligible` | the role allows it, never handled |
| `unclaimed` | replaces `occasional` and `eligible` when no primary user of the form has had any activity in 14 days, or the form has no primary user |

The limits are constants at the top of the module.

### 2.3 Pending

A record is pending for a user when its current state has a transition for one of
the user's R&D staff roles. Also:

- `Draft` and cancelled records are excluded.
- The workflow's self-approval setting and transition conditions are applied.
- It is a shared queue: the same record can appear for several users.

`follow_up` marks states where records normally stay: the name does not start
with "Pending", at least 10 records are involved, and under 20% moved on.
Everything else is `action_needed`.

### 2.4 New forms

Any form with an active workflow is picked up. The category comes from
`TRACKED_DOCTYPES` in `activity_logger.py`; other forms show `Uncategorised`.
A new form is `unclaimed` until someone becomes primary for it.

After adding a workflow:

1. Add its index:
   `bench --site <site> execute rndopsapp.patchs.add_work_intelligence_indexes.execute`
2. Optionally refresh at once:
   `bench --site <site> execute rndopsapp.rndopsapp.work_intelligence.refresh_snapshot`

Otherwise it appears in tiers after the next midnight refresh. Pending records show
immediately under `tier=all` or the other tiers.

## 3. Implementation

| Part | File |
|---|---|
| Endpoints and logic | `rndopsapp/rndopsapp/work_intelligence.py` |
| Indexes | `rndopsapp/patchs/add_work_intelligence_indexes.py`, listed in `patches.txt` |
| Midnight refresh | `scheduler_events` cron `0 0 * * *` in `rndopsapp/hooks.py` |

| Function | Does |
|---|---|
| `get_my_work`, `get_my_work_modules`, `get_staff_modules` | endpoints |
| `_resolve_user`, `_staff_roles` | access checks |
| `_active_workflows`, `_role_steps` | forms and the steps the roles allow |
| `_activity` | history, grouped in the database |
| `refresh_snapshot`, `_snapshot`, `_build_snapshot` | cached tiers and follow-up states |
| `_follow_up_states` | which states are follow-up |
| `_form_profile` | a user's tier for a form |
| `_pending_parts`, `_pending_page` | pending counts and one page |
| `_completed_page` | completed records and one page |
| `_records_for` | list-ready rows for one page |

### 3.1 Keeping it fast as data grows

| Work | How it is limited |
|---|---|
| Tiers and follow-up states | built once a day at midnight, cached in Redis, 365 days of history |
| No cached copy | first run, or after `clear-cache` or a Redis restart: the first request builds it |
| Missed midnight run | copy older than 25 hours: it is returned and a rebuild is queued |
| Pending counts | `count(*)` per form and state, using the index |
| Pending page | only the tier and queue groups reaching the page are read; each table returns at most the rows up to the end of that page |
| Record details | fetched only for the records on the page |
| Completed | only this user's history in the last `days` days |

Costs that still grow:

- **Deep pages:** page 200 reads more rows than page 1.
- **Completed:** every record the user handled in the period is found and sorted
  to get the total, then one page is returned. `days=0` covers all history.
- **Conditional states:** if every action at a state has a condition, records are
  checked one by one, limited to the 500 oldest (`CONDITION_SCAN_LIMIT`). Counts
  for such a state are capped at that number. No staff state was like this on
  2026-11-30.
- **Snapshot build:** grows with one year of history, in the background.

### 3.2 Measured (local data, 2026-11-30)

44 users; about 4,400 activity log, 13,000 workflow action, 13,000 version and
53,000 comment rows.

| | Before | After |
|---|---|---|
| Median request | 32 ms | 16 ms |
| 95th percentile | 414 ms | 31 ms |
| Slowest | 980 ms | 301 ms |

Measured before the default list was narrowed to the usual tiers.
Timings are direct function calls, not HTTP, over every page for all users. The
snapshot built in 0.2 s. Results matched the earlier version record for record.
It has **not** been load-tested with a larger data set.

## 4. Deployment

```
bench --site <site> migrate     # creates the indexes
bench restart                   # loads the code
```

`migrate` also registers the midnight job. The index patch runs only once, on the
first `migrate` that includes it. Adding indexes to large tables takes time; run
it in a quiet period.

The midnight job needs the scheduler and a worker; it starts shortly after 00:00
in the site's time zone. A rebuild queued after a missed run needs a worker on the
`long` queue.

### Refresh timing

| Updated | When |
|---|---|
| Pending and completed records | live, on every request |
| Tiers, shares, confidence, follow-up states | once a day at midnight |

`history_updated_at` in the response shows when tiers were last built.

## 5. Limits

- Tiers describe who usually handles a form. They do not assign records.
- A form new to a user stays out of their default list until they have handled
  enough of it to make it secondary or primary.
- Forms without a title field list the record ID as the title.
- With role delegation, delegable roles exclude R&D staff roles, so these
  endpoints are not for use while switched to a delegated profile.
- Not built: a JSON snapshot file, change log or command-line script.
