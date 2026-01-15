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

from email_templates import build_announcement_email, build_welcome_email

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
        msg["Subject"] = "Welcome to FES Community!"
        msg["From"] = formataddr(("FES Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.email

        # Plain-text fallback first
        msg.set_content(f"Welcome {req.username} to FES Connect! Check your email client to view this message.")

        # HTML version second
        html = build_welcome_email(req.username)
        msg.add_alternative(html, subtype="html")

        # Send email
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        return {"status": "welcome_email_sent", "email": req.email}

    except Exception as e:
        print("❌ Failed to send welcome email:", e)
        return {"error": str(e)}


@app.post("/send_email_otp", dependencies=[Security(verify_api_key)])
def send_email_otp(req: SendOtpRequest):
    try:
        otp = str(random.randint(100000, 999999))
        expires_at = time.time() + 300  # 5 minutes

        OTP_STORE[req.email] = {
            "otp": otp,
            "expires_at": expires_at,
        }

        msg = EmailMessage()
        msg["Subject"] = "Your FES Connect Verification Code"
        msg["From"] = formataddr(("FES Connect", os.getenv("MAIL_FROM")))
        msg["To"] = req.email

        msg.set_content(f"""
Your verification code is:

{otp}

This code expires in 5 minutes.
If you didn’t request this, ignore this email.
""")

        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(os.getenv("MAIL_USER"), os.getenv("MAIL_PASSWORD"))
            server.send_message(msg)

        return {"status": "otp_sent"}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/verify_email_otp", dependencies=[Security(verify_api_key)])
def verify_email_otp(req: VerifyOtpRequest):
    record = OTP_STORE.get(req.email)

    if not record:
        raise HTTPException(status_code=400, detail="OTP not found")

    if time.time() > record["expires_at"]:
        OTP_STORE.pop(req.email, None)
        raise HTTPException(status_code=400, detail="OTP expired")

    if record["otp"] != req.otp:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    OTP_STORE.pop(req.email, None)
    return {"status": "verified"}


if __name__ == "__main__":
    import os
    import uvicorn

    port = int(os.environ.get("PORT", 8080))
    uvicorn.run("main:app", host="0.0.0.0", port=port)
