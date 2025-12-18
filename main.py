import json
import os
import smtplib
import subprocess
import tempfile
from email.message import EmailMessage
from email.utils import formataddr
from pathlib import Path
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv
from fastapi import FastAPI
from google import genai
from pydantic import BaseModel

from email_templates import build_announcement_email

# =========================================================
# ENV + GEMINI CLIENT
# =========================================================
load_dotenv()

GEMINI_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_KEY:
    raise RuntimeError("GEMINI_API_KEY missing")

client = genai.Client(api_key=GEMINI_KEY)

# =========================================================
# FASTAPI APP
# =========================================================
app = FastAPI(title="FES-Connect Gemini AI")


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
    type: str  # "announcement" | "welcome"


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

CONVERT_TO_PDF = {".docx", ".pptx", ".txt"}  # optional, requires LibreOffice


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


def convert_to_pdf(file_path: Path) -> Path:
    """Requires LibreOffice installed and in PATH"""
    out_dir = tempfile.mkdtemp()
    subprocess.run(
        [
            "libreoffice",
            "--headless",
            "--convert-to",
            "pdf",
            "--outdir",
            out_dir,
            str(file_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    pdf_files = list(Path(out_dir).glob("*.pdf"))
    if not pdf_files:
        raise RuntimeError("LibreOffice failed to convert file to PDF")

    return pdf_files[0]


def prepare_file(url: str) -> tuple[bytes, str]:
    file_path = download_file(url)
    ext = file_path.suffix.lower()

    if ext in SUPPORTED_DIRECT:
        mime = SUPPORTED_DIRECT[ext]
        return file_path.read_bytes(), mime

    if ext in CONVERT_TO_PDF:
        pdf_path = convert_to_pdf(file_path)
        return pdf_path.read_bytes(), "application/pdf"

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
@app.get("/")
def health():
    return {"status": "Gemini AI online"}


# =========================================================
# SUMMARY
# =========================================================
@app.post("/summary")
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
@app.post("/questions")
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
@app.post("/answer")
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
# EMAIL SENDING
# =========================================================
@app.post("/send_mail")
def send_email(req: EmailRequest):
    msg = EmailMessage()
    msg["Subject"] = req.title
    # Correctly format "FESConnect <your_email@example.com>"
    msg["From"] = formataddr(("FES Connect", os.getenv("MAIL_FROM")))
    msg["To"] = ", ".join(req.emails)

    # Plain-text fallback
    msg.set_content(req.caption)

    # HTML version
    html = build_announcement_email(
        title=req.title,
        caption=req.caption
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
