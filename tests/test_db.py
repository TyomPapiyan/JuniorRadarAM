import re

from juniorradar.db import connect, dedup_key, save_jobs, unpublished_jobs
from juniorradar.models import Job

JOB = Job("greenhouse", "1", "Acme", "Junior Python Developer", "https://example.com/jobs/1")
OTHER = Job("greenhouse", "2", "Acme", "ML Intern", "https://example.com/jobs/2")


def test_same_job_saved_twice_is_stored_once():
    conn = connect(":memory:")
    assert save_jobs(conn, [JOB]) == 1
    assert save_jobs(conn, [JOB]) == 0
    assert conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0] == 1
    conn.close()


def test_unpublished_jobs_skips_published():
    conn = connect(":memory:")
    save_jobs(conn, [JOB, OTHER])
    with conn:
        conn.execute(
            "UPDATE jobs SET published_at = '2026-12-06T00:00:00Z' WHERE source_job_id = '1'"
        )
    assert unpublished_jobs(conn) == [OTHER]
    conn.close()


def test_fetched_at_format():
    conn = connect(":memory:")
    save_jobs(conn, [JOB])
    (fetched_at,) = conn.execute("SELECT fetched_at FROM jobs").fetchone()
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", fetched_at)
    conn.close()


def test_jobs_persist_on_disk(tmp_path):
    path = str(tmp_path / "jobs.sqlite")
    conn = connect(path)
    save_jobs(conn, [JOB])
    conn.close()

    conn = connect(path)
    assert unpublished_jobs(conn) == [JOB]
    conn.close()


def test_dedup_key_normalizes_cyrillic_and_spaces():
    assert dedup_key("Sperasoft", "\u0421++  Developer") == "sperasoft|c++ developer"
    assert dedup_key("Sperasoft", "C++ Developer") == "sperasoft|c++ developer"


def test_same_company_and_title_from_other_record_is_skipped():
    latin = Job("workable", "FA732FAA31", "Sperasoft", "C++ Developer", "https://example.com/a")
    cyrillic = Job(
        "ashby", "00B7538FEE", "Sperasoft", "\u0421++ Developer", "https://example.com/b"
    )
    conn = connect(":memory:")
    assert save_jobs(conn, [latin, cyrillic]) == 1
    assert conn.execute("SELECT source_job_id FROM jobs").fetchall() == [("FA732FAA31",)]
    conn.close()


def test_different_titles_of_same_company_are_both_saved():
    conn = connect(":memory:")
    assert save_jobs(conn, [JOB, OTHER]) == 2
    assert conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0] == 2
    conn.close()
