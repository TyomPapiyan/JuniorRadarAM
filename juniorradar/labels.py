from typing import Literal

from pydantic import BaseModel, ConfigDict


class JobLabels(BaseModel):
    model_config = ConfigDict(extra="forbid")

    is_entry_level: bool
    level: Literal["intern", "trainee", "junior", "middle", "senior", "unknown"]
    min_years_experience: int | None
    english_required: bool | None
    english_level: Literal["A1", "A2", "B1", "B2", "C1", "C2", "unknown"]
    work_mode: Literal["onsite", "hybrid", "remote", "unknown"]
    available_from_armenia: bool | None
    role_category: Literal[
        "ml", "data", "backend", "frontend", "fullstack", "mobile", "qa", "devops", "other"
    ]
    stack: list[str]
    internship_paid: bool | None
    salary: str | None
    deadline: str | None  # YYYY-MM-DD
    student_status_required: bool | None
    is_specific_vacancy: bool
