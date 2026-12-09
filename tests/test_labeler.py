import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from juniorradar import labeler
from juniorradar.db import connect, save_jobs, unlabeled_jobs
from juniorradar.labeler import RateLimited, parse_response
from juniorradar.models import Job

SAMPLE = json.loads(
    (Path(__file__).parent / "fixtures" / "gemini_response.json").read_text(encoding="utf-8")
)


def with_labels(**changes) -> dict:
    """SAMPLE with some label fields replaced in the model's JSON text."""
    data = json.loads(json.dumps(SAMPLE))
    part = data["candidates"][0]["content"]["parts"][0]
    part["text"] = json.dumps({**json.loads(part["text"]), **changes})
    return data


def test_parse_response():
    labels = parse_response(SAMPLE)
    assert labels.is_entry_level is True
    assert labels.level == "junior"
    assert labels.min_years_experience == 0
    assert labels.english_level == "B2"
    assert labels.available_from_armenia is True
    assert labels.stack == ["Python"]
    assert labels.salary is None
    assert labels.is_specific_vacancy is True


def test_unknown_level_is_rejected():
    with pytest.raises(ValidationError):
        parse_response(with_labels(level="lead"))


def test_extra_field_is_rejected():
    with pytest.raises(ValidationError):
        parse_response(with_labels(team_size=5))


def test_label_new_stops_on_rate_limit(monkeypatch):
    first = Job("workable", "1", "Acme", "Junior Functional Tester", "https://example.com/1")
    second = Job("workable", "2", "Acme", "Graduate Engineer", "https://example.com/2")

    def fake_label(job):
        if job == second:
            raise RateLimited("HTTP 429")
        return parse_response(SAMPLE)

    monkeypatch.setattr(labeler, "label", fake_label)
    conn = connect(":memory:")
    save_jobs(conn, [first, second])
    assert labeler.label_new(conn, pause=0) == 1
    assert unlabeled_jobs(conn) == [second]
    conn.close()
