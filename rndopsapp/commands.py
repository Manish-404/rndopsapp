import click
import frappe
from frappe.commands import get_site, pass_context


@click.command("import-legacy-mapping")
@click.argument("mapping_path", required=False)
@click.argument("proman_index_path", required=False)
@click.argument("rndops_index_path", required=False)
@click.option("--dry-run", is_flag=True, default=False, help="Report what would change without writing.")
@pass_context
def import_legacy_mapping(
	context, mapping_path=None, proman_index_path=None, rndops_index_path=None, dry_run=False
):
	"""Import the Proman / R&D OPS migration mapping into Legacy Project Mapping.

	Paths default to `legacy_import_dir` in site_config.json when omitted.
	"""
	site = get_site(context)
	frappe.init(site=site)
	frappe.connect()

	try:
		from rndopsapp.legacy.importer import import_legacy_mapping as run
		from rndopsapp.legacy.importer_api import resolve_paths

		stats = run(*resolve_paths(mapping_path, proman_index_path, rndops_index_path), dry_run=dry_run)
		warnings = stats.pop("warnings", [])

		for key, value in stats.items():
			click.echo(f"{key:<32} {value}")
		if warnings:
			click.echo(f"\n{len(warnings)} warning(s):")
			for warning in warnings[:20]:
				click.echo(f"  - {warning}")
			if len(warnings) > 20:
				click.echo(f"  ... and {len(warnings) - 20} more")
	finally:
		frappe.destroy()


@click.command("generate-legacy-mapping")
@click.option("--force", is_flag=True, default=False, help="Run even if nothing changed since the last run.")
@click.option("--no-import", is_flag=True, default=False, help="Write the workbooks but do not import them.")
@click.option(
	"--dry-run",
	is_flag=True,
	default=False,
	help="Write the workbooks to a scratch folder and dry-run the import; the live files are untouched.",
)
@click.option(
	"--out-dir",
	default=None,
	help="Folder for the workbooks of a --dry-run (default: <import dir>/_dry_run).",
)
@pass_context
def generate_legacy_mapping(context, force=False, no_import=False, dry_run=False, out_dir=None):
	"""Regenerate the three legacy-import workbooks from the file trees and the database, then import.

	The same job the scheduler runs every 30 minutes (see rndopsapp/legacy/auto_mapping.py).
	"""
	site = get_site(context)
	frappe.init(site=site)
	frappe.connect()

	try:
		from rndopsapp.legacy.auto_mapping import refresh

		stats = refresh(force=force, do_import=not no_import, dry_run=dry_run, out_dir=out_dir)
		warnings = stats.pop("warnings", [])
		import_stats = stats.pop("import", None)

		for key, value in stats.items():
			click.echo(f"{key:<36} {value}")
		if import_stats:
			click.echo("\nimport:")
			for key, value in import_stats.items():
				click.echo(f"  {key:<34} {value}")
		if warnings:
			click.echo(f"\n{len(warnings)} warning(s):")
			for warning in warnings[:20]:
				click.echo(f"  - {warning}")
			if len(warnings) > 20:
				click.echo(f"  ... and {len(warnings) - 20} more")
	finally:
		frappe.destroy()


commands = [import_legacy_mapping, generate_legacy_mapping]
