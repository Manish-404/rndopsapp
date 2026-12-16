import os, json, frappe
os.chdir("/home/orion/frappe-dev/prornd/sites")
frappe.init(site="prornd.local", sites_path="."); frappe.connect()
out="/home/orion/frappe-dev/prornd/apps/rndopsapp/docs/database/rndopsapp_doctypes.md"
D=json.load(open("/home/orion/frappe-dev/prornd/apps/rndopsapp/rndopsapp/rndopsapp/table_descriptions.json"))
mods=frappe.get_all("Module Def",filters={"app_name":"rndopsapp"},pluck="name")
dts=frappe.get_all("DocType",filters={"module":["in",mods]},fields=["name","module","istable","issingle"],order_by="module, name")
L=["# RnD Ops app — DocTypes, purpose and fields","",f"Generated from the live site. Table name = `tab<DocType>`. Descriptions come from `rndopsapp/table_descriptions.json` (edit there, then regenerate).","",f"Total DocTypes: {len(dts)}","","## Index",""]
for d in dts: L.append(f"- **{d.name}** — {D.get(d.name,'')}")
for d in dts:
    m=frappe.get_meta(d.name)
    try: n=None if d.issingle else frappe.db.count(d.name)
    except Exception: n=None
    wf=frappe.db.get_value("Workflow",{"document_type":d.name,"is_active":1},"name")
    links=sorted({f.options for f in m.fields if f.fieldtype=="Link" and f.options and f.options!=d.name})
    kids=[f"{f.fieldname} → {f.options}" for f in m.fields if f.fieldtype=="Table"]
    L+=["",f"## {d.name}","",D.get(d.name,""),"",f"- Table: `tab{d.name}`; module: {d.module}"+(" ; child table" if d.istable else "")+(" ; single" if d.issingle else "")+(f"; rows at generation: {n}" if n is not None else "")]
    if wf: L.append(f"- Workflow: `{wf}`")
    if links: L.append("- Links to: "+", ".join(links))
    if kids: L.append("- Child tables: "+", ".join(kids))
    L+=["","| Field | Label | Type | Options | Req |","|---|---|---|---|---|"]
    for f in m.fields:
        if f.fieldtype in ("Section Break","Column Break","Tab Break"): continue
        o=(f.options or "").replace("\n",", ").replace("|","/")[:80]
        L.append(f"| `{f.fieldname}` | {(f.label or '').replace('|','/')} | {f.fieldtype} | {o} | {'Y' if f.reqd else ''} |")
open(out,"w").write("\n".join(L)+"\n"); print("ok",len(dts))
