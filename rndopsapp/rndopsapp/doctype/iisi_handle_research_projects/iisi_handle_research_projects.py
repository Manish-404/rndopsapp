# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

DOCTYPE = "IISI handle research Projects"
EDITABLE_FIELDS = (
	"project_number",
	"old_project_no",
	"whome_do_you_want_to_show_this",
	"select_color_to_highlight",
	"project_category",
	"title",
	"description",
)


class IISIhandleresearchProjects(Document):
	pass


def _resolve_project(value):
	"""Accepts a Project Registration name or its project_no and returns the name."""
	value = (value or "").strip()
	if not value:
		frappe.throw("project_number is required")
	if frappe.db.exists("Project Registration", value):
		return value
	name = frappe.db.get_value("Project Registration", {"project_no": value})
	if not name:
		frappe.throw(f"Project {value} not found", frappe.DoesNotExistError)
	return name


def _with_project_details(rows):
	"""Adds project_no and project_title so callers can match rows against salary records."""
	names = [r.get("project_number") for r in rows if r.get("project_number")]
	projects = {
		p.name: p
		for p in frappe.get_all(
			"Project Registration",
			filters={"name": ["in", names or [""]]},
			fields=["name", "project_no", "project_title"],
		)
	}
	for r in rows:
		project = projects.get(r.get("project_number")) or {}
		r["project_no"] = project.get("project_no")
		r["project_title"] = project.get("project_title")
	return rows


def _serialize(doc):
	row = {field: doc.get(field) for field in EDITABLE_FIELDS}
	row["name"] = doc.name
	return _with_project_details([row])[0]


@frappe.whitelist()
def get_research_highlights(show_to=None):
	"""All highlighted projects, optionally only those for 'IISI HR Staff' or 'R&D HR Staff'."""
	filters = {"whome_do_you_want_to_show_this": show_to} if show_to else {}
	rows = frappe.get_list(
		DOCTYPE,
		filters=filters,
		fields=["name", *EDITABLE_FIELDS],
		order_by="modified desc",
		limit_page_length=0,
	)
	return _with_project_details(rows)


@frappe.whitelist()
def get_research_highlight(name):
	doc = frappe.get_doc(DOCTYPE, name)
	doc.check_permission("read")
	return _serialize(doc)


@frappe.whitelist(methods=["POST"])
def create_research_highlight(
	project_number,
	whome_do_you_want_to_show_this=None,
	select_color_to_highlight=None,
	project_category=None,
	description=None,
	title=None,
	old_project_no=None,
):
	doc = frappe.get_doc({
		"doctype": DOCTYPE,
		"project_number": _resolve_project(project_number),
		"whome_do_you_want_to_show_this": whome_do_you_want_to_show_this,
		"select_color_to_highlight": select_color_to_highlight,
		"project_category": project_category,
		"title": title,
		"old_project_no": old_project_no,
		"description": description,
	})
	doc.insert()
	return _serialize(doc)


@frappe.whitelist(methods=["POST", "PUT"])
def update_research_highlight(name, **kwargs):
	"""Updates only the fields that are sent."""
	doc = frappe.get_doc(DOCTYPE, name)
	changes = {k: v for k, v in kwargs.items() if k in EDITABLE_FIELDS}
	if "project_number" in changes:
		changes["project_number"] = _resolve_project(changes["project_number"])
	doc.update(changes)
	doc.save()
	return _serialize(doc)


@frappe.whitelist(methods=["POST", "DELETE"])
def delete_research_highlight(name):
	frappe.delete_doc(DOCTYPE, name)
	return {"status": "success", "name": name}
