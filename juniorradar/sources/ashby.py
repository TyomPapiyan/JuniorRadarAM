import json
import urllib.request

from juniorradar.models import Job
from juniorradar.sources import USER_AGENT, to_text, to_utc

API_URL = "https://api.ashbyhq.com/posting-api/job-board/{board}"


def _location(j: dict) -> str | None:
    names = [j.get("location")] + [s.get("location") for s in j.get("secondaryLocations") or []]
    return "; ".join(n for n in names if n) or None


def parse(data: dict, company: str) -> list[Job]:
    return [
        Job(
            source="ashby",
            source_job_id=j["id"],
            company=company,
            title=j["title"],
            url=j["jobUrl"],
            location=_location(j),
            description=(j.get("descriptionPlain") or "").strip()
            or to_text(j.get("descriptionHtml")),
            posted_at=to_utc(j.get("publishedAt")),
        )
        for j in data["jobs"]
        if j.get("isListed", True)
    ]


def fetch(board: str, company: str) -> list[Job]:
    req = urllib.request.Request(API_URL.format(board=board), headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return parse(json.load(resp), company)
