"""Email templates: one module per email.

Each module has a `build_*_email` (HTML) and, where the email has one,
a `build_*_text` (plain-text fallback). Import them from here:

    from email_templates import build_welcome_email, build_welcome_text
"""

from .announcement import build_announcement_email
from .welcome import build_welcome_email, build_welcome_text
from .marketplace_welcome import build_marketplace_welcome_email, build_marketplace_welcome_text
from .id_submitted import build_id_submitted_email, build_id_submitted_text
from .id_approved import build_id_approved_email, build_id_approved_text
from .id_rejected import build_id_rejected_email, build_id_rejected_text
from .proposal_created import build_proposal_created_email, build_proposal_created_text
from .invite_sent import build_invite_sent_email, build_invite_sent_text
from .invite_accepted import build_invite_accepted_email, build_invite_accepted_text
from .invite_declined import build_invite_declined_email, build_invite_declined_text
from .otp import build_otp_email, build_otp_text

__all__ = [
    "build_announcement_email",
    "build_welcome_email",
    "build_welcome_text",
    "build_marketplace_welcome_email",
    "build_marketplace_welcome_text",
    "build_id_submitted_email",
    "build_id_submitted_text",
    "build_id_approved_email",
    "build_id_approved_text",
    "build_id_rejected_email",
    "build_id_rejected_text",
    "build_proposal_created_email",
    "build_proposal_created_text",
    "build_invite_sent_email",
    "build_invite_sent_text",
    "build_invite_accepted_email",
    "build_invite_accepted_text",
    "build_invite_declined_email",
    "build_invite_declined_text",
    "build_otp_email",
    "build_otp_text",
]
