from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Dict


@dataclass
class Student:
    """Represents a student profile used for prediction and reporting."""

    student_name: str
    year: int
    department: str
    sgpa: float
    cgpa: float
    study_hours_per_day: float
    portal_level_completion: int
    attendance_percentage: float
    assignment_mark_out_of_5: float
    student_mood: str
    participation_in_class: str
    internship_completed: str
    extra_curricular_score: float

    def to_feature_dict(self) -> Dict[str, Any]:
        """Return the student features as a model-ready dictionary."""
        participation_score_map = {"low": 1, "medium": 2, "high": 3}
        return {
            "student_name": self.student_name,
            "year": self.year,
            "department": self.department,
            "sgpa": self.sgpa,
            "cgpa": self.cgpa,
            "study_hours_per_day": self.study_hours_per_day,
            "portal_level_completion": self.portal_level_completion,
            "attendance_percentage": self.attendance_percentage,
            "assignment_mark_out_of_5": self.assignment_mark_out_of_5,
            "student_mood": self.student_mood,
            "participation_in_class": self.participation_in_class,
            "internship_completed": self.internship_completed,
            "extra_curricular_score": self.extra_curricular_score,
            "participation_score": participation_score_map.get(
                self.participation_in_class.lower(), 2
            ),
        }
