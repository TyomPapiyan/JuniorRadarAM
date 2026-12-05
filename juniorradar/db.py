import sqlite3
from datetime import UTC, datetime

from juniorradar.models import Job

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
    id            INTEGER PRIMARY KEY,
    source        TEXT NOT NULL,
    source_job_id TEXT NOT NULL,
    company       TEXT NOT NULL,
    title         TEXT NOT NULL,
    location      TEXT,
    url           TEXT NOT NULL,
    description   TEXT,
    posted_at     TEXT,
    fetched_at    TEXT NOT NULL,
    published_at  TEXT,
    UNIQUE (source, source_job_id)
);
"""

# Same order as the Job fields, so a row maps to Job(*row).
_JOB_COLUMNS = "source, source_job_id, company, title, url, location, description, posted_at"


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute(SCHEMA)
    return conn


def save_jobs(conn: sqlite3.Connection, jobs: list[Job]) -> int:
    fetched_at = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    rows = [
        (
            j.source,
            j.source_job_id,
            j.company,
            j.title,
            j.url,
            j.location,
            j.description,
            j.posted_at,
            fetched_at,
        )
        for j in jobs
    ]
    before = conn.total_changes
    with conn:
        conn.executemany(
            f"INSERT OR IGNORE INTO jobs ({_JOB_COLUMNS}, fetched_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            rows,
        )
    return conn.total_changes - before


def unpublished_jobs(conn: sqlite3.Connection) -> list[Job]:
    rows = conn.execute(
        f"SELECT {_JOB_COLUMNS} FROM jobs WHERE published_at IS NULL ORDER BY fetched_at, id"
    )
    return [Job(*row) for row in rows]
