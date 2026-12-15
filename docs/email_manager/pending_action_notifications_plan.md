# Pending-Action Email Notifications — Research Report & Implementation Plan

Status: **Proposal — not implemented.** No code has been changed. Waiting for
approval and answers to the open decisions in §8.

**Goal:** when an application becomes pending with one specific person (Head,
PI, Other PI, Mentor, applicant after Put Back, …), email **that person only**.

**Critical rule:** the recipient is exactly the person whose dashboard
(`get_pending_task` / `get_pending_application`) shows the document. Never
email every user holding a role.

---

## 1. Existing endpoints and files

| Purpose | Location |
|---|---|
| Pending Task page (role-based, then narrowed to one person for some states) | `rndopsapp/doctype/module_registry/module_registry.py:184` `get_pending_task` |
| PI / Other-PI / Mentor inbox | `module_registry.py:550` `get_pending_application` |
| Categorised wrapper around `get_pending_task` | `module_registry.py:1066` `get_categorized_pending_task` |
| Maps naming the specific approver | `module_registry.py:54` `HEAD_FIELD_MAP`, `:63` `SPECIFIC_APPROVER_MAP`, `:43` `DEPT_FIELD_MAP`, `:84` `_CANCEL_PERSON_STAGE_FIELDS`, `:131` `_cancellation_head_user` |
| "Pending with" view (reuses the same maps) | `rndopsapp/dashboard.py:1058` `track_application` |
| Rules for who may act | `ta_da_settlement.py:34` `settlement_pi`, `travel.py:631` `_project_staff_pi`, `leave_module.py:844` `get_pending_approvals` |
| Put Back | `put_back_action.py:171` `set_put_back_workflow_state`, `:281` `get_my_put_back_notifications` (in-app bell for the document owner) |
| Email Manager pipeline | `email/workflow_monitor.py`, `email/celery_app.py`, `email/send_email.py`, doctypes Email Send Logs and Email Notification Template |
| Role delegation | `role_delegation/context.py` — a delegate acts *as* the delegator, so the task belongs to the **delegator's** dashboard |

---

## 2. How the pending-task filter works today

### `get_pending_task`

1. For each doctype in the `pending-task` Module Registry, it reads the workflow.
2. A state counts as actionable if any of the user's roles appears in that
   state's `allow_edit` or in a transition's `allowed`.
3. "Draft", "Endorsement Approved" and **"Pending PI Approval" are always
   removed**.
4. It fetches every document in those states. That makes the result
   **role-wide by default**.
5. It then narrows to one person only in these cases:
   - **"Pending Head Approval"**: the user must equal the head field in
     `HEAD_FIELD_MAP` (Project Registration `head_approver`, Recruitment
     `head`, Rate Contract `current_approver`).
   - **Travel "Pending Head Approval"**: `travel_head_approver_id`, or else the
     user must be the head of `department_travel` (matched by department ID
     only).
   - **The state listed in `SPECIFIC_APPROVER_MAP`**: the user must equal the
     field stored on the document.
   - **Cancellation Request**: the head, other PI, mentor or PI named on the
     referenced document. If nobody is recorded, nobody sees it.

### `get_pending_application`

Works from the user's side, by asking "which documents name me?":

- Leave Module: `pi == me`, state "Pending PI Approval", docstatus 0.
- Project Staff Extension / Resignation: owner's `piheadmentor_user_id == me`,
  or the employee ID (`ex_emp_id` / `applicant_emp_id`) belongs to my staff
  (Project Staff Details `pi_id`, or User `employee_id`).
- Other-PI fields for Travel, Indent General Form, ICSS, Reimbursement and
  Direct Purchase.
- Project-staff-owned Travel / IGF / ICSS / Reimbursement / Direct Purchase at
  "Pending PI Approval": the owner's PI (`piheadmentor_user_id`).
- TA DA Settlement at "Pending PI Approval": `settlement_pi(doc)`.
- Project Registration at "Pending Mentor Approval": `mentor_user_id`.
- Cancellation Request at "Pending Other PI" / "Pending Mentor Approval".

---

## 3. Who gets each email

Rule: **email user U for document D only if D appears in U's
`get_pending_task` or `get_pending_application`, and U is the one person those
functions narrow it to.**

### ✅ In scope — the dashboard already names one person

| Stage | Doctype | Recipient |
|---|---|---|
| Pending Head Approval | Project Registration / Recruitment Adhoc Contractual / Rate Contract | `head_approver` / `head` / `current_approver` |
| | Travel | `travel_head_approver_id`, else `Department_prornd(department_travel).dept_head` |
| | Cancellation Request | `_cancellation_head_user(ref_dt, ref_doc)` (reused as is) |
| Pending Other PI | Travel / Indent General Form / ICSS / Rate Contract / Direct Purchase | `travel_other_pi_id` / `igf_other_pi_id` / `icss_other_pi_id` / `other_pi_email` / `dp_other_pi_id` |
| | Cancellation Request | Person found by the `_cancellation_named_person_ok` fields |
| Pending PI Approval | Reimbursement | `reimbursement_for_id`; if the owner is project staff, the owner's `piheadmentor_user_id` |
| | Leave Module | `pi` |
| | Project Staff Extension / Resignation | Owner's `piheadmentor_user_id`, plus PIs linked via `ex_emp_id` / `applicant_emp_id` (can be more than one — see §8) |
| | Project-staff-owned Travel / IGF / ICSS / Direct Purchase | Owner's `piheadmentor_user_id` (owner must hold the `project staff` role) |
| | TA DA Settlement | `settlement_pi(doc)` (reused) |
| Pending Mentor Approval | Project Registration | `mentor_user_id` |
| Pending PI Verification | UC Request | `pi_webmail` |
| Needs Correction (PE) / (HOD) | Project Registration | `pi_webmail` (shown on the PI dashboard) |
| Put Back → Draft, or a "Put Back" state | any | Document owner (the same person the Put Back Registry bell already targets: the PI or project staff who applied) |
| Put Back → a pending stage | any | Resolved with this same table (e.g. Project Staff Extension → Pending PI Approval → the PI) |

### ❌ Role-wide stages — never emailed

These are on the dashboard for **everyone** holding the role:

Pending Staff Approval / Verification / Review / Processing, Pending HoS
Approval, Pending Associate Dean (Approval), Pending Dean Approval, Pending
Director Approval, Pending Registrar Verification, Pending Misc. Staff,
PENDING_APPROVAL, Pending PO Generation, Pending @Academics.

### ⚠️ Gaps — no single owner on the dashboard; excluded until decided

| Gap | Detail | Live docs |
|---|---|---|
| Pending Head Approval — Direct Purchase, ICSS, Top Up Fellowship | Not in `HEAD_FIELD_MAP`, so **all 41 `head_approver_1` holders see them**. `track_application` already resolves these to the department head via `DEPT_FIELD_MAP`. | 0 |
| Pending PI Approval — Recruitment, Disbursal of Consultancy, Temporary Advance, Loan Request, Advance Settlement, Top Up Fellowship, Disbursal of Honorarium, non-staff ICSS / Direct Purchase / Rate Contract | Neither endpoint shows them to anyone (`get_pending_task` drops this state for everyone). | Recruitment 6, Disbursal of Consultancy 10 |
| Pending Mentor Approval outside Project Registration (Leave, Travel, Reimbursement, …) | Role-wide (Leave's transition is allowed for `Permanent Employee`). | Leave 2 |
| Pending HoD Approval — proprietary / repair_replacement / standerdized purchase | Not in the pending-task registry and no person field mapped. | 0 |
| Pending Other PI — repair_replacement | Not in `SPECIFIC_APPROVER_MAP`. | 1 |
| Pending Applicant Acknowledgment — Temporary Advance | Role-wide (`All_ProRnd_User`). | 0 |
| Cancellation Request at "Pending PI Approval" | The active cancellation workflow has no such state; nobody sees them. | 7 |

---

## 4. When notifications are triggered

Every way `workflow_state` gets written was traced. Several paths skip
document hooks, so a hook alone would miss them.

| # | Path | Fires hooks? | Plan |
|---|---|---|---|
| T1 | Normal workflow, and action endpoints that call `doc.save()` / `doc.submit()` (Travel, ICSS, Temporary Advance, purchase doctypes, Reimbursement, …) | ✅ | New `doc_events` entry on `on_update`, `on_submit`, `on_update_after_submit` |
| T2 | `put_back_action.set_put_back_workflow_state` — `frappe.db.set_value` | ❌ | Explicit notifier call after the write; passes the reason and who put it back |
| T3 | `direct_purchase.py:880` — post-submit actions use `frappe.db.set_value` | ❌ | Explicit notifier call (Other PI and Head stages can arrive this way) |
| T4 | `commitPayment.set_workflow_state` (admin override) | ❌ | Explicit notifier call |
| T5 | `sanction_sheet.py:293`, Disbursal `update_send_to_director`, Kafka Fund Received | ❌ | Reviewed — they only move to role-wide states, so no change. Documented. |

**Reassignment:** if the state is unchanged but the resolved person changed
(e.g. `head_approver` edited, Travel head re-pointed), only the **new** person
is emailed.

**Never triggered from requests:** nothing is attached to `before_request`, to
the dashboard endpoints, or to `get_my_put_back_notifications`. Dashboard
refreshes and API reads can never send email.

---

## 5. Pipeline, logging and duplicate prevention

### 5.1 Flow

**During the save request (cheap, no commit):**

1. Compare the old and new state, or detect a change of approver.
2. Resolve the recipient for the new stage.
3. Call `frappe.enqueue(..., queue="short", enqueue_after_commit=True)`.

If the save rolls back, no email is sent. (This avoids a problem in the
existing `workflow_monitor._handle`, which calls `frappe.db.commit()` inside
`on_update` part-way through the save.)

**Background job:**

1. Reload the document.
2. If it has already left that state, mark the row `Superseded` and skip.
3. Resolve the recipient again and check them: enabled user, not
   Administrator or Guest, not the person who just acted.
4. Insert one log row per recipient with a **unique `event_key`**.
5. Publish to the existing Celery task (`pragati.send_status_email`), reusing
   its retry with backoff and its log updates.

### 5.2 Idempotency key

```
event_key = sha1(doctype | name | state | recipient | event_ref)
```

- `event_ref` is `doc.modified` for hook-driven events. Submitting fires both
  `on_update` and `on_submit` (confirmed in `frappe/model/document.py:1175`);
  both share the same `modified`, so they produce **one** email.
- For Put Back and the admin override, `event_ref` is the Put Back Registry or
  Comment name.
- A document that leaves a stage and later comes back gets a new key, so the
  recipient is emailed again — one email per pending event.
- A unique index makes duplicate inserts fail harmlessly, even if two jobs
  race.

### 5.3 Log storage — extend Email Send Logs

New fields:

| Field | Type | Purpose |
|---|---|---|
| `notification_type` | Select: Status Update / Pending Action / Returned | Separates the new emails from the existing owner status emails |
| `recipient_user` | Link → User | The single resolved person |
| `stage` | Data | The pending stage |
| `trigger_source` | Select: Workflow / Put Back / Override / DP Action | Which path produced it |
| `event_key` | Data, unique | Idempotency |
| `remarks` | Small Text | Put Back reason / actor comment |

New statuses: `Skipped`, `Superseded`.

Two existing pieces need changing for this:

- `workflow_monitor._already_notified` must filter on `notification_type`.
  Otherwise the new rows would block the existing owner emails for
  Reimbursement and Project Registration (both have Email Manager configs).
- `send_email.py` returns `True` when `EMAIL_SENDING_ENABLED=False`, so rows
  show **"Success / Delivered" when nothing was sent**. With duplicate
  prevention in place, that would mark those events as done for good. It must
  log `Skipped` instead.

### 5.4 Safety limits

Informed by the 2026-08-31 incident that sent about 11,840 emails:

- **One recipient per event.** If more than one person resolves, refuse to
  send and log "Ambiguous".
- **No role expansion.** The resolver never turns a role into a list of users.
  A test enforces this.
- **Circuit breaker.** If more than N pending-action emails are created in 10
  minutes, stop and write an Error Log.
- **Settings doctype** (Pending Action Email Settings): enable/disable,
  dry-run (log but don't publish), staging redirect allowlist, switches per
  doctype and stage.

### 5.5 Email content

- **Subject:** `[Pragati] Action required: {Doctype} {ID} — {stage}`
- **Body:** application ID, project number and title (using
  `PROJECT_NO_FIELDS` and the doctype title field), pending action, previous
  state, who acted, remarks (Put Back reason, or the latest comment from the
  actor), and a direct link (see §8).
- Templates live in Email Notification Template, editable from
  `/email_manager`.

---

## 6. Files to change

### New

| File | Content |
|---|---|
| `email/pending_action/resolver.py` | `resolve_pending_assignee(doc, state)`. Imports the maps and helpers from `module_registry`, plus `settlement_pi` and `_project_staff_pi`. Nothing is re-implemented. |
| `email/pending_action/notifier.py` | Hook entry point, explicit `notify_transition(...)` for paths T2–T4, the background job, the circuit breaker |
| Doctype `Pending Action Email Settings` (Single) | Feature flags, dry-run, allowlist, per-doctype/stage switches, rate limit |
| Patch | Templates + `event_key` unique index |

### Modified

| File | Change |
|---|---|
| `hooks.py` | Add notifier to the 3 `doc_events` lists |
| `put_back_action.py` | Call notifier after the state write |
| `doctype/direct_purchase/direct_purchase.py` (~L880) | Call notifier in the `db.set_value` branch |
| `commitPayment.py` (`set_workflow_state`) | Call notifier after the override |
| `doctype/email_send_logs/email_send_logs.json` | New fields and statuses |
| `email/workflow_monitor.py` | `_already_notified` filters on `notification_type` |
| `email/send_email.py`, `email/celery_app.py` | Report `Skipped` when sending is disabled |

### Not modified

`get_pending_task` and `get_pending_application` behave exactly as before. If
the §3 gaps should be fixed in the dashboards, that is a separate change.

---

## 7. Testing and edge cases

### 7.1 Tests

1. **Resolver unit tests** for every row of the in-scope table, including the
   cases that must refuse to send: missing field, disabled user,
   Administrator, ambiguous Project Staff Extension PI.
2. **Dashboard parity script** (dry-run, on a staging copy). For every live
   document in an in-scope stage:
   - `frappe.set_user(R)` for the resolved person R, run both endpoints, and
     check the document is there.
   - Then check one other head / PI and confirm it is absent.

   Current population:

   | Doctype / stage | Live docs |
   |---|---|
   | Project Registration — Pending Head Approval | 54 |
   | Project Registration — Needs Correction | 8 |
   | Leave Module — Pending PI Approval | 22 |
   | Travel — Pending Head Approval | 7 |
   | ICSS — Pending Other PI | 6 |
   | Recruitment — Pending Head Approval | 5 |
   | Rate Contract — Pending Other PI | 5 |
   | Cancellation Request — Pending Other PI | 4 |
   | Project Staff Extension — Pending PI Approval | 3 |
   | Reimbursement — Pending PI Approval | 3 |
   | Direct Purchase — Pending Other PI | 1 |
   | TA DA Settlement — Pending PI Approval | 1 |

3. **Integration tests:**
   - Each trigger path (T1–T4) produces exactly one row.
   - Submit (two hook calls) produces one email.
   - A save that throws after the hook produces no email.
   - Put back, then forward again → a new email.
   - Editing `head_approver` emails only the new head.
   - A stage left before the job runs → `Superseded`.
   - Kill switch, dry-run and circuit breaker work.
   - Acting under a delegation still emails the delegator.
4. **Rollout:** one week of dry-run on production, review the rows, then
   enable one doctype at a time.

### 7.2 Edge cases covered

- Field values with different case or stray spaces.
- Department stored as an ID or a name (Travel's dashboard matches the ID
  only; the resolver copies that).
- Fund Sanction's mirrored state field (`sanction_workflow_status`).
- A delegator acting on their own document.
- Applicant and approver being the same person (skip).
- A department head changing in `Department_prornd` — documents already
  pending are not re-notified in v1.

---

## 8. Open decisions

1. **Gaps (§3 ⚠️):** keep them strictly excluded, or first scope the dashboard
   so one person owns them (e.g. DP / ICSS / Top Up head → department head, as
   `track_application` does) and then email them?
2. **Link format:** what frontend URL opens an application? Existing emails
   only link to `https://pragati.iitg.ac.in/login`.
3. **Put Back to an intermediate stage:** email only the new approver, or also
   send the owner an FYI?
4. **Delegation:** delegator only, or also CC active delegates?
5. **Project Staff Extension / Resignation resolving to more than one PI:**
   refuse to send, or pick the PI of `ex_proj_no`?
