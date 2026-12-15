# Pending Action Email — Implementation & Debugging Guide

Status: **Implemented on branch `feature/pending-action-email-notifications`,
not yet merged, not yet enabled on any site.** `Pending Action Email
Settings` ships with `enabled = 0, dry_run = 1` — nothing sends until an
admin turns both of those on deliberately. See
[`pending_action_notifications_plan.md`](pending_action_notifications_plan.md)
for the research/design this was built from, including the recipient table
and the open decisions. This file is about the code that exists now: how it
runs, and how to debug it.

---

## 1. What this is, in one sentence

When a document becomes pending with **one specific, named person** — a
Head, a PI, an Other PI, a Mentor, or the applicant after a Put Back — that
person gets an email. Nobody else ever does. If a workflow state is
role-wide (several people could act on it), this pipeline stays silent —
that is deliberate, not a bug (see the 2026-08-31 incident in
[`implementation.md`](implementation.md) §5 for why).

This is a **second, independent pipeline**, sitting next to the existing
Email Manager pipeline (`email/workflow_monitor.py`) documented in
[`implementation.md`](implementation.md). They share the Email Send Logs
doctype and the Celery/RabbitMQ send path, but have separate code, separate
dedupe, and separate on/off switches. Do not confuse the two when
debugging — see §6.1 for how to tell them apart in the log.

---

## 2. Architecture — the whole flow

```
 A document's workflow_state changes (any of 4 ways — see §3)
                │
                ▼
 notifier.py :: _pipeline_enabled(settings, doctype)   [checked FIRST, see §5]
                │
                │  1. Pending Action Email Settings.enabled must be on
                │  2. doctype must NOT be in Settings.disabled_doctypes
                │  3. doctype must be opted in via Email Manager's own
                │     "Notify Pending Approver" checkbox
                │
                │  any gate fails → STOP, resolver never even runs
                ▼
 resolver.py :: resolve_pending_assignee(doc, state)
                │
                │  Is there EXACTLY ONE person whose dashboard
                │  (get_pending_task / get_pending_application) would
                │  show this document right now? Reuses module_registry's
                │  own HEAD_FIELD_MAP / SPECIFIC_APPROVER_MAP / Cancellation
                │  Request helpers — never re-derives them.
                │
                │  nobody, or more than one candidate → STOP, nothing happens
                ▼
 notifier.py :: _enqueue(...)
                │
                │  Builds event_key = sha1(doctype|name|state|recipient|event_ref)
                │  frappe.enqueue(..., enqueue_after_commit=True)
                │  → only actually queues once the write that triggered this
                │    has committed; a save that rolls back queues nothing.
                ▼
 notifier.py :: dispatch_pending_action_email()   [background job]
                │
                ├─ event_key already logged? → stop (idempotent)
                ├─ insert Email Send Logs row, status=Pending
                ├─ document still in the same state? → else mark Superseded
                ├─ recipient still a real, enabled user? → else mark Skipped
                ├─ circuit breaker tripped? → else mark Skipped
                ├─ render the generic HTML body (every value HTML-escaped with `| e`)
                ├─ Pending Action Email Settings: enabled=1 AND dry_run=0?
                │     NO  → mark Skipped ("simulated, not queued") — the
                │           pipeline's shipped, safe default.
                │     YES → rabbitmq_client.publish_task(...)
                ▼
 Same Celery worker as the existing pipeline (celery_app.send_status_email)
                │
                ▼
 Email Send Logs row updated: Success | Failed | Skipped
```

---

## 3. The four trigger paths

A `workflow_state` write reaches a document four different ways in this
app. All four are wired to this pipeline — missing even one would mean a
whole class of transitions silently never notifies anyone.

| # | Where | How it's wired |
|---|---|---|
| **T1** | Any `doc.save()` / `doc.submit()` | `hooks.py`'s `doc_events["*"]["on_update"]`, `on_update_after_submit`, `on_submit` call `notifier.on_workflow_state_change`, registered **alongside** (not instead of) `workflow_monitor.on_workflow_state_change` |
| **T2** | `put_back_action.set_put_back_workflow_state` | Writes `workflow_state` with `frappe.db.set_value` (bypasses hooks on purpose — that's the whole point of Put Back). After its own commit, it calls `notifier.notify_put_back(...)` directly |
| **T3** | `direct_purchase.perform_direct_purchase_action`'s `else` branch | Same reasoning — a raw `db.set_value`. Calls `notifier.notify_state_write(..., trigger_source="Direct Purchase Action")` after commit. The `submit()`/`cancel()` branches of that same function do **not** call it — they already go through T1 |
| **T4** | `commitPayment.set_workflow_state` (admin override) | Same reasoning. Calls `notifier.notify_state_write(..., trigger_source="Admin Override")` after commit |

If you add a **new** place in the codebase that writes `workflow_state` via
`frappe.db.set_value` (bypassing `doc.save()`), it needs its own call to
`notify_state_write` — the hook (T1) will never see it.

---

## 4. Recipient resolution (`resolver.py`)

One function matters: `resolve_pending_assignee(doc, state)`. It never
returns a role, a list, or "everyone who could act" — only one email, or
`None`. The dispatch table it implements:

| `state` | Doctype | Resolved from |
|---|---|---|
| `Pending Head Approval` | Project Registration / Recruitment / Rate Contract | `HEAD_FIELD_MAP[doctype]` field on the document |
| | Travel | `travel_head_approver_id`, else the head of `department_travel` (`_dept_head_of`) |
| | Cancellation Request | `_cancellation_head_user(ref_dt, ref_doc)` |
| | *(anything else — Direct Purchase, ICSS, Top Up Fellowship, ...)* | **nothing** — known gap, see plan §3 |
| `Pending PI Approval` | Leave Module | `pi` field |
| | Project Staff Extension / Resignation | owner's `User.piheadmentor_user_id` |
| | TA DA Settlement | `settlement_pi(doc)` |
| | Travel | `_is_staff_pi_step(doc, "Pending PI Approval")` — only when the applicant is project staff **and** no project has been chosen yet |
| | Reimbursement | `reimbursement_for_id`, else (if owner holds "project staff") owner's PI |
| | IGF / ICSS / Direct Purchase | owner's PI, only if owner holds "project staff" |
| `Pending Other PI`, `Pending Mentor Approval` (PR), `Pending PI Verification` (UC Request) | whichever doctype `SPECIFIC_APPROVER_MAP` names | the field `SPECIFIC_APPROVER_MAP[doctype]` points at |
| `Needs Correction (PE)` / `(HOD)` | Project Registration | `pi_webmail` |
| anything else (`Pending Staff Approval`, `Pending HoS Approval`, `Pending Dean Approval`, ...) | any | **always `None`** — role-wide by design |

Every resolved value then passes through `_valid_recipient`: blank,
`Administrator`, `Guest`, or a disabled `User` all collapse to `None`.

`resolve_put_back_recipient(doc, to_state)` is the Put Back variant: if
`to_state` is `"Draft"` or the literal `"Put Back"` state
(`OWNER_PUT_BACK_STATES`), it's the document **owner**; otherwise it defers
to `resolve_pending_assignee` (the new Head/PI/Other PI/Mentor the document
now waits on).

---

## 5. Settings — `Pending Action Email Settings`

A Single doctype, one row site-wide. Open it from Desk (System Manager
only): **Pending Action Email Settings**.

| Field | Default | Meaning |
|---|---|---|
| `enabled` | `0` | Master switch. Off = `_pipeline_enabled` returns `False` for everything before resolution even runs |
| `dry_run` | `1` | Every event still resolves and gets logged, but `dispatch_pending_action_email` stops **just before** `publish_task` and marks the row `Skipped` |
| `disabled_doctypes` | *(blank)* | One doctype name per line — an escape hatch to turn off a single misbehaving doctype without disabling everything |
| `rate_limit_count` / `rate_limit_window_minutes` | `500` / `10` | Circuit breaker: once this many Pending Action/Returned rows that were really queued or sent (status Pending/Retrying/Success/Failed — `Skipped` and `Superseded` rows do **not** count) exist in the trailing window (**excluding** the row the current call just inserted — see §7.4), further ones are logged `Skipped` instead of sent. Skipped ones are **not** retried or resent |
| `frontend_base_url` | *(blank)* | If set, the email's link becomes `<this>/app/<doctype>/<name>`. Blank, it falls back to `https://pragati.iitg.ac.in/login`, same as every other template in this app |

**To actually send a real email**, both `enabled` and `dry_run` must be set
(`enabled=1`, `dry_run=0`) *and* `email/email_config.py`'s
`EMAIL_SENDING_ENABLED` must also be `True` (that's the pre-existing,
separate kill switch the whole app's outbound mail already goes through —
see [`implementation.md`](implementation.md) §2). Three independent
switches, all have to agree.

### 5.1 Per-doctype opt-in — `Email Manager.notify_pending_action`

`Pending Action Email Settings.enabled` turns the pipeline on *site-wide*,
but that alone is still not enough for any individual doctype to actually
notify anyone. Each **Email Manager** row (Desk: **Email Manager**, one row
per doctype, same doctype the existing owner-status pipeline is configured
from — see [`implementation.md`](implementation.md)) now has its own
checkbox:

| Field | Default | Meaning |
|---|---|---|
| `notify_pending_action` ("Notify Pending Approver") | `0` (unchecked) | This doctype gets pending-action emails **only** when checked. Unlike the existing owner-status pipeline (which defaults a new Email Manager row to `enabled=1`), this is opt-**in**: a brand-new doctype, or one that's never been touched, sends nothing here until someone explicitly ticks it |

This is a **third, independent gate** — `_pipeline_enabled(settings,
doctype)` requires all three to pass:

```python
if not settings.enabled:                 # Pending Action Email Settings
    return False
if doctype in disabled_doctypes:          # emergency opt-OUT, wins regardless
    return False
return doctype in notify_pending_action_doctypes()   # Email Manager opt-IN
```

Notes:

- **Which `workflow_state` values actually trigger an email for that doctype
  is still fixed in `resolver.py` (§4), not configurable per doctype.** The
  checkbox only turns the whole doctype's pending-action notifications on or
  off — there is no per-status granularity here (deliberately — see the
  Email Manager integration decision log in this doc's commit history /
  conversation; per-status would have duplicated `resolver.py`'s own logic
  for no real benefit).
- **The pending-action email template is NOT configurable per doctype.**
  Every doctype shares the one fixed template in `notifier._TEMPLATE` (§2) —
  the existing `Email Manager.template` / `Email Manager Status.template`
  fields only affect the *other* (owner-status) pipeline.
- The set of opted-in doctypes is cached in Redis for 5 minutes
  (`notifier._PENDING_ACTION_DOCTYPES_CACHE_KEY`,
  `_notify_pending_action_doctypes()`), the same pattern
  `workflow_monitor.py` already uses for its own config cache. Saving *or
  deleting* an Email Manager row calls `clear_pending_action_doctypes_cache()`
  from `EmailManager.on_update` / `on_trash` — so a checkbox flip through
  Desk takes effect on the very next event, not after a 5-minute delay. A
  direct `frappe.db.set_value("Email Manager", ...)` (bypassing `on_update`,
  same category of gotcha as T2/T3/T4 in §3) does **not** clear the cache —
  call `clear_pending_action_doctypes_cache()` yourself if you ever script a
  bulk change this way.

---

## 6. Where to look when something's wrong

### 6.1 First: which pipeline is this?

Every Email Send Logs row now has a `notification_type` field:

| `notification_type` | Pipeline |
|---|---|
| *(blank)* | The pre-existing owner-status pipeline (`workflow_monitor.py`) |
| `Pending Action` | This pipeline — T1/T3/T4 |
| `Returned` | This pipeline — T2 (Put Back) |

Filter the **Email Send Logs** list view by `Notification Type` before
digging further. The two pipelines' rows look superficially similar
(`reference_doctype`/`reference_name`/`recipients`) but are produced by
completely different code.

### 6.2 "I expected an email and nothing happened"

Work through this list in order — it's also the order the code itself
checks things:

1. **Is the pipeline even enabled?** Check `Pending Action Email Settings`.
   `enabled=0` (the shipped default) means nothing is ever resolved or
   logged at all — not even a `Skipped` row. If you see *no* row whatsoever
   for the transition you expected, start here.
2. **Is the doctype on `disabled_doctypes`?** Same effect as (1), scoped to
   one doctype.
3. **Is the doctype opted in on Email Manager?** Open the doctype's **Email
   Manager** row and check whether "Notify Pending Approver"
   (`notify_pending_action`) is ticked — it defaults to **unchecked**, so a
   doctype you haven't touched yet sends nothing even with (1) and (2) both
   fine. Same silent-no-row symptom as (1)/(2) — see §5.1. If you just
   ticked it and it's still not firing, check whether the change was made
   via a direct `frappe.db.set_value` rather than a Desk save/`doc.save()` —
   that skips the cache-clearing `on_update` hook (§5.1's last bullet); call
   `rndopsapp.rndopsapp.email.pending_action.notifier.clear_pending_action_doctypes_cache()`
   directly, or just wait out the 5-minute cache TTL.
4. **Is there a row at all, with status `Skipped`?** Read `final_result`:
   - `"Dry-run / disabled: ..."` → `dry_run=1` (or `enabled=0` got flipped
     between resolution and dispatch). This is expected while the pipeline
     is being verified — see §8.
   - `"Recipient is no longer a valid, enabled user"` → the resolved user
     was disabled after the event was created but before the background job
     ran.
   - `"Circuit breaker: ..."` → the rate limit tripped. Check
     `rate_limit_count`/`rate_limit_window_minutes`, and check for a
     resolver bug fanning out (see §6.4) before just raising the limit.
5. **Is there a row with status `Superseded`?** The document moved to a
   *different* state before the background job got to run (normal — e.g.
   someone acted on it within the same second). `final_result` says what
   state it actually ended up in.
6. **No row at all, pipeline enabled, doctype opted in, doctype not
   disabled?** This means `resolve_pending_assignee` (or
   `resolve_put_back_recipient`) returned `None` — reproduce it directly:

   ```python
   # bench console
   from rndopsapp.rndopsapp.email.pending_action.resolver import resolve_pending_assignee
   doc = frappe.get_doc("Project Registration", "PR-0001")
   resolve_pending_assignee(doc, doc.workflow_state)
   ```

   Common reasons it's `None`:
   - The state is genuinely role-wide (§4's last row) — **this is correct
     behavior**, not a bug. Cross-check against §3/§4 in the plan doc.
   - The named field (`head_approver`, `travel_other_pi_id`, `pi`, ...) is
     blank on the document.
   - For Cancellation Request: check the **Error Log** for "Pending Action
     Email: ambiguous recipient" — more than one candidate field was filled
     on the referenced document.
   - The resolved user is disabled, or is `Administrator`/`Guest`.
7. **State unchanged, but you edited the approver field and expected a new
   email?** `_handle_transition` only re-notifies on a same-state save if
   the *resolved recipient* actually changed. If the field changed but
   still resolves to the same validated recipient (e.g. you fixed a typo
   that didn't change which user it points to), nothing fires — correct.

### 6.3 "I got a duplicate email" / "I got none and expected exactly one"

- Duplicates should be structurally impossible: `dispatch_pending_action_email`
  checks `frappe.db.exists("Email Send Logs", {"event_key": ...})` before
  doing anything else. If you see two rows for what looks like the same
  event, compare their `event_key` — if they differ, the *inputs* to the
  key differ (see §7.3 for the one known race here), not the dedupe logic
  itself.
- A `doc.submit()` runs **both** `on_update` and `on_submit` in the same
  save — by design this produces the *same* `event_key` both times (same
  `doc.modified`, same resolved recipient), so the second call's dispatch
  is the "duplicate" no-op, not a second email. If you're missing the email
  you expected from a submit, debug the *first* of those two calls using
  §6.2 — the second one isn't a separate chance to resolve a recipient.
  If instead you see **two different** `event_key`s for what should have
  been one submit, that means the recipient (or `doc.modified`) actually
  differed between the two hook calls — that mismatch, not the dedupe
  logic, is the bug to chase.

### 6.4 "Too many people got emailed" (the one to treat as a P1)

This pipeline is built specifically to make this structurally hard, but if
it ever happens:

1. Pull every row created in the suspect window:
   ```python
   frappe.get_all("Email Send Logs",
       filters={"notification_type": ["in", ["Pending Action", "Returned"]],
                "creation": [">=", "<timestamp>"]},
       fields=["name", "reference_doctype", "reference_name", "stage",
               "recipient_user", "trigger_source", "event_key"])
   ```
2. Group by `(reference_doctype, reference_name, stage)`. More than one
   `recipient_user` for the same group is the bug signature — resolver.py
   should never do this; if it did, it's almost certainly the Cancellation
   Request ambiguous-candidate path (§6.2 step 5) somehow returning instead
   of logging and stopping.
3. **Immediately** set `Pending Action Email Settings.enabled = 0` (or add
   the doctype to `disabled_doctypes`) while investigating — this does not
   touch `EMAIL_SENDING_ENABLED` or the other pipeline, so it's a narrow,
   reversible stop.
4. Check whether a role name was ever passed into `_enqueue`'s `recipient`
   parameter instead of a single email — grep any new caller of
   `notify_state_write`/`notify_put_back` for this.

### 6.5 Background job never ran / stuck at `status=Pending` forever

- `_enqueue` uses `frappe.enqueue(..., enqueue_after_commit=True)`. This
  **only fires on the next `frappe.db.commit()`** in that request/process —
  if you're driving this from a one-off `bench execute` script and never
  call `frappe.db.commit()` afterward, the job is silently never queued.
  This is also why the test suite (§9) calls `dispatch_pending_action_email`
  directly rather than relying on a real RQ worker.
- If it *is* queued but never runs: check that an RQ worker is consuming the
  `short` queue (`bench worker` / Supervisor), same as any other
  `frappe.enqueue(queue="short", ...)` job in this app — this part is not
  specific to this pipeline.
- Once it runs and reaches `publish_task`, failures from there on are
  reused from the existing pipeline — see [`implementation.md`](implementation.md)
  §... (RabbitMQ/Celery worker, `logs/email_manager_celery_worker.log`).

### 6.6 Error Log entries to search for

| Title | Means |
|---|---|
| `Pending Action Email: on_workflow_state_change failed` | T1 hook raised — the traceback is the real error. Never breaks the save itself (caught) |
| `Pending Action Email: notify_put_back failed` | T2 call raised — Put Back's own response still succeeded (caught) |
| `Pending Action Email: notify_state_write failed` | T3/T4 call raised |
| `Pending Action Email: dispatch_pending_action_email failed (...)` | The background job itself raised outside its own guarded steps — check the attached traceback |
| `Pending Action Email: ambiguous recipient` | Cancellation Request had more than one candidate — see §6.2 step 5 |
| `Pending Action Email: rate limit exceeded` | Circuit breaker tripped — see §6.2 step 3 |

---

## 6.7 One email, one recipient (enforced at the send layer)

An email never goes to more than one address. Besides the resolver picking a
single person, two guards stop a list from slipping through:

- `email/send_email.py :: send_email_with_password` refuses anything that is
  not exactly one address (commas, `;`, spaces, blank, `<>`), logs an Error
  Log entry ("send_email_with_password: not a single recipient") and returns
  `"failed"`.
- `email/rabbitmq_client.py :: publish_task` raises `ValueError` unless
  `to_addresses` has exactly one entry.

`send_email_with_password` now returns a string — `"sent"`, `"skipped"`
(`EMAIL_SENDING_ENABLED=False`) or `"failed"` — not a bool. Callers must test
`== "failed"`, never truthiness (`"failed"` is truthy). `uc_request.py` and
`celery_app.py` already do.

There is deliberately **no bulk resend** of rate-limited emails.

### Email rendering

`frappe.render_template` does not autoescape, so every `{{ value }}` in
`notifier._TEMPLATE` must carry `| e` (remarks and title are user-typed). Do
the same in any new template line.

### Owner-status pipeline dedupe

`workflow_monitor._already_notified` reads `notification_type` in Python
instead of using SQL `NOT IN`: rows logged before that column existed hold
NULL, which `NOT IN` never matches, so old emails stopped counting as
"already sent".

---

## 7. Known limitations (not bugs — intentional trade-offs)

1. **`event_key` is not a database-level unique constraint.** It's checked
   with `frappe.db.exists` before insert. A real unique index would collide
   with the pre-existing status-update pipeline's rows, which leave this
   field blank. In practice this only matters under a genuine race (two
   background jobs for the exact same event firing within microseconds of
   each other) — accepted as a very low-probability gap rather than risking
   a migration failure on existing data.
2. **Doctypes with no single dashboard owner for Head Approval** (Direct
   Purchase, ICSS, Top Up Fellowship) and several `Pending PI Approval`
   states with no dashboard coverage at all (Recruitment, Disbursal of
   Consultancy, ...) are deliberately unresolved — see the plan's §3 "Gaps"
   and open decision #1. Don't "fix" these by guessing a field; that was
   the original ask this whole pipeline exists to avoid.
3. **Project Staff Extension/Resignation** only ever uses the owner's own
   `piheadmentor_user_id`, not the (sometimes stale) `Project Staff
   Details.pi_id` lookup `get_pending_application` also tries. See open
   decision #5.
4. **The rate limiter excludes the row it's currently processing** when
   counting (`exclude_name`) — without this, `rate_limit_count=1` would trip
   on the very first event of any run, since by the time the check runs
   that event's own log row already exists and is committed.
   Only rows that were really queued or sent count toward the limit.
   When it trips, the extra emails are `Skipped` and **lost** (no resend), and
   the limit is across all people and forms, not per person — so pick
   `rate_limit_count` well above your busiest normal 10 minutes (check Email
   Send Logs in dry run first).
5. **The Email Manager opt-in (§5.1) is per-doctype only, not per-status.**
   A doctype can't be opted into pending-action emails for just
   `Pending Head Approval` but not `Pending PI Approval` — which states
   qualify at all is `resolver.py`'s fixed table (§4) regardless. This was a
   deliberate scope decision (per-status would have meant duplicating
   `resolver.py`'s own state-matching logic a second time, in config, for no
   real benefit) — if a future requirement genuinely needs per-status
   control, that's new work, not a bug in this one.
6. **The pending-action template is not admin-editable per doctype** (§5.1)
   — everyone gets `notifier._TEMPLATE`. Same reasoning: this pipeline's
   value is in the recipient-resolution guarantee, not in per-doctype
   branding: another deliberate scope decision, not an oversight.

---

## 8. Turning it on for real (when you're ready)

1. Confirm `email/email_config.py`'s `EMAIL_SENDING_ENABLED` — leave it
   `False` for a true dry run even with this pipeline's own `dry_run=0`.
2. Set `Pending Action Email Settings.dry_run = 1`, `enabled = 1`. Still
   nothing is resolved or logged for *any* doctype yet — step 3 turns that
   on, one doctype at a time.
3. On the **Email Manager** row for the doctype you want to pilot, tick
   "Notify Pending Approver" (`notify_pending_action`) and save. Now, for
   that doctype only, every event is fully resolved and logged (status
   `Skipped`, `final_result` starting with `"Dry-run"`) with zero risk of
   sending anything. Repeat per doctype as confidence builds — this is the
   natural "roll out one doctype at a time" lever now, instead of
   `disabled_doctypes` (step 6 still exists as the emergency *out*, this is
   the deliberate *in*).
4. Review: `frappe.get_all("Email Send Logs", filters={"notification_type":
   ["in", ["Pending Action", "Returned"]]}, fields=["reference_doctype",
   "stage", "recipient_user", "trigger_source"])` — spot-check against the
   plan's §3 recipient table and the dashboard-parity approach in its §7.
5. Only once that looks right for that doctype: `dry_run = 0`, and
   separately decide whether `EMAIL_SENDING_ENABLED` should also flip
   (that's a site-wide switch affecting the other pipeline too — see
   [`implementation.md`](implementation.md)).
6. `disabled_doctypes` remains available as the emergency *out* (§6.4) —
   note it wins over the Email Manager opt-in regardless, so it's always
   the fastest way to silence one misbehaving doctype mid-incident without
   hunting down and unticking its Email Manager row.

---

## 9. Tests

`rndopsapp/rndopsapp/email/pending_action/test_resolver.py` (32 tests) and
`test_notifier.py` (22 tests, including escaping, old-row dedupe and rate-limit counting). Run with:

```
bench --site <site> run-tests --module rndopsapp.rndopsapp.email.pending_action.test_resolver
bench --site <site> run-tests --module rndopsapp.rndopsapp.email.pending_action.test_notifier
```

Both create and delete their own `rd_test_pae_*@example.com` users (and a
`RD-TEST-PAE-DEPT` department) — safe to run on a shared dev site. Neither
ever calls real SMTP/RabbitMQ: `rabbitmq_client.publish_task` is mocked
everywhere a test reaches that far, and several tests exist specifically to
assert the shipped defaults (`enabled=0, dry_run=1`) stop everything before
that point.

`test_notifier.py`'s `_opt_in_doctype(doctype)` helper flips Email Manager's
`notify_pending_action` on for a doctype (creating a throwaway Email Manager
row if that doctype doesn't have one yet) and registers an `addCleanup` to
restore/delete it and clear the cache — every test that exercises the hook
or dispatch path for a *specific* doctype calls this first, since the real
site's Email Manager rows default to opted-out (§5.1) and would otherwise
make the whole suite depend on whatever happens to be configured on the
site it runs against.

If you add a new resolver branch (§4) or trigger path (§3), add
a test here first — this suite is what caught the two real bugs during
development (a `frappe.log_error` argument-order mix-up that silently
truncated error messages, and a resolver branch that used the wrong Travel
helper and ignored "has a project already been chosen").
