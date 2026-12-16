import smtplib
from email.message import EmailMessage

from rndopsapp.rndopsapp.email.email_config import (
    EMAIL_SENDING_ENABLED,
    FROM_SENDER as _FROM_SENDER,
    SMTP_HOST as _SMTP_HOST,
    SMTP_PORT as _SMTP_PORT,
)


def send_email_with_password(to_address: str, subject: str, description: str, html: bool = False) -> str:
    """
    Send an email from prorndadmin@iitg.ac.in via Microsoft 365 Exchange Online,
    using basic auth over STARTTLS.

    Args:
        to_address  : recipient email address
        subject     : email subject
        description : email body (plain text, or HTML if html=True)
        html        : if True, sends description as text/html; otherwise text/plain

    Returns:
        str: "sent", "skipped" (EMAIL_SENDING_ENABLED is False — nothing was
        attempted), or "failed". Previously this returned a bool with True
        covering both "sent" and "skipped" — callers (celery_app.py) then
        recorded "Success"/"Delivered" for a notification that was never
        actually sent. Kept as a 3-way string, not two bools, so a caller
        can't silently go back to treating "skipped" as truthy-success.
    """
    # One email, one recipient: refuse anything that is not exactly one address,
    # whatever the caller passes (lists joined with commas, ";", spaces, ...).
    import re
    if not re.fullmatch(r"[^\s,;<>]+@[^\s,;<>]+\.[^\s,;<>]+", (to_address or "").strip()):
        import frappe

        frappe.log_error(
            f"Refused to send '{subject}': to_address must be exactly one email address, got {to_address!r}",
            "send_email_with_password: not a single recipient",
        )
        return "failed"

    if not EMAIL_SENDING_ENABLED:
        import frappe

        frappe.logger("email").info(
            f"Email sending disabled (EMAIL_SENDING_ENABLED=False) — skipped '{subject}' to {to_address}"
        )
        return "skipped"

    try:
        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = _FROM_SENDER
        msg["To"] = to_address

        if html:
            msg.set_content("This email requires an HTML-capable client to view.")
            msg.add_alternative(description, subtype="html")
        else:
            msg.set_content(description)

        server = smtplib.SMTP(_SMTP_HOST, _SMTP_PORT, timeout=15)
        try:
            server.ehlo()
            server.starttls()
            server.ehlo()

            from rndopsapp.secrets_store import get_secret

            password = get_secret("prorndadmin_email_password")
            if not password:
                raise RuntimeError("App Secret 'prorndadmin_email_password' is not set or is disabled")
            server.login(_FROM_SENDER, password)
            server.send_message(msg)
        finally:
            server.quit()

        return "sent"

    except Exception:
        import frappe

        frappe.log_error(frappe.get_traceback(), "send_email_with_password failed")
        return "failed"
