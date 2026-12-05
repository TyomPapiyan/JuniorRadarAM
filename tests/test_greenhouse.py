import json
from pathlib import Path

from juniorradar.sources.greenhouse import parse

SAMPLE = json.loads(
    (Path(__file__).parent / "fixtures" / "greenhouse_sample.json").read_text(encoding="utf-8")
)


def test_parse_sample():
    jobs = parse(SAMPLE, "Picsart")
    assert len(jobs) == 2
    assert {j.source for j in jobs} == {"greenhouse"}
    assert jobs[0].source_job_id == "6272406004"
    assert jobs[0].url == "https://picsart.com/careers/job/6272406004?gh_jid=6272406004"
    assert jobs[0].location == "Yerevan, Armenia"
    assert jobs[1].source_job_id == "8392619"
    assert jobs[1].location == "Kyiv, Ukraine"


def test_posted_at_converted_to_utc():
    assert parse(SAMPLE, "Picsart")[0].posted_at == "2026-12-03T14:38:00Z"


def test_description_is_plain_text():
    for job in parse(SAMPLE, "Picsart"):
        assert job.description
        for junk in ("<", ">", "&lt;", "&gt;", "&amp;", "&#39;"):
            assert junk not in job.description
    assert parse(SAMPLE, "Picsart")[0].description.startswith("The AI Creative Pool is Picsart's")


def test_missing_first_published_and_location():
    data = {"jobs": [{"id": 1, "title": "Intern", "absolute_url": "https://example.com/1"}]}
    (job,) = parse(data, "Acme")
    assert job.posted_at is None
    assert job.location is None
