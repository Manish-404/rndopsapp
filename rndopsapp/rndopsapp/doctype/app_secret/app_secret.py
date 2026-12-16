# Copyright (c) 2026, rndops and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.utils import now_datetime


class AppSecret(Document):
	def validate(self):
		self.secret_key = (self.secret_key or "").strip().lower()
		if not self.secret_key.replace("_", "").isalnum():
			frappe.throw("Key may contain only letters, digits and underscores.")
		if self.is_new() or self.has_value_changed("secret_value"):
			self.last_rotated = now_datetime()

	def on_update(self):
		from rndopsapp.secrets_store import clear_cache

		clear_cache(self.secret_key)

	def on_trash(self):
		from rndopsapp.secrets_store import clear_cache

		clear_cache(self.secret_key)
