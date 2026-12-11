import re

from juniorradar.db import (
    connect,
    dedup_key,
    mark_published,
    publishable_jobs,
    save_jobs,
    save_labels,
    unlabeled_jobs,
)
from juniorradar.labels import JobLabels
from juniorradar.models import Job

JOB = Job("greenhouse", "1", "Acme", "Junior Python Developer", "https://example.com/jobs/1")
OTHER = Job("greenhouse", "2", "Acme", "ML Intern", "https://example.com/jobs/2")


def make_labels(**changes) -> JobLabels:
    """Labels of a publishable job, with some fields replaced."""
    fields = {
        "is_entry_level": True,
        "level": "junior",
        "min_years_experience": None,
        "english_required": None,
        "english_level": "unknown",
        "work_mode": "onsite",
        "available_from_armenia": True,
        "role_category": "qa",
        "stack": [],
        "internship_paid": None,
        "salary": None,
        "deadline": None,
        "student_status_required": None,
        "is_specific_vacancy": True,
    }
    return JobLabels(**{**fields, **changes})


def test_same_job_saved_twice_is_stored_once():
    conn = connect(":memory:")
    assert save_jobs(conn, [JOB]) == 1
    assert save_jobs(conn, [JOB]) == 0
    assert conn.execute("SELECT COUNT(*) FROM jobs").fetchone()[0] == 1
    conn.close()


def test_publishable_jobs_skips_published():
    conn = connect(":memory:")
    save_jobs(conn, [JOB, OTHER])
    save_labels(conn, JOB, make_labels())
    save_labels(conn, OTHER, make_labels())
    with conn:
        conn.execute(
            "UPDATE jobs SET published_at = '2026-12-06T00:00:00Z' WHERE source_job_id = '1'"
        )
    assert [job for job, _ in publishable_jobs(conn)] == [OTHER]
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
    assert unlabeled_jobs(conn) == [JOB]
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


def test_unlabeled_jobs_returns_only_jobs_without_labels():
    conn = connect(":memory:")
    save_jobs(conn, [JOB, OTHER])
    save_labels(conn, JOB, make_labels())
    assert unlabeled_jobs(conn) == [OTHER]
    conn.close()


def test_publishable_jobs_owner_cases():
    def job(n: int, title: str) -> Job:
        return Job("workable", str(n), "Acme", title, f"https://example.com/{n}")

    good = job(1, "Junior Functional Tester")
    cases = [
        (good, make_labels()),
        (job(2, "Quantitative Researcher, PhD"), make_labels(is_entry_level=False)),
        (job(3, "AI Creative Pool"), make_labels(is_specific_vacancy=False)),
        (job(4, "ML Engineer"), make_labels(available_from_armenia=None)),
    ]
    unlabeled = job(5, "Data Analyst")
    conn = connect(":memory:")
    save_jobs(conn, [j for j, _ in cases] + [unlabeled])
    for j, labels in cases:
        save_labels(conn, j, labels)
    assert [job for job, _ in publishable_jobs(conn)] == [good]
    conn.close()


def test_mark_published_removes_job_from_publishable():
    conn = connect(":memory:")
    save_jobs(conn, [JOB])
    save_labels(conn, JOB, make_labels())
    assert publishable_jobs(conn) == [(JOB, make_labels())]
    mark_published(conn, JOB)
    assert publishable_jobs(conn) == []
    (published_at,) = conn.execute("SELECT published_at FROM jobs").fetchone()
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", published_at)
    conn.close()
