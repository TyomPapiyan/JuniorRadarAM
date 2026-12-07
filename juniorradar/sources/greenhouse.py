import json
import urllib.request

from juniorradar.models import Job
from juniorradar.sources import USER_AGENT, to_text, to_utc

API_URL = "https://boards-api.greenhouse.io/v1/boards/{board}/jobs?content=true"


def parse(data: dict, company: str) -> list[Job]:
    return [
        Job(
            source="greenhouse",
            source_job_id=str(j["id"]),
            company=company,
            title=j["title"],
            url=j["absolute_url"],
            location=(j.get("location") or {}).get("name"),
            description=to_text(j.get("content")),
            posted_at=to_utc(j.get("first_published")),
        )
        for j in data["jobs"]
    ]


def fetch(board: str, company: str) -> list[Job]:
    req = urllib.request.Request(API_URL.format(board=board), headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return parse(json.load(resp), company)
