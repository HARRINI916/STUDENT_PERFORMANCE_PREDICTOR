from __future__ import annotations

from typing import Dict, List

from core.student import Student


class ReportGenerator:
    """Formats and prints complete prediction and analytics output."""

    def _print_section(self, title: str) -> None:
        print(f"\n{title}")
        print("-" * len(title))

    def generate_report(
        self,
        student: Student,
        predicted_score: float,
        status: str,
        risk: str,
        suggestions: List[str],
        metrics: Dict[str, float],
    ) -> None:
        print("\n================= STUDENT ANALYTICS REPORT =================")

        self._print_section("Student Profile")
        print(f"Name: {student.student_name}")
        print(f"Year: {student.year}")
        print(f"Department: {student.department}")
        print(f"SGPA / CGPA: {student.sgpa:.2f} / {student.cgpa:.2f}")
        print(f"Study Hours/Day: {student.study_hours_per_day:.1f}")
        print(f"Portal Level Completion: {student.portal_level_completion}")
        print(f"Attendance: {student.attendance_percentage:.1f}%")
        print(f"Assignment Score (/5): {student.assignment_mark_out_of_5:.1f}")
        print(f"Mood: {student.student_mood}")
        print(f"Class Participation: {student.participation_in_class}")
        print(f"Internship Completed: {student.internship_completed}")
        print(f"Extracurricular Score (/10): {student.extra_curricular_score:.1f}")

        self._print_section("Prediction")
        print(f"Predicted Final Performance Score: {predicted_score:.2f} / 100")
        print(f"Pass/Fail Status: {status}")
        print(f"Dropout Risk: {risk}")

        self._print_section("Model Evaluation")
        print(f"MAE: {metrics['mae']:.3f}")
        print(f"R2: {metrics['r2']:.3f}")

        self._print_section("Improvement Suggestions")
        for index, suggestion in enumerate(suggestions, start=1):
            print(f"{index}. {suggestion}")

        print("\n============================================================\n")
