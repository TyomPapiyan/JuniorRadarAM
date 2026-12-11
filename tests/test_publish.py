import pytest

from juniorradar.labels import JobLabels
from juniorradar.models import Job
from juniorradar.publish import format_post

JOB = Job(
    "workable",
    "7411A608E4",
    "Sperasoft",
    "Junior Functional Tester",
    "https://apply.workable.com/j/7411A608E4",
    location="Yerevan, Armenia",
)


def make_labels(**changes) -> JobLabels:
    fields = {
        "is_entry_level": True,
        "level": "junior",
        "min_years_experience": None,
        "english_required": True,
        "english_level": "B2",
        "work_mode": "onsite",
        "available_from_armenia": True,
        "role_category": "qa",
        "stack": ["Python", "Jira"],
        "internship_paid": None,
        "salary": None,
        "deadline": None,
        "student_status_required": None,
        "is_specific_vacancy": True,
    }
    return JobLabels(**{**fields, **changes})


@pytest.mark.parametrize(
    ("lang", "open_text"),
    [("en", "Open vacancy"), ("ru", "Открыть вакансию"), ("hy", "Բացել թափուր աշխատատեղը")],
)
def test_post_has_title_company_link_and_hashtags(lang, open_text):
    post = format_post(JOB, make_labels(), lang)
    assert "<b>Junior Functional Tester</b>" in post
    assert "Sperasoft" in post
    assert f'<a href="https://apply.workable.com/j/7411A608E4">{open_text}</a>' in post
    assert post.endswith("#qa #junior")


def test_vacancy_text_is_escaped():
    job = Job("ashby", "1", "A&B", "R&D <Intern>", 'https://example.com/?a=1&b="2"')
    post = format_post(job, make_labels(), "en")
    assert "R&amp;D &lt;Intern&gt;" in post
    assert "A&amp;B" in post
    assert 'href="https://example.com/?a=1&amp;b=&quot;2&quot;"' in post


def test_unknown_values_are_hidden():
    post = format_post(JOB, make_labels(english_level="unknown", internship_paid=None), "en")
    assert "English" not in post
    assert "Paid" not in post


def test_students_only_warning():
    assert "Students only" in format_post(JOB, make_labels(student_status_required=True), "en")
    assert "Students only" not in format_post(JOB, make_labels(), "en")


def test_no_hashtags_for_other_and_unknown():
    post = format_post(JOB, make_labels(role_category="other", level="unknown"), "en")
    assert "#other" not in post
    assert "#unknown" not in post
    assert "#" not in post
