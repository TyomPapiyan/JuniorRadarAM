import re

from juniorradar.models import Job

# ponytail: crude word heuristic on title and location only; borderline cases are left to the
# LLM labels on steps 7-8, so the lists err on the side of letting jobs through.
TITLE_KEYWORDS = [
    "engineer", "engineering", "developer", "development", "programmer", "software",
    "data", "analyst", "analytics", "qa", "quality assurance", "tester", "testing", "test",
    "automation", "devops", "sre", "machine learning", "ml", "ai", "llm", "nlp",
    "computer vision", "python", "java", "javascript", "typescript", "c++", "c#", "golang",
    "rust", "php", "frontend", "front-end", "backend", "back-end", "full stack", "full-stack",
    "fullstack", "mobile", "ios", "android", "web", "cloud", "security", "cybersecurity",
    "network", "sysadmin", "system administrator", "database", "dba", "it", "quant",
    "quantitative", "ux", "ui", "researcher",
]  # fmt: skip
SENIOR_KEYWORDS = [
    "senior", "sr", "lead", "principal", "staff", "head", "director", "chief", "vp",
    "architect", "expert",
]  # fmt: skip
LOCATION_KEYWORDS = ["armenia", "yerevan", "remote", "worldwide", "anywhere"]
# Removed from location before matching: "Anywhere in France" is remote limited to one country.
LOCATION_EXCLUDE = ["anywhere in"]


def _words(keywords: list[str]) -> re.Pattern:
    # Lookarounds instead of \b, because \b does not work after "+" and "#" (c++, c#).
    alternatives = "|".join(re.escape(k) for k in keywords)
    return re.compile(rf"(?<!\w)(?:{alternatives})(?!\w)", re.IGNORECASE)


_TITLE = _words(TITLE_KEYWORDS)
_SENIOR = _words(SENIOR_KEYWORDS)
_LOCATION = re.compile("|".join(LOCATION_KEYWORDS), re.IGNORECASE)
_LOCATION_EXCLUDE = _words(LOCATION_EXCLUDE)


def is_relevant(job: Job) -> bool:
    return (
        bool(_TITLE.search(job.title))
        and not _SENIOR.search(job.title)
        and bool(job.location and _LOCATION.search(_LOCATION_EXCLUDE.sub("", job.location)))
    )
