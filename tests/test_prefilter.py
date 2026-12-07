import pytest

from juniorradar.models import Job
from juniorradar.prefilter import is_relevant


@pytest.mark.parametrize(
    ("title", "location", "expected"),
    [
        ("Junior Functional Tester", "Yerevan, Armenia", True),
        ("Junior Build and Release Engineer", "Yerevan, Armenia", True),
        ("C++ Developer", "Yerevan, Armenia", True),
        ('Teza 2027 "Quantitative Research" Internship', "London; Yerevan; Austin", True),
        ("Data Analyst", "Remote", True),
        ("Senior Python Developer", "Yerevan, Armenia", False),
        ("Lead Infrastructure Engineer", "Austin; Yerevan; London", False),
        ("3D Vegetation Artist", "Yerevan, Armenia", False),
        ("Account Manager", "Yerevan, Armenia", False),
        ("Digital Marketing Specialist", "Yerevan, Armenia", False),
        ("Python Developer", "Warsaw, Poland", False),
        ("Python Developer", None, False),
        ("Deep Researcher", "Yerevan", True),
        ("Fullstack Software Engineer", "Anywhere in France, Belgium, Spain", False),
        ("Python Developer", "Anywhere in the World", True),
    ],
)
def test_is_relevant(title, location, expected):
    job = Job("test", "1", "Acme", title, "https://example.com/1", location=location)
    assert is_relevant(job) is expected
