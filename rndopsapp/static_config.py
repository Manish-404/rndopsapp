"""
Centralized configuration for all static IPs and service URLs.
This file consolidates all hardcoded IP addresses used throughout the application.
"""

# Kafka Configuration
KAFKA_BOOTSTRAP_SERVERS = [
    '172.16.134.81:9095',
    '172.16.134.81:9096',
]

# Mattermost Configuration
MATTERMOST_BASE_URL = "http://172.16.135.118:8065"
MATTERMOST_API_URL = f"{MATTERMOST_BASE_URL}/api/v4"
MATTERMOST_POSTS_URL = f"{MATTERMOST_API_URL}/posts"

# Account Portal Configuration
ACCOUNT_PORTAL_BASE_URL = "http://172.16.134.81:18080"
# ACCOUNT_PORTAL_API and its endpoints are derived below, after the overrides.

# Minio Configuration
MINIO_ENDPOINT = "172.16.134.179:9000"
MINIO_URL = f"http://{MINIO_ENDPOINT}"

# Ollama Configuration
OLLAMA_BASE_URL = "http://172.16.117.154:11434"

# External Auth Configuration
EXTERNAL_AUTH_URL = "http://172.16.135.27:3001/auth/login"

# S3 Credentials Endpoint (Minio)
S3_CREDENTIALS_ENDPOINT = "http://172.16.134.179:9001/api/v1/service-account-credentials"

# API Methods
API_DISBURSAL_URL = "http://172.16.134.81:8000/api/method/rndopsapp.rndopsapp.doctype.disbursal_of_honorarium.disbursal_of_honorarium.save_disbursal_of_honorarium_data"

# Chatwoot Configuration
CHATWOOT_BASE_URL = "http://172.16.135.118:8066"

# Academic API base (PresenceBackend). The student email prefix is appended.
ACADEMIC_API_BASE = "http://172.16.135.27:7078/api/academic/students/by-email"

# Institute email domain used to build the User's login email.
INSTITUTE_EMAIL_DOMAIN = "iitg.ac.in"

# Loans a Co-PI gives from their own PDF (Loan Request). Accounts must debit and repay
# the employee in loan-request-event's `lenderEmployeeId`; a version that ignores it
# would charge the project PI. Set True in local_settings.py once Accounts supports it.
COPI_PDF_LOAN_ENABLED = False

# ------------------------------------------------------- per-server overrides
# Imported BEFORE the derived values below, so overriding a base (e.g.
# ACCOUNT_PORTAL_BASE_URL) also corrects everything built from it. Without that
# ordering, ACCOUNT_PORTAL_API would silently keep pointing at production.
#
# local_settings.py is gitignored - the same convention the repo already uses
# for email_config.py and credentials.json - so each server pins its own
# endpoints and a deploy can never overwrite them. This replaces
# `git update-index --skip-worktree` on this file, which protected local edits
# from `git pull` but made `git checkout -f` fail and broke CI deploys.
try:
    from rndopsapp.local_settings import *  # noqa: F401,F403
except ImportError:
    pass

# ------------------------------------------------------------ derived values
MATTERMOST_API_URL = f"{MATTERMOST_BASE_URL}/api/v4"
MATTERMOST_POSTS_URL = f"{MATTERMOST_API_URL}/posts"

ACCOUNT_PORTAL_API = f"{ACCOUNT_PORTAL_BASE_URL}/api"

# Account Portal Endpoints
ACCOUNT_PORTAL_SANCTION_DETAILS = f"{ACCOUNT_PORTAL_API}/sanction-details/addSanctionDetails"
ACCOUNT_PORTAL_COMMIT_PAYMENT = f"{ACCOUNT_PORTAL_API}/commit-payment-transactions"
ACCOUNT_PORTAL_ACCOUNT_HEAD_PAYMENTS = f"{ACCOUNT_PORTAL_API}/account-head-payments"
ACCOUNT_PORTAL_ACCOUNT_HEAD_COMMIT = f"{ACCOUNT_PORTAL_API}/account-head-commit"
ACCOUNT_PORTAL_ACCOUNT_HEAD_COMMIT_STATUS = f"{ACCOUNT_PORTAL_API}/account-head-commit/status/by-project-frap"
ACCOUNT_PORTAL_ACCOUNT_HEAD_REF_DETAILS = f"{ACCOUNT_PORTAL_API}/account-head-commit/ref-details"
ACCOUNT_PORTAL_PROJECTS = f"{ACCOUNT_PORTAL_API}/projects"
ACCOUNT_PORTAL_PROJECTS_CHANGE_NUMBER = f"{ACCOUNT_PORTAL_API}/projects"  # Used with {project_no}/change-project-number path
ACCOUNT_PORTAL_FUND_RECEIVED = f"{ACCOUNT_PORTAL_API}/fund-received/addFundReceived"
ACCOUNT_PORTAL_ACCOUNT_HEADS = f"{ACCOUNT_PORTAL_API}/account-heads/createAccountHead"

MINIO_URL = f"http://{MINIO_ENDPOINT}"
