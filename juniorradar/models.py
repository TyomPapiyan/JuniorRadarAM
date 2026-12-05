from dataclasses import dataclass


@dataclass(frozen=True)
class Job:
    source: str
    source_job_id: str
    company: str
    title: str
    url: str
    location: str | None = None
    description: str | None = None
    posted_at: str | None = None
