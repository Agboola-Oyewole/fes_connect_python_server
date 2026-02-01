import json
import os
import random
import smtplib
import tempfile
import time
from email.message import EmailMessage
from email.utils import formataddr
from pathlib import Path
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, Security, HTTPException, status
from fastapi.security.api_key import APIKeyHeader
from google import genai
from pydantic import BaseModel
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, Email, To, Content

from email_templates import (
    build_announcement_email,
    build_welcome_email,
    build_marketplace_welcome_email,
    build_id_submitted_email,
    build_id_approved_email,
    build_id_rejected_email,
    build_proposal_created_email,
    build_invite_sent_email,
    build_invite_accepted_email,
    build_invite_declined_email
)

# =========================================================
# ENV + GEMINI CLIENT
# =========================================================
load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    raise RuntimeError("GEMINI_API_KEY missing")

API_KEY = os.getenv("FES_CONNECT_API_KEY")
if not API_KEY:
    raise RuntimeError("FES_CONNECT_API_KEY missing")

SENDGRID_FROM_EMAIL = os.getenv("SENDGRID_FROM_EMAIL")
if not SENDGRID_FROM_EMAIL:
    raise RuntimeError("SENDGRID_FROM_EMAIL missing")

SENDGRID_FROM_NAME = os.getenv("SENDGRID_FROM_NAME")
if not SENDGRID_FROM_NAME:
    raise RuntimeError("SENDGRID_FROM_NAME missing")

SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")
if not SENDGRID_API_KEY:
    raise RuntimeError("SENDGRID_API_KEY missing")

client = genai.Client(api_key=GEMINI_KEY)

OTP_STORE = {}  # email -> {otp, expires_at}

# =========================================================
# FASTAPI APP
# =========================================================
app = FastAPI(title="FES-Connect Gemini AI")

api_key_header = APIKeyHeader(name="x-api-key", auto_error=False)


def verify_api_key(api_key: str = Security(api_key_header)):
    if api_key != API_KEY:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )


# =========================================================
# REQUEST MODELS
# =========================================================
class FileRequest(BaseModel):
    fileUrl: str


class EmailRequest(BaseModel):
    title: str
    caption: str
    emails: list[str]
    files: list[str] = []
    type: str  # "announcement"


class WelcomeRequest(BaseModel):
    email: str
    username: str
    is_marketplace: bool = False  # Optional flag to determine email type


class IDSubmittedRequest(BaseModel):
    admin_email: str
    applicant_name: str
    matric_no: str


class IDApprovedRequest(BaseModel):
    email: str
    applicant_name: str


class IDRejectedRequest(BaseModel):
    email: str
    applicant_name: str


class ProposalCreatedRequest(BaseModel):
    seller_email: str
    seller_name: str
    buyer_name: str
    listing_title: str
    price: str


class InviteSentRequest(BaseModel):
    freelancer_email: str
    freelancer_name: str
    client_name: str
    job_title: str


class InviteAcceptedRequest(BaseModel):
    client_email: str
    client_name: str
    freelancer_name: str
    job_title: str


class InviteDeclinedRequest(BaseModel):
    client_email: str
    client_name: str
    freelancer_name: str
    job_title: str


class SendOtpRequest(BaseModel):
    email: str


class VerifyOtpRequest(BaseModel):
    email: str
    otp: str


# =========================================================
# FILE HANDLING
# =========================================================
SUPPORTED_DIRECT = {
    ".pdf": "application/pdf",
    ".png": "image/png",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".webp": "image/webp",
}


def download_file(url: str) -> Path:
    parsed = urlparse(url)
    filename = Path(parsed.path).name
    suffix = Path(filename).suffix or ".bin"

    res = requests.get(url, timeout=30)
    res.raise_for_status()

    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=suffix)
    tmp.write(res.content)
    tmp.close()

    return Path(tmp.name)


def prepare_file(url: str) -> tuple[bytes, str]:
    file_path = download_file(url)
    ext = file_path.suffix.lower()

    if ext in SUPPORTED_DIRECT:
        mime = SUPPORTED_DIRECT[ext]
        return file_path.read_bytes(), mime

    raise ValueError(f"Unsupported file type: {ext}")


# =========================================================
# GEMINI CALL
# =========================================================
def gemini_with_file(file_bytes: bytes, mime: str, prompt: str) -> dict:
    response = client.models.generate_content(
        model="gemini-2.5-pro",
        contents=[
            {
                "role": "user",
                "parts": [
                    {
                        "inline_data": {
                            "mime_type": mime,
                            "data": file_bytes,
                        }
                    },
                    {"text": prompt},
                ],
            }
        ],
    )
    raw_text = response.text

    # Clean any ```json wrapping
    cleaned = raw_text.replace("```json", "").replace("```", "").strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {"raw": cleaned}


# =========================================================
# HEALTH CHECK
# =========================================================
@app.get("/", dependencies=[Security(verify_api_key)])
def health():
    return {"status": "Gemini AI online"}


# =========================================================
# SUMMARY
# =========================================================
@app.post("/summary", dependencies=[Security(verify_api_key)])
def summary(req: FileRequest):
    try:
        file_bytes, mime = prepare_file(req.fileUrl)

        prompt = """
You are FES-Connect AI.

TASK:
1. Read the document fully
2. Produce:
   - Summary paragraph
   - Bullet points
   - Key terms with definitions
   - TLDR

Return STRICT JSON:

{
  "summary": "...",
  "bullets": ["..."],
  "key_terms": ["term - definition"],
  "tldr": "..."
}
"""
        result = gemini_with_file(file_bytes, mime, prompt)
        return result

    except Exception as e:
        return {"error": str(e)}


# =========================================================
# QUESTIONS
# =========================================================
@app.post("/questions", dependencies=[Security(verify_api_key)])
def questions(req: FileRequest):
    try:
        file_bytes, mime = prepare_file(req.fileUrl)

        prompt = """
You are FES-Connect ExamAI.

Generate questions STRICTLY from the document.

REQUIREMENTS:
- 5 short-answer
- 3 medium
- 2 long-form
- Include difficulty and type

Return JSON ONLY:

{
  "questions": [
    {
      "id": "q1",
      "question": "...",
      "difficulty": "medium",
      "type": "short_answer"
    }
  ]
}
"""
        result = gemini_with_file(file_bytes, mime, prompt)
        return result


    except Exception as e:
        return {"error": str(e)}


# =========================================================
# ANSWERS
# =========================================================
@app.post("/answer", dependencies=[Security(verify_api_key)])
def answers(req: FileRequest):
    try:
        file_bytes, mime = prepare_file(req.fileUrl)

        prompt = """
Extract all questions from this document
AND answer each step-by-step.

Return JSON ONLY:

{
  "answers": [
    {
      "question": "...",
      "final": "...",
      "steps": ["...", "..."],
      "explanation": "..."
    }
  ]
}
"""
        result = gemini_with_file(file_bytes, mime, prompt)
        return result

    except Exception as e:
        return {"error": str(e)}


# =========================================================
# ANNOUNCEMENTS EMAIL SENDING
# =========================================================
@app.post("/send_mail", dependencies=[Security(verify_api_key)])
def send_email(req: EmailRequest):
    try:
        msg = EmailMessage()
        msg["Subject"] = req.title
        # Correctly format "FESConnect <your_email@example.com>"
        msg["From"] = formataddr(("FES Connect", os.getenv("MAIL_FROM")))
        msg["To"] = os.getenv("MAIL_FROM")
        msg["Bcc"] = ", ".join(req.emails)

        # Plain-text fallback
        raw_caption = req.caption
        html_caption = raw_caption.replace("\n", "<br/>")

        msg.set_content(raw_caption)

        # Setting the title to all caps
        title_caps = req.title.upper()

        # HTML version
        html = build_announcement_email(
            title=title_caps,
            caption=html_caption
        )
        msg.add_alternative(html, subtype="html")

        # Attachments
        for url in req.files:
            file_bytes, mime = prepare_file(url)
            maintype, subtype = mime.split("/")
            filename = Path(urlparse(url).path).name

            msg.add_attachment(
                file_bytes,
                maintype=maintype,
                subtype=subtype,
                filename=filename,
            )

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(
                os.getenv("MAIL_USER"),
                os.getenv("MAIL_PASSWORD")
            )
            server.send_message(msg)

        return {"status": "emails_sent", "count": len(req.emails)}
    except Exception as e:
        print("❌ Failed to send announcement email:", e)
        return {"error": str(e)}


# =========================================================
# WELCOME EMAIL SENDING
# =========================================================
@app.post("/welcome_mail", dependencies=[Security(verify_api_key)])
def send_welcome_email(req: WelcomeRequest):
    try:
        msg = EmailMessage()

        # Determine subject and HTML based on marketplace flag
        if req.is_marketplace:
            msg["Subject"] = "Welcome to Campus Connect!"
            html = build_marketplace_welcome_email(req.username)
            plain_text = f"Welcome {req.username} to Campus Connect! Check your email client to view this message."
        else:
            msg["Subject"] = "Welcome to FES Connect!"
            html = build_welcome_email(req.username)
            plain_text = f"Welcome {req.username} to FES Connect! Check your email client to view this message."

        msg["From"] = formataddr(("FES Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.email

        # Plain-text fallback first
        msg.set_content(plain_text)

        # HTML version second
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        email_type = "marketplace" if req.is_marketplace else "community"
        return {
            "status": "welcome_email_sent",
            "email": req.email,
            "type": email_type
        }

    except Exception as e:
        print("❌ Failed to send welcome email:", e)
        return {"error": str(e)}


# =========================================================
# ID VERIFICATION EMAIL ENDPOINTS
# =========================================================

@app.post("/id_submitted_mail", dependencies=[Security(verify_api_key)])
def send_id_submitted_email(req: IDSubmittedRequest):
    """Send email to admin when a user submits their ID for verification"""
    try:
        msg = EmailMessage()
        msg["Subject"] = "🆔 New ID Verification Request"
        msg["From"] = formataddr(("Campus Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.admin_email

        # Plain-text fallback
        plain_text = f"""
Campus Connect - ID Verification Request

A new student has submitted their ID for verification:

Name: {req.applicant_name}
Matric Number: {req.matric_no}
Status: PENDING REVIEW

Please review the submitted student ID and either approve or reject the verification request.

---
Campus Connect Admin Notification
© 2026 Campus Connect · University of Lagos
        """

        html = build_id_submitted_email(req.applicant_name, req.matric_no)

        msg.set_content(plain_text)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        print(f"✅ ID submission notification sent to admin for {req.applicant_name}")
        return {
            "status": "id_submitted_email_sent",
            "admin_email": req.admin_email,
            "applicant": req.applicant_name
        }

    except Exception as e:
        print("❌ Failed to send ID submitted email:", e)
        return {"error": str(e)}


@app.post("/id_approved_mail", dependencies=[Security(verify_api_key)])
def send_id_approved_email(req: IDApprovedRequest):
    """Send email to applicant when their ID is approved"""
    try:
        msg = EmailMessage()
        msg["Subject"] = "✅ ID Verification Approved!"
        msg["From"] = formataddr(("Campus Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.email

        # Plain-text fallback
        plain_text = f"""
Congratulations, {req.applicant_name}!

Your student ID has been successfully verified. You're now a verified seller on Campus Connect!

What You Can Do Now:
- Create Listings: Start listing your items for sale
- Connect with Buyers: Use our secure messaging system
- Build Your Reputation: Earn positive reviews

Get started at: https://fes-marketplace.netlify.app/create-listing

---
Campus Connect
© 2026 Campus Connect · University of Lagos
        """

        html = build_id_approved_email(req.applicant_name)

        msg.set_content(plain_text)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        print(f"✅ ID approval email sent to {req.email}")
        return {
            "status": "id_approved_email_sent",
            "email": req.email,
            "applicant": req.applicant_name
        }

    except Exception as e:
        print("❌ Failed to send ID approved email:", e)
        return {"error": str(e)}


@app.post("/id_rejected_mail", dependencies=[Security(verify_api_key)])
def send_id_rejected_email(req: IDRejectedRequest):
    """Send email to applicant when their ID is rejected"""
    try:
        msg = EmailMessage()
        msg["Subject"] = "⚠️ ID Verification Needs Attention"
        msg["From"] = formataddr(("Campus Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.email

        # Plain-text fallback
        plain_text = f"""
Hi {req.applicant_name},

We couldn't verify your student ID at this time.

Common Issues:
- Photo quality may be blurry or unclear
- Information not fully visible
- Invalid or expired document

How to Submit a Better Photo:
1. Use good lighting
2. Place ID on solid surface
3. Ensure all text is clearly visible
4. Take photo straight-on
5. Include entire ID in frame

Resubmit your ID at: https://fes-marketplace.netlify.app/profile/verification

Need help? Contact: support@fesconnect.com

---
Campus Connect
© 2026 Campus Connect · University of Lagos
        """

        html = build_id_rejected_email(req.applicant_name)

        msg.set_content(plain_text)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        print(f"✅ ID rejection email sent to {req.email}")
        return {
            "status": "id_rejected_email_sent",
            "email": req.email,
            "applicant": req.applicant_name
        }

    except Exception as e:
        print("❌ Failed to send ID rejected email:", e)
        return {"error": str(e)}


# =========================================================
# PROPOSAL & INVITE EMAIL ENDPOINTS
# =========================================================

@app.post("/proposal_created_mail", dependencies=[Security(verify_api_key)])
def send_proposal_created_email(req: ProposalCreatedRequest):
    """Send email to seller when they receive a new proposal"""
    try:
        msg = EmailMessage()
        msg["Subject"] = "📨 New Proposal Received"
        msg["From"] = formataddr(("Campus Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.seller_email

        # Plain-text fallback
        plain_text = f"""
Campus Connect - New Proposal

Hi {req.seller_name},

You've received a new proposal from {req.buyer_name}!

Listing: {req.listing_title}
Proposed Price: ₦{req.price}

Review the proposal and respond through the chat. You can accept, counter-offer, or decline.

View Proposal: https://fes-marketplace.netlify.app/chats

---
Campus Connect
© 2026 Campus Connect · University of Lagos
        """

        html = build_proposal_created_email(
            req.seller_name,
            req.buyer_name,
            req.listing_title,
            req.price
        )

        msg.set_content(plain_text)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        print(f"✅ Proposal notification sent to {req.seller_email}")
        return {
            "status": "proposal_email_sent",
            "seller_email": req.seller_email,
            "buyer": req.buyer_name
        }

    except Exception as e:
        print("❌ Failed to send proposal email:", e)
        return {"error": str(e)}


@app.post("/invite_sent_mail", dependencies=[Security(verify_api_key)])
def send_invite_sent_email(req: InviteSentRequest):
    """Send email to freelancer when they receive a job invite"""
    try:
        msg = EmailMessage()
        msg["Subject"] = "💼 New Job Invite"
        msg["From"] = formataddr(("Campus Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.freelancer_email

        # Plain-text fallback
        plain_text = f"""
Campus Connect - New Job Invite

Hi {req.freelancer_name},

{req.client_name} invited you to a job!

Job: {req.job_title}

You were handpicked for this opportunity. Review the job details and accept or decline the invite.

View Invite: https://fes-marketplace.netlify.app/jobs/invites

Good luck!

---
Campus Connect
© 2026 Campus Connect · University of Lagos
        """

        html = build_invite_sent_email(
            req.freelancer_name,
            req.client_name,
            req.job_title
        )

        msg.set_content(plain_text)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        print(f"✅ Invite notification sent to {req.freelancer_email}")
        return {
            "status": "invite_email_sent",
            "freelancer_email": req.freelancer_email,
            "client": req.client_name
        }

    except Exception as e:
        print("❌ Failed to send invite email:", e)
        return {"error": str(e)}


@app.post("/invite_accepted_mail", dependencies=[Security(verify_api_key)])
def send_invite_accepted_email(req: InviteAcceptedRequest):
    """Send email to client when freelancer accepts their invite"""
    try:
        msg = EmailMessage()
        msg["Subject"] = "🎉 Invite Accepted!"
        msg["From"] = formataddr(("Campus Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.client_email

        # Plain-text fallback
        plain_text = f"""
Campus Connect - Invite Accepted

Great news, {req.client_name}!

{req.freelancer_name} has accepted your job invite for "{req.job_title}"!

What's Next:
- Start communication to discuss project details
- Set clear expectations on timeline and deliverables
- Clarify payment terms

View Job: https://fes-marketplace.netlify.app/jobs

Wishing you a successful collaboration!

---
Campus Connect
© 2026 Campus Connect · University of Lagos
        """

        html = build_invite_accepted_email(
            req.client_name,
            req.freelancer_name,
            req.job_title
        )

        msg.set_content(plain_text)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        print(f"✅ Invite accepted notification sent to {req.client_email}")
        return {
            "status": "invite_accepted_email_sent",
            "client_email": req.client_email,
            "freelancer": req.freelancer_name
        }

    except Exception as e:
        print("❌ Failed to send invite accepted email:", e)
        return {"error": str(e)}


@app.post("/invite_declined_mail", dependencies=[Security(verify_api_key)])
def send_invite_declined_email(req: InviteDeclinedRequest):
    """Send email to client when freelancer declines their invite"""
    try:
        msg = EmailMessage()
        msg["Subject"] = "📋 Invite Declined"
        msg["From"] = formataddr(("Campus Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.client_email

        # Plain-text fallback
        plain_text = f"""
Campus Connect - Invite Update

Hi {req.client_name},

{req.freelancer_name} has declined your job invite for "{req.job_title}".

Don't worry! You can:
- Find other qualified freelancers in our marketplace
- Post your job publicly to receive applications

Freelancers may decline for various reasons like schedule conflicts or skill mismatch. Keep searching for the perfect match!

Find Freelancers: https://fes-marketplace.netlify.app/freelancers

---
Campus Connect
© 2026 Campus Connect · University of Lagos
        """

        html = build_invite_declined_email(
            req.client_name,
            req.freelancer_name,
            req.job_title
        )

        msg.set_content(plain_text)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        print(f"✅ Invite declined notification sent to {req.client_email}")
        return {
            "status": "invite_declined_email_sent",
            "client_email": req.client_email,
            "freelancer": req.freelancer_name
        }

    except Exception as e:
        print("❌ Failed to send invite declined email:", e)
        return {"error": str(e)}


# =========================================================
# OTP EMAIL
# =========================================================

def build_otp_email_html(otp: str) -> str:
    """Build professional HTML email for OTP"""
    return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Campus Connect Verification</title>
</head>
<body style="margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif; background-color: #f4f4f4;">
    <table role="presentation" style="width: 100%; border-collapse: collapse; background-color: #f4f4f4;" cellpadding="0" cellspacing="0">
        <tr>
            <td align="center" style="padding: 40px 20px;">
                <table role="presentation" style="max-width: 600px; width: 100%; border-collapse: collapse; background-color: #ffffff; border-radius: 12px; overflow: hidden; box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);" cellpadding="0" cellspacing="0">

                    <!-- Header -->
                    <tr>
                        <td style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 40px 30px; text-align: center;">
                            <h1 style="margin: 0; color: #ffffff; font-size: 28px; font-weight: 700; letter-spacing: -0.5px;">
                                Campus Connect
                            </h1>
                            <p style="margin: 8px 0 0; color: rgba(255, 255, 255, 0.9); font-size: 14px;">
                                Email Verification
                            </p>
                        </td>
                    </tr>

                    <!-- Content -->
                    <tr>
                        <td style="padding: 40px 30px;">
                            <h2 style="margin: 0 0 16px; color: #1a1a1a; font-size: 24px; font-weight: 600;">
                                Verify Your Email
                            </h2>
                            <p style="margin: 0 0 24px; color: #666666; font-size: 16px; line-height: 1.6;">
                                Use the verification code below to verify your email:
                            </p>

                            <!-- OTP Box -->
                            <table role="presentation" style="width: 100%; border-collapse: collapse; margin: 30px 0;" cellpadding="0" cellspacing="0">
                                <tr>
                                    <td align="center">
                                        <div style="display: inline-block; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 20px 40px; border-radius: 10px; box-shadow: 0 4px 12px rgba(102, 126, 234, 0.4);">
                                            <span style="font-size: 36px; font-weight: 700; color: #ffffff; letter-spacing: 8px; font-family: 'Courier New', monospace;">
                                                {otp}
                                            </span>
                                        </div>
                                    </td>
                                </tr>
                            </table>

                            <!-- Info Box -->
                            <table role="presentation" style="width: 100%; border-collapse: collapse; margin: 30px 0; background-color: #f8f9fa; border-radius: 8px; padding: 20px;" cellpadding="0" cellspacing="0">
                                <tr>
                                    <td>
                                        <p style="margin: 0 0 12px; color: #495057; font-size: 14px; line-height: 1.6;">
                                            <strong>⏱️ Valid for 5 minutes</strong>
                                        </p>
                                        <p style="margin: 0; color: #6c757d; font-size: 13px; line-height: 1.5;">
                                            If you didn't request this code, please ignore this email. Your account is secure.
                                        </p>
                                    </td>
                                </tr>
                            </table>

                            <!-- Security Notice -->
                            <div style="margin-top: 30px; padding: 16px; background-color: #fff3cd; border-left: 4px solid #ffc107; border-radius: 4px;">
                                <p style="margin: 0; color: #856404; font-size: 13px; line-height: 1.5;">
                                    <strong>🔒 Security Tip:</strong> Never share this code with anyone. Campus Connect staff will never ask for your verification code.
                                </p>
                            </div>
                        </td>
                    </tr>

                    <!-- Footer -->
                    <tr>
                        <td style="padding: 30px; background-color: #f8f9fa; text-align: center; border-top: 1px solid #e9ecef;">
                            <p style="margin: 0 0 8px; color: #6c757d; font-size: 13px;">
                                This is an automated message from Campus Connect
                            </p>
                            <p style="margin: 0; color: #adb5bd; font-size: 12px;">
                                © 2026 Campus Connect. All rights reserved.
                            </p>
                        </td>
                    </tr>

                </table>
            </td>
        </tr>
    </table>
</body>
</html>
"""


@app.post("/send_email_otp", dependencies=[Security(verify_api_key)])
def send_email_otp(req: SendOtpRequest):
    try:
        # Validate SendGrid configuration
        if not SENDGRID_API_KEY:
            raise HTTPException(
                status_code=500,
                detail="SendGrid API key not configured"
            )

        if not SENDGRID_FROM_EMAIL:
            raise HTTPException(
                status_code=500,
                detail="SendGrid from email not configured"
            )

        # Generate OTP
        otp = str(random.randint(100000, 999999))
        expires_at = time.time() + 300  # 5 minutes

        OTP_STORE[req.email] = {
            "otp": otp,
            "expires_at": expires_at,
        }

        # Plain text version
        plain_text = f"""
FES CONNECT - EMAIL VERIFICATION
================================

Your verification code is:

    {otp}

This code expires in 5 minutes.

If you didn't request this code, please ignore this email.

---
FES Connect Team
© 2025 FES Connect. All rights reserved.
        """

        # Create SendGrid message
        message = Mail(
            from_email=Email(SENDGRID_FROM_EMAIL, SENDGRID_FROM_NAME),
            to_emails=To(req.email),
            subject="Your FES Connect Verification Code",
            plain_text_content=Content("text/plain", plain_text),
            html_content=Content("text/html", build_otp_email_html(otp))
        )

        # Send email via SendGrid
        sg = SendGridAPIClient(SENDGRID_API_KEY)
        response = sg.send(message)

        print(f"✅ OTP sent to {req.email} via SendGrid")
        print(f"   Status Code: {response.status_code}")
        print(f"   OTP: {otp} (Debug only - remove in production)")

        return {
            "status": "otp_sent",
            "email": req.email,
            "message": "Verification code sent successfully"
        }

    except Exception as e:
        print(f"❌ SendGrid Error: {e}")

        # Provide helpful error messages
        if "API key" in str(e).lower():
            raise HTTPException(
                status_code=500,
                detail="SendGrid authentication failed. Check your API key."
            )
        elif "from email" in str(e).lower() or "verified" in str(e).lower():
            raise HTTPException(
                status_code=500,
                detail="Sender email not verified in SendGrid. Please verify your sender identity."
            )
        else:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to send email: {str(e)}"
            )


@app.post("/verify_email_otp", dependencies=[Security(verify_api_key)])
def verify_email_otp(req: VerifyOtpRequest):
    record = OTP_STORE.get(req.email)

    if not record:
        raise HTTPException(
            status_code=400,
            detail="OTP not found or expired"
        )

    if time.time() > record["expires_at"]:
        OTP_STORE.pop(req.email, None)
        raise HTTPException(
            status_code=400,
            detail="OTP expired. Please request a new code."
        )

    if record["otp"] != req.otp:
        raise HTTPException(
            status_code=400,
            detail="Invalid OTP. Please check and try again."
        )

    # Success - remove OTP
    OTP_STORE.pop(req.email, None)
    print(f"✅ OTP verified successfully for {req.email}")

    return {
        "status": "verified",
        "message": "Email verified successfully"
    }


if __name__ == "__main__":
    import os
    import uvicorn

    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
