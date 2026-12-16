"""Regenerates docs/database/workflow_states.md from the live Workflow records.
Run: cd <bench>/sites && ../env/bin/python -I <this file>   (edit SITE / paths if needed)"""
import os, frappe
BENCH = "/home/orion/frappe-dev/prornd"
os.chdir(BENCH + "/sites"); frappe.init(site="prornd.local", sites_path="."); frappe.connect()
out = BENCH + "/apps/rndopsapp/docs/database/workflow_states.md"
docstatus = {0: "Draft", 1: "Submitted", 2: "Cancelled"}
wfs = frappe.get_all("Workflow", filters={"is_active": 1}, fields=["name", "document_type"], order_by="document_type")
L = ["# Workflow states of every form", "",
     "Generated from the active Workflow records. A form's current state is in the `workflow_state` column of its table `tab<DocType>`.",
     "To count forms by state: `SELECT workflow_state, COUNT(*) FROM `tab<DocType>` GROUP BY workflow_state`.", "",
     f"Active workflows: {len(wfs)}", "", "## Index", ""]
for w in wfs: L.append(f"- {w.document_type} (`{w.name}`)")
by_state = {}
for w in wfs:
    dt = w.document_type
    try: total = frappe.db.count(dt)
    except Exception: total = None
    try: counts = dict(frappe.db.sql(f"select workflow_state, count(*) from `tab{dt}` group by 1"))
    except Exception: counts = {}
    states = frappe.get_all("Workflow Document State", filters={"parent": w.name}, fields=["state", "doc_status", "allow_edit", "update_field", "update_value"], order_by="idx")
    trans = frappe.get_all("Workflow Transition", filters={"parent": w.name}, fields=["state", "action", "next_state", "allowed"], order_by="idx")
    L += ["", f"## {dt}", "", f"Workflow `{w.name}`; table `tab{dt}`; rows: {total}", "",
          "| State | Docstatus | Who can edit | Forms now |", "|---|---|---|---|"]
    for s in states:
        by_state.setdefault(s.state, []).append(dt)
        L.append(f"| {s.state} | {docstatus.get(int(s.doc_status or 0), s.doc_status)} | {s.allow_edit or ''} | {counts.get(s.state, 0)} |")
    extra = {k: v for k, v in counts.items() if k not in {s.state for s in states} and k}
    if extra: L.append(f"\nStates found in data but not in the workflow: " + ", ".join(f"{k} ({v})" for k, v in extra.items()))
    L += ["", "| From state | Action | To state | Role |", "|---|---|---|---|"]
    for t in trans: L.append(f"| {t.state} | {t.action} | {t.next_state} | {t.allowed} |")
L += ["", "## Which forms use each state", ""]
for st in sorted(by_state): L.append(f"- **{st}**: " + ", ".join(sorted(set(by_state[st]))))
open(out, "w").write("\n".join(L) + "\n"); print("ok", len(wfs), len(by_state))
