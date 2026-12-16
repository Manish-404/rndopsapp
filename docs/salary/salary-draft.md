# Salary Draft

## What it is
A **Salary Draft** is a saved, work-in-progress copy of one month's salary register. Staff save their entries while they are still editing, **before the salary is processed**. There is one Salary Draft document per month, named `YYYY-MM` (for example `2026-11`).

## What it does NOT do
Saving a draft only stores the data. It does not create payments, does not stage or publish commits, does not create a Salary Staging record, and does not send anything to the Accounts Portal. Processing the salary is a separate step.

## How it is saved
- Endpoint: `save_salary_draft(yyyy_month, draft_data, category)` in `commitPayment.py`. Allowed roles: `staff, RnD` and `System Manager`.
- `yyyy_month` must be `YYYY-MM`. `category` is `research` or `consultancy`.
- `draft_data` is a JSON object keyed by employee ID.
- The data goes into `research_draft_data` or `consultancy_draft_data` (separate fields per category).
- Saves **merge by employee ID**: only the employees sent are replaced; everyone else's saved data is kept. So callers should send only the employees they edited.
- The row is locked while saving so two simultaneous saves cannot overwrite each other.
- Read it back with `GET /api/resource/Salary Draft/<yyyy-month>`.
- `draft_data` ("Old Combined Draft") is read-only legacy data saved before research and consultancy were split; it is no longer updated.

## How it differs from Salary Staging
- **Salary Draft** (`tabSalary Draft`): editable work in progress, one doc per `YYYY-MM`.
- **Salary Staging** (`tabSalary Staging`): the processed records of a month (doc name like `2026_november`), each `PENDING_PUBLISH` or `PUBLISHED`, waiting to go to the Accounts Portal.
