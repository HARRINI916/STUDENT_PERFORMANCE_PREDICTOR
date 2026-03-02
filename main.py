from __future__ import annotations

import pandas as pd

from core.console_input import ConsoleInputHandler
from core.dataset_loader import DatasetLoader
from core.performance_analyzer import PerformanceAnalyzer
from core.preprocessor import Preprocessor
from core.report_generator import ReportGenerator
from core.student import Student
from models.performance_model import PerformanceModel


def _print_profile_summary(student: Student) -> None:
    print("\nStudent Profile Summary")
    print("-----------------------")
    print(f"Name: {student.student_name}")
    print(f"Year: {student.year}")
    print(f"Department: {student.department}")
    print(f"SGPA: {student.sgpa:.2f} | CGPA: {student.cgpa:.2f}")
    print(f"Study Hours/Day: {student.study_hours_per_day:.1f}")
    print(f"Portal Level Completion: {student.portal_level_completion}")
    print(f"Attendance: {student.attendance_percentage:.1f}%")
    print(f"Assignment Mark (/5): {student.assignment_mark_out_of_5:.1f}")
    print(f"Mood: {student.student_mood}")
    print(f"Class Participation: {student.participation_in_class}")
    print(f"Internship Completed: {student.internship_completed}")
    print(f"Extracurricular Score (/10): {student.extra_curricular_score:.1f}")


def _collect_student_details() -> Student:
    print("\n--- Enter Student Details ---")

    return Student(
        student_name=ConsoleInputHandler.prompt_non_empty("Student Name: "),
        year=ConsoleInputHandler.prompt_int("Year (1-4): ", 1, 4),
        department=ConsoleInputHandler.prompt_choice(
            "Department (CSE/ECE/ME/CE/IT/AIML/AIDS/EEE/CYS): ",
            ["CSE", "ECE", "ME", "CE", "IT","AIML","AIDS","EEE","CYS"],
        ),
        sgpa=ConsoleInputHandler.prompt_float("SGPA (0-10): ", 0.0, 10.0),
        cgpa=ConsoleInputHandler.prompt_float("CGPA (0-10): ", 0.0, 10.0),
        study_hours_per_day=ConsoleInputHandler.prompt_float(
            "Study Hours per Day (0-16): ", 0.0, 16.0
        ),
        portal_level_completion=ConsoleInputHandler.prompt_int(
            "Portal Level Completion (1-4): ", 1, 4
        ),
        attendance_percentage=ConsoleInputHandler.prompt_float(
            "Attendance Percentage (0-100): ", 0.0, 100.0
        ),
        assignment_mark_out_of_5=ConsoleInputHandler.prompt_float(
            "Assignment Mark out of 5 (0-5): ", 0.0, 5.0
        ),
        student_mood=ConsoleInputHandler.prompt_choice(
            "Student Mood (Motivated/Neutral/Focused/Stressed/Anxious/Tired/Low): ",
            ["Motivated", "Neutral", "Focused", "Stressed", "Anxious", "Tired", "Low"],
        ),
        participation_in_class=ConsoleInputHandler.prompt_choice(
            "Participation in Class (High/Medium/Low): ",
            ["High", "Medium", "Low"],
        ),
        internship_completed=ConsoleInputHandler.prompt_choice(
            "Internship Completed (Yes/No): ",
            ["Yes", "No"],
        ),
        extra_curricular_score=ConsoleInputHandler.prompt_float(
            "Extra Curricular Activity Score (0-10): ", 0.0, 10.0
        ),
    )


def main() -> None:
    print("===== Student Performance Predictor =====")

    loader = DatasetLoader("data/student_data.csv")
    data = loader.load_data()

    preprocessor = Preprocessor()
    X_train, X_test, y_train, y_test = preprocessor.split_data(data)

    model = PerformanceModel(transformer=preprocessor.build_transformer())
    model.train(X_train, y_train)

    mae, r2 = model.evaluate(X_test, y_test)

    student = _collect_student_details()
    _print_profile_summary(student)

    student_df = pd.DataFrame([student.to_feature_dict()])
    predicted_score = model.predict(student_df)

    analyzer = PerformanceAnalyzer()
    status = analyzer.pass_fail(predicted_score)
    risk = analyzer.dropout_risk(student, predicted_score)
    suggestions = analyzer.suggest_improvement(student, predicted_score)

    report = ReportGenerator()
    report.generate_report(
        student=student,
        predicted_score=predicted_score,
        status=status,
        risk=risk,
        suggestions=suggestions,
        metrics={"mae": mae, "r2": r2},
    )


if __name__ == "__main__":
    main()
