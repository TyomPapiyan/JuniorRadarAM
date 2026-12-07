import json
from pathlib import Path

from juniorradar.sources import load_companies
from juniorradar.sources.workable import parse

ROOT = Path(__file__).parent.parent
SAMPLE = json.loads((ROOT / "tests/fixtures/workable_sample.json").read_text(encoding="utf-8"))


def test_records_with_same_shortcode_become_one_job():
    jobs = parse(SAMPLE, "Sperasoft")
    assert [j.source_job_id for j in jobs] == ["ED9BBEEAA2", "7411A608E4"]
    assert jobs[0].source == "workable"
    assert jobs[0].url == "https://apply.workable.com/j/ED9BBEEAA2"
    assert jobs[0].location == "Kraków, Poland; Warsaw, Poland"
    assert jobs[1].location == "Yerevan, Armenia"


def test_date_only_becomes_utc_midnight():
    assert parse(SAMPLE, "Sperasoft")[0].posted_at == "2026-10-23T00:00:00Z"


def test_description_is_plain_text():
    for job in parse(SAMPLE, "Sperasoft"):
        assert job.description
        for junk in ("<", ">", "&nbsp;", "&amp;"):
            assert junk not in job.description


def test_load_companies_workable():
    boards = load_companies("workable", str(ROOT / "config/companies.toml"))
    assert len(boards) == 4
    assert {"name": "Sperasoft", "board": "sperasoft"} in boards
