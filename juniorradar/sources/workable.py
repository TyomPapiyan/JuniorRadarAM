import json
import urllib.request

from juniorradar.models import Job
from juniorradar.sources import USER_AGENT, to_text, to_utc

API_URL = "https://www.workable.com/api/accounts/{account}?details=true"


def parse(data: dict, company: str) -> list[Job]:
    # One job comes as several records (one per location) sharing the same shortcode.
    first: dict[str, dict] = {}
    locations: dict[str, list[str]] = {}
    for j in data["jobs"]:
        code = j["shortcode"]
        first.setdefault(code, j)
        locs = locations.setdefault(code, [])
        loc = ", ".join(p for p in (j.get("city"), j.get("country")) if p)
        if loc and loc not in locs:
            locs.append(loc)
    return [
        Job(
            source="workable",
            source_job_id=code,
            company=company,
            title=j["title"],
            url=j["url"],
            location="; ".join(locations[code]) or None,
            description=to_text(j.get("description")),
            posted_at=to_utc(j.get("published_on") or j.get("created_at")),
        )
        for code, j in first.items()
    ]


def fetch(account: str, company: str) -> list[Job]:
    req = urllib.request.Request(
        API_URL.format(account=account), headers={"User-Agent": USER_AGENT}
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return parse(json.load(resp), company)
