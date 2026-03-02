from __future__ import annotations

from typing import List

from core.student import Student


class PerformanceAnalyzer:
    """Derives student-level outcomes and actionable recommendations."""

    def pass_fail(self, predicted_score: float) -> str:
        return "Pass" if predicted_score >= 40.0 else "Fail"

    def dropout_risk(self, student: Student, predicted_score: float) -> str:
        risk_score = 0

        if student.attendance_percentage < 65:
            risk_score += 2
        elif student.attendance_percentage < 75:
            risk_score += 1

        if student.sgpa < 6.0 or student.cgpa < 6.0:
            risk_score += 2
        elif student.sgpa < 7.0:
            risk_score += 1

        if predicted_score < 45:
            risk_score += 2
        elif predicted_score < 60:
            risk_score += 1

        if student.portal_level_completion <= 1:
            risk_score += 1

        if student.student_mood.lower() in {"stressed", "anxious", "tired"}:
            risk_score += 1

        if risk_score >= 6:
            return "High Risk"
        if risk_score >= 3:
            return "Medium Risk"
        return "Low Risk"

    def suggest_improvement(self, student: Student, predicted_score: float) -> List[str]:
        suggestions: List[str] = []
        action_plan: List[str] = []

        if student.sgpa < 7.0:
            suggestions.append(
                "SGPA is below 7.0. Schedule weekly academic mentoring for core subjects."
            )
            action_plan.append("Book one mentoring session this week for the weakest subject.")
        elif student.sgpa >= 8.5:
            suggestions.append(
                "Strong SGPA trend. Continue advanced problem-solving practice to sustain growth."
            )

        if student.cgpa < 7.0:
            suggestions.append(
                "CGPA indicates long-term inconsistency. Create a 6-week recovery plan with faculty guidance."
            )
            action_plan.append("Set a target CGPA checkpoint and review progress every 2 weeks.")

        if student.study_hours_per_day < 3.0:
            suggestions.append(
                "Daily study time is low. Increase to 4 hours with a fixed timetable."
            )
            action_plan.append("Use two 90-minute deep-work blocks daily.")
        elif student.study_hours_per_day < 4.0:
            suggestions.append("Increase focused study duration by at least 30-60 minutes per day.")

        if student.attendance_percentage < 75:
            suggestions.append(
                "Attendance is below 75%. Follow a strict attendance improvement plan immediately."
            )
            action_plan.append("Limit non-academic leave and maintain weekly attendance tracking.")
        elif student.attendance_percentage < 85:
            suggestions.append("Improve attendance above 85% to strengthen continuity in learning.")

        if student.portal_level_completion < 3:
            suggestions.append(
                "Portal completion is below level 3. Complete pending assessments and practice modules."
            )
            action_plan.append("Finish one portal level every week until level 4.")

        mood = student.student_mood.lower()
        if mood in {"low", "stressed", "anxious", "tired"}:
            suggestions.append(
                "Current mood may impact performance. Add stress-management habits and seek support if needed."
            )
            action_plan.append("Follow a daily 20-minute reset routine and weekly mentor check-in.")

        if student.assignment_mark_out_of_5 < 3.5:
            suggestions.append("Assignment quality is moderate/low. Add pre-submission revision and feedback loops.")

        if student.participation_in_class.lower() == "low":
            suggestions.append("Class participation is low. Ask at least one question in each class.")

        if student.internship_completed.lower() == "no":
            if student.year >= 4:
                suggestions.append(
                    "No internship in final year. Apply immediately to internships or industry projects."
                )
                action_plan.append("Submit at least 5 internship applications this week.")
            else:
                suggestions.append(
                    "Start internship preparation through projects, resume updates, and networking."
                )

        if student.extra_curricular_score < 3:
            suggestions.append(
                "Very low extracurricular involvement. Add one structured activity for confidence and teamwork."
            )
        elif student.extra_curricular_score > 8 and student.sgpa < 7.0:
            suggestions.append(
                "Extracurricular load is high relative to SGPA. Rebalance weekly time toward academics."
            )
            action_plan.append("Reduce extracurricular time by 20% until SGPA stabilizes.")

        if predicted_score >= 85:
            suggestions.append("Predicted performance is strong. Maintain habits and mentor peers.")
        elif predicted_score < 60:
            suggestions.append(
                "Predicted score is below target. Prioritize high-impact subjects and weekly mock tests."
            )
            action_plan.append("Take one timed mock test every weekend and review mistakes.")

        if not suggestions:
            suggestions.append("Performance is stable. Continue this routine with periodic self-assessment.")

        if action_plan:
            suggestions.append("Personalized Action Plan:")
            for index, item in enumerate(action_plan, start=1):
                suggestions.append(f"Action {index}: {item}")

        return suggestions
