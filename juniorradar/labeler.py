import json
import os
import urllib.error
import urllib.request

from juniorradar.labels import JobLabels
from juniorradar.models import Job
from juniorradar.sources import USER_AGENT

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.5-flash-lite")
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
MAX_DESCRIPTION = 8000

PROMPT = """You label job postings. You get one posting as JSON: title, company, location,
description. Return labels that follow the JSON schema.

Rules:
- Use only what is explicitly written in the posting. Never guess or invent.
- If something is not stated, use null (or "unknown" for fields that have it).
- is_entry_level: true only for intern, trainee, junior or graduate roles that do not require
  more than 1 year of professional experience.
- min_years_experience: the minimum years of experience the posting asks for, as an integer.
- english_level: CEFR level only if stated or clearly implied (e.g. "fluent" = C1,
  "upper-intermediate" = B2); otherwise "unknown".
- available_from_armenia: true only if Armenia or Yerevan is in the location, or remote work is
  explicitly open to Armenia, to the whole world, or to a region that includes Armenia.
  false if the job is limited to places that do not include Armenia. null if unclear.
- role_category: the closest category; "other" if none fits.
- stack: technologies, languages and tools named in the posting; empty list if none.
- deadline: application deadline as YYYY-MM-DD, only if stated.
- salary: the salary text as written, only if stated.
- is_specific_vacancy: false for talent pools, talent networks, catch-all or "stay in touch"
  postings; true for a concrete open position.
"""


def generate(job: Job) -> dict:
    """One generateContent call; returns the raw API response."""
    posting = {
        "title": job.title,
        "company": job.company,
        "location": job.location,
        "description": (job.description or "")[:MAX_DESCRIPTION],
    }
    body = {
        "systemInstruction": {"parts": [{"text": PROMPT}]},
        "contents": [{"role": "user", "parts": [{"text": json.dumps(posting)}]}],
        "generationConfig": {
            "temperature": 0,
            "responseFormat": {
                "text": {"mimeType": "APPLICATION_JSON", "schema": JobLabels.model_json_schema()}
            },
        },
    }
    req = urllib.request.Request(
        API_URL.format(model=MODEL),
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
            "User-Agent": USER_AGENT,
            "x-goog-api-key": os.environ["GEMINI_API_KEY"],
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.load(resp)
    except urllib.error.HTTPError as e:
        try:
            error = json.load(e).get("error", {})
        except ValueError:
            error = {}
        status, message = error.get("status", ""), error.get("message", "")[:200]
        raise RuntimeError(f"Gemini API error {e.code} {status}: {message}") from None


def parse_response(data: dict) -> JobLabels:
    candidate = (data.get("candidates") or [{}])[0]
    parts = candidate.get("content", {}).get("parts", [])
    text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
    if not text:
        reason = candidate.get("finishReason") or data.get("promptFeedback", {}).get("blockReason")
        raise ValueError(f"Gemini response has no text (reason: {reason})")
    return JobLabels.model_validate_json(text)


def label(job: Job) -> JobLabels:
    return parse_response(generate(job))
