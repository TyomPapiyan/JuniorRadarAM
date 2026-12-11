import sqlite3
from datetime import UTC, datetime

from juniorradar.labels import JobLabels
from juniorradar.models import Job

SCHEMA = """
CREATE TABLE IF NOT EXISTS jobs (
    id            INTEGER PRIMARY KEY,
    source        TEXT NOT NULL,
    source_job_id TEXT NOT NULL,
    company       TEXT NOT NULL,
    title         TEXT NOT NULL,
    dedup_key     TEXT NOT NULL,
    location      TEXT,
    url           TEXT NOT NULL,
    description   TEXT,
    posted_at     TEXT,
    labels        TEXT,  -- JSON from Gemini, NULL = not labeled yet
    fetched_at    TEXT NOT NULL,
    published_at  TEXT,
    UNIQUE (source, source_job_id),
    UNIQUE (dedup_key)
);
"""

# ponytail: UNIQUE (dedup_key) means a position reopened later with the same title is never
# saved again; if that happens, add last_seen_at and clean up old rows.

# Cyrillic letters that look like Latin ones ("С++ Developer" vs "C++ Developer").
_HOMOGLYPHS = str.maketrans("асеорхуі", "aceopxyi")

# Same order as the Job fields, so a row maps to Job(*row).
_JOB_COLUMNS = "source, source_job_id, company, title, url, location, description, posted_at"


def connect(path: str) -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.execute(SCHEMA)
    return conn


def dedup_key(company: str, title: str) -> str:
    def norm(s: str) -> str:
        return " ".join(s.lower().translate(_HOMOGLYPHS).split())

    return f"{norm(company)}|{norm(title)}"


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
            dedup_key(j.company, j.title),
            fetched_at,
        )
        for j in jobs
    ]
    before = conn.total_changes
    with conn:
        conn.executemany(
            f"INSERT OR IGNORE INTO jobs ({_JOB_COLUMNS}, dedup_key, fetched_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            rows,
        )
    return conn.total_changes - before


def unlabeled_jobs(conn: sqlite3.Connection) -> list[Job]:
    rows = conn.execute(
        f"SELECT {_JOB_COLUMNS} FROM jobs WHERE labels IS NULL ORDER BY fetched_at, id"
    )
    return [Job(*row) for row in rows]


def save_labels(conn: sqlite3.Connection, job: Job, labels: JobLabels) -> None:
    with conn:
        conn.execute(
            "UPDATE jobs SET labels = ? WHERE source = ? AND source_job_id = ?",
            (labels.model_dump_json(), job.source, job.source_job_id),
        )


def publishable_jobs(conn: sqlite3.Connection) -> list[tuple[Job, JobLabels]]:
    rows = conn.execute(
        f"""SELECT {_JOB_COLUMNS}, labels FROM jobs
        WHERE published_at IS NULL
          AND json_extract(labels, '$.is_entry_level') = 1
          AND json_extract(labels, '$.available_from_armenia') = 1
          AND json_extract(labels, '$.is_specific_vacancy') = 1
        ORDER BY fetched_at, id"""
    )
    return [(Job(*row[:-1]), JobLabels.model_validate_json(row[-1])) for row in rows]


def mark_published(conn: sqlite3.Connection, job: Job) -> None:
    published_at = datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    with conn:
        conn.execute(
            "UPDATE jobs SET published_at = ? WHERE source = ? AND source_job_id = ?",
            (published_at, job.source, job.source_job_id),
        )
