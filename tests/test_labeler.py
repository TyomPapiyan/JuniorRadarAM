import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from juniorradar.labeler import parse_response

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
