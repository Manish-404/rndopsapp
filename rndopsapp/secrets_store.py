"""Read app credentials from the encrypted 'App Secret' DocType instead of hardcoding them.

A hash cannot be turned back into the password, and these values must be sent to other systems, so they
are ENCRYPTED, not hashed: Frappe's Password field keeps them in __Auth, encrypted with the site's
`encryption_key` (sites/<site>/site_config.json). Whoever can read the database but not that key cannot
read the values. Only System Manager can open the DocType, and the value is always shown masked.

    from rndopsapp.secrets_store import get_secret, secret_matches, bearer

    token = bearer("mattermost_token")                  # "Bearer ..." or None
    if secret_matches(password, "admin_action_password"):   # constant-time compare; False if missing/disabled

Fails closed: a missing or disabled key returns the default (None), and secret_matches() returns False.

Works anywhere. Inside a request it uses the request's database connection. In a place with no Frappe
context (a fire-and-forget thread, or the Celery worker process) it opens its own short connection to the
site, reads the value and closes it again. The site is the one this process last served, or the FRAPPE_SITE
environment variable. So callers never have to pre-read a secret or pass it through an environment variable.
"""

import hmac
import os
import time
from contextlib import contextmanager

import frappe

DOCTYPE = "App Secret"
_TTL_SECONDS = 60  # a rotated value is picked up within a minute, also in long-running consumers
_cache = {}
_warned = set()
_known = {"site": None, "sites_path": None}  # remembered from the last request this process served


def _has_context():
	return bool(getattr(frappe.local, "site", None) and getattr(frappe.local, "db", None))


def _site():
	if getattr(frappe.local, "site", None):
		_known["site"] = frappe.local.site
		_known["sites_path"] = getattr(frappe.local, "sites_path", None)
	return _known["site"] or os.environ.get("FRAPPE_SITE")


@contextmanager
def _db():
	"""The request's connection if there is one; otherwise a private short-lived connection to the site."""
	if _has_context():
		yield True
		return
	site = _site()
	if not site:
		yield False
		return
	frappe.init(site=site, sites_path=_known["sites_path"] or os.environ.get("FRAPPE_SITES_PATH") or ".")
	frappe.connect()
	try:
		yield True
	finally:
		frappe.destroy()


def _cache_key(key):
	return (_site(), key)


def clear_cache(key=None):
	for k in [k for k in _cache if key is None or k[1] == key]:
		_cache.pop(k, None)


def get_secret(key, default=None):
	"""The decrypted value of an enabled App Secret, else `default`."""
	key = (key or "").strip().lower()
	ck = _cache_key(key)
	hit = _cache.get(ck)
	if hit and time.time() - hit[0] < _TTL_SECONDS:
		return hit[1] if hit[1] is not None else default

	value, readable = None, False
	try:
		with _db() as readable:
			if readable:
				if frappe.db.get_value(DOCTYPE, key, "enabled"):
					from frappe.utils.password import get_decrypted_password

					value = get_decrypted_password(DOCTYPE, key, "secret_value", raise_exception=False)
				if value is None and ck not in _warned:
					_warned.add(ck)  # log once per process, while the connection is still open
					frappe.log_error(f"App Secret '{key}' is missing or disabled", "App Secret missing")
	except Exception:
		readable = False
	if value is None and not readable:
		return default  # no database reachable right now: do not cache the miss
	_cache[ck] = (time.time(), value)
	return value if value is not None else default


def bearer(key):
	"""'Bearer <value>' for an Authorization header, or None when the secret is missing."""
	value = get_secret(key)
	return f"Bearer {value}" if value else None


def secret_matches(candidate, key):
	"""Constant-time comparison of what a person typed with a stored secret. False when it is not set."""
	expected = get_secret(key)
	if not expected or candidate is None:
		return False
	return hmac.compare_digest(str(candidate).encode(), str(expected).encode())
