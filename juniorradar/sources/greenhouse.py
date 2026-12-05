import html
import json
import re
import tomllib
import urllib.request
from datetime import UTC, datetime

from juniorradar.models import Job

API_URL = "https://boards-api.greenhouse.io/v1/boards/{board}/jobs?content=true"
USER_AGENT = "JuniorRadarAM (+https://github.com/TyomPapiyan/JuniorRadarAM)"


def _to_text(content: str | None) -> str | None:
    # Greenhouse escapes the HTML once, so: unescape -> strip tags -> unescape text entities.
    # ponytail: regex tag strip, keeps <script>/<style> bodies and breaks on "<" inside
    # attributes; switch to html.parser if real posts show junk.
    text = re.sub(r"<[^>]+>", " ", html.unescape(content or ""))
    return " ".join(html.unescape(text).split()) or None


def _to_utc(value: str | None) -> str | None:
    if not value:
        return None
    return datetime.fromisoformat(value).astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse(data: dict, company: str) -> list[Job]:
    return [
        Job(
            source="greenhouse",
            source_job_id=str(j["id"]),
            company=company,
            title=j["title"],
            url=j["absolute_url"],
            location=(j.get("location") or {}).get("name"),
            description=_to_text(j.get("content")),
            posted_at=_to_utc(j.get("first_published")),
        )
        for j in data["jobs"]
    ]


def fetch(board: str, company: str) -> list[Job]:
    req = urllib.request.Request(API_URL.format(board=board), headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return parse(json.load(resp), company)


def load_companies(path: str = "config/companies.toml") -> list[dict]:
    with open(path, "rb") as f:
        return tomllib.load(f).get("greenhouse", [])
