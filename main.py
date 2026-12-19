import json
import os
import secrets
import tempfile
import time
from pathlib import Path
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, Security, HTTPException, status
from fastapi.security.api_key import APIKeyHeader
from google import genai
from pydantic import BaseModel

from email_templates import (
    build_announcement_email,
    build_welcome_email,
    build_welcome_text,
    build_marketplace_welcome_email,
    build_marketplace_welcome_text,
    build_id_submitted_email,
    build_id_submitted_text,
    build_id_approved_email,
    build_id_approved_text,
    build_id_rejected_email,
    build_id_rejected_text,
    build_proposal_created_email,
    build_proposal_created_text,
    build_invite_sent_email,
    build_invite_sent_text,
    build_invite_accepted_email,
    build_invite_accepted_text,
    build_invite_declined_email,
    build_invite_declined_text,
    build_otp_email,
    build_otp_text,
)
from mailer import CAMPUS_CONNECT, FES_CONNECT, send_sendgrid_email, send_smtp_email

# =========================================================
# ENV + GEMINI CLIENT
# =========================================================
load_dotenv()

REQUIRED_ENV = (
    "GEMINI_API_KEY",
    "FES_CONNECT_API_KEY",
    "SENDGRID_API_KEY",
    "SENDGRID_FROM_EMAIL",
    "SENDGRID_FROM_NAME",
)
for _name in REQUIRED_ENV:
    if not os.getenv(_name):
        raise RuntimeError(f"{_name} missing")

GEMINI_KEY = os.environ["GEMINI_API_KEY"]
API_KEY = os.environ["FES_CONNECT_API_KEY"]

client = genai.Client(api_key=GEMINI_KEY)

OTP_TTL_SECONDS = 300  # 5 minutes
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
        attachments = []
        for url in req.files:
            file_bytes, mime = prepare_file(url)
            attachments.append((file_bytes, mime, Path(urlparse(url).path).name))

        send_smtp_email(
            bcc=req.emails,
            subject=req.title,
            sender_name=FES_CONNECT,
            plain_text=req.caption,
            html=build_announcement_email(
                title=req.title.upper(),
                caption=req.caption.replace("\n", "<br/>"),
            ),
            attachments=attachments,
        )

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
        if req.is_marketplace:
            send_smtp_email(
                to=req.email,
                subject="Welcome to Campus Connect!",
                sender_name=CAMPUS_CONNECT,
                plain_text=build_marketplace_welcome_text(req.username),
                html=build_marketplace_welcome_email(req.username),
            )
        else:
            send_smtp_email(
                to=req.email,
                subject="Welcome to FES Connect!",
                sender_name=FES_CONNECT,
                plain_text=build_welcome_text(req.username),
                html=build_welcome_email(req.username),
            )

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
        send_smtp_email(
            to=req.admin_email,
            subject="🆔 New ID Verification Request",
            sender_name=CAMPUS_CONNECT,
            plain_text=build_id_submitted_text(req.applicant_name, req.matric_no),
            html=build_id_submitted_email(req.applicant_name, req.matric_no),
        )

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
        send_smtp_email(
            to=req.email,
            subject="✅ ID Verification Approved!",
            sender_name=CAMPUS_CONNECT,
            plain_text=build_id_approved_text(req.applicant_name),
            html=build_id_approved_email(req.applicant_name),
        )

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
        send_smtp_email(
            to=req.email,
            subject="⚠️ ID Verification Needs Attention",
            sender_name=CAMPUS_CONNECT,
            plain_text=build_id_rejected_text(req.applicant_name),
            html=build_id_rejected_email(req.applicant_name),
        )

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
        args = (req.seller_name, req.buyer_name, req.listing_title, req.price)
        send_smtp_email(
            to=req.seller_email,
            subject="📨 New Proposal Received",
            sender_name=CAMPUS_CONNECT,
            plain_text=build_proposal_created_text(*args),
            html=build_proposal_created_email(*args),
        )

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
        args = (req.freelancer_name, req.client_name, req.job_title)
        send_smtp_email(
            to=req.freelancer_email,
            subject="💼 New Job Invite",
            sender_name=CAMPUS_CONNECT,
            plain_text=build_invite_sent_text(*args),
            html=build_invite_sent_email(*args),
        )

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
        args = (req.client_name, req.freelancer_name, req.job_title)
        send_smtp_email(
            to=req.client_email,
            subject="🎉 Invite Accepted!",
            sender_name=CAMPUS_CONNECT,
            plain_text=build_invite_accepted_text(*args),
            html=build_invite_accepted_email(*args),
        )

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
        args = (req.client_name, req.freelancer_name, req.job_title)
        send_smtp_email(
            to=req.client_email,
            subject="📋 Invite Declined",
            sender_name=CAMPUS_CONNECT,
            plain_text=build_invite_declined_text(*args),
            html=build_invite_declined_email(*args),
        )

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

def _sendgrid_error_detail(e: Exception) -> str:
    """Turn a SendGrid failure into a message the client can act on."""
    status_code = getattr(e, "status_code", None)
    body = getattr(e, "body", b"") or b""
    if isinstance(body, bytes):
        body = body.decode(errors="ignore")
    error = f"{e} {body}".lower()

    if status_code == 401 or "api key" in error:
        return "SendGrid authentication failed. Check your API key."
    if status_code == 403 or "from email" in error or "verified" in error:
        return "Sender email not verified in SendGrid. Please verify your sender identity."
    return f"Failed to send email: {e}"


@app.post("/send_email_otp", dependencies=[Security(verify_api_key)])
def send_email_otp(req: SendOtpRequest):
    otp = str(secrets.randbelow(900000) + 100000)  # 6 digits
    OTP_STORE[req.email] = {
        "otp": otp,
        "expires_at": time.time() + OTP_TTL_SECONDS,
    }

    try:
        response = send_sendgrid_email(
            to=req.email,
            subject="Your FES Connect Verification Code",
            plain_text=build_otp_text(otp),
            html=build_otp_email(otp),
        )
    except Exception as e:
        OTP_STORE.pop(req.email, None)
        print(f"❌ SendGrid Error: {e}")
        raise HTTPException(status_code=500, detail=_sendgrid_error_detail(e))

    print(f"✅ OTP sent to {req.email} via SendGrid (status {response.status_code})")
    return {
        "status": "otp_sent",
        "email": req.email,
        "message": "Verification code sent successfully"
    }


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
