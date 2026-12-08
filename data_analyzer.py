from pathlib import Path

import pandas as pd

from data_processor import SUBJECTS


BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"


def compare_groups(students: pd.DataFrame) -> pd.DataFrame:
    return students.groupby("group")["average_score"].mean().sort_values(ascending=False)


def analyze_subjects(students: pd.DataFrame) -> pd.DataFrame:
    stats = students[SUBJECTS].agg(
        ["mean", "median", "min", "max", "std", "var"]
    ).T
    stats["mode"] = students[SUBJECTS].mode().iloc[0]
    stats["q1"] = students[SUBJECTS].quantile(0.25)
    stats["q3"] = students[SUBJECTS].quantile(0.75)
    return stats[
        ["mean", "median", "mode", "min", "max", "std", "var", "q1", "q3"]
    ]


def create_report(students: pd.DataFrame, subject_stats: pd.DataFrame) -> pd.DataFrame:
    subject_means = students[SUBJECTS].mean()
    best_subject = subject_means.idxmax()
    hardest_subject = subject_means.idxmin()
    best_student = students.loc[students["average_score"].idxmax()]

    report = [
        ("total_students", len(students)),
        ("total_groups", students["group"].nunique()),
        ("overall_average_score", students[SUBJECTS].to_numpy().mean()),
        ("best_subject", best_subject),
        ("hardest_subject", hardest_subject),
        ("best_student", best_student["name"]),
        ("average_attendance", students["attendance"].mean())
    ]

    result = pd.DataFrame(report, columns=["metric", "value"])
    OUTPUT_DIR.mkdir(exist_ok=True)
    result.to_csv(OUTPUT_DIR / "students_report.csv", index=False)
    return result
