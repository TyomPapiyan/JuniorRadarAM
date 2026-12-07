import json
import re
from pathlib import Path

from juniorradar.sources.ashby import parse

SAMPLE = json.loads(
    (Path(__file__).parent / "fixtures" / "ashby_sample.json").read_text(encoding="utf-8")
)


def test_unlisted_jobs_are_dropped():
    jobs = parse(SAMPLE, "Teza Technologies")
    assert len(jobs) == 2
    assert "Stay Connected With Us !" not in [j.title for j in jobs]
    assert jobs[0].source == "ashby"
    assert jobs[0].source_job_id == "97aa06da-0000-4000-8000-000000000001"


def test_secondary_locations_are_included():
    jobs = parse(SAMPLE, "Teza Technologies")
    assert jobs[0].location == "London; Yerevan; Austin"
    assert jobs[1].location == "Yerevan"


def test_posted_at_is_utc():
    jobs = parse(SAMPLE, "Teza Technologies")
    assert jobs[0].posted_at == "2026-12-04T15:46:23Z"
    for job in jobs:
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", job.posted_at)


def test_description_falls_back_to_html():
    jobs = parse(SAMPLE, "Teza Technologies")
    assert jobs[0].description.startswith("We ask you to choose")
    assert jobs[1].description == (
        "About the role Teza is a systematic trading firm building quantitative strategies "
        "across multiple asset classes."
    )
