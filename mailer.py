"""Email delivery.

- Gmail SMTP: announcements and app notifications (MAIL_USER, MAIL_PASSWORD, MAIL_FROM)
- SendGrid: OTP codes (SENDGRID_API_KEY, SENDGRID_FROM_EMAIL, SENDGRID_FROM_NAME)

Env vars are read at send time, so load_dotenv() in main.py has already run.
"""
from __future__ import annotations

import os
import smtplib
from email.message import EmailMessage
from email.utils import formataddr

from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content

FES_CONNECT = "FES Connect"
CAMPUS_CONNECT = "Campus Connect"

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 465
SMTP_TIMEOUT_SECONDS = 30


def _env(name: str) -> str:
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"{name} missing")
    return value


def send_smtp_email(
    *,
    subject: str,
    plain_text: str,
    html: str,
    sender_name: str,
    to: str | None = None,
    bcc: list[str] | None = None,
    attachments: list[tuple[bytes, str, str]] | None = None,
) -> None:
    """Send an HTML email with a plain-text fallback through Gmail SMTP.

    to: defaults to our own MAIL_FROM address (used when recipients are in bcc).
    attachments: (file_bytes, mime_type, filename) tuples.
    """
    mail_from = _env("MAIL_FROM")

    msg = EmailMessage()
    msg["Subject"] = subject
    msg["From"] = formataddr((sender_name, mail_from))
    msg["To"] = to or mail_from
    if bcc:
        msg["Bcc"] = ", ".join(bcc)

    msg.set_content(plain_text)
    msg.add_alternative(html, subtype="html")

    for file_bytes, mime, filename in attachments or []:
        maintype, subtype = mime.split("/")
        msg.add_attachment(file_bytes, maintype=maintype, subtype=subtype, filename=filename)

    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=SMTP_TIMEOUT_SECONDS) as server:
        server.login(_env("MAIL_USER"), _env("MAIL_PASSWORD"))
        server.send_message(msg)


def send_sendgrid_email(*, to: str, subject: str, plain_text: str, html: str):
    """Send an HTML email with a plain-text fallback through SendGrid. Returns the SendGrid response."""
    message = Mail(
        from_email=Email(_env("SENDGRID_FROM_EMAIL"), _env("SENDGRID_FROM_NAME")),
        to_emails=To(to),
        subject=subject,
        plain_text_content=Content("text/plain", plain_text),
        html_content=Content("text/html", html),
    )
    return SendGridAPIClient(_env("SENDGRID_API_KEY")).send(message)
