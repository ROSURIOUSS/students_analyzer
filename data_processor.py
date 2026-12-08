import pandas as pd


SUBJECTS = ["python", "sql", "html", "mathematics"]


def add_student_metrics(students: pd.DataFrame) -> pd.DataFrame:
    students = students.copy()
    students["average_score"] = students[SUBJECTS].mean(axis=1)
    students["performance"] = pd.cut(
        students["average_score"],
        bins=[float("-inf"), 60, 75, 90, float("inf")],
        labels=["Poor", "Satisfactory", "Good", "Excellent"],
        right=False
    )
    return students


def split_by_group(students: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        str(group): group_data.copy()
        for group, group_data in students.groupby("group")
    }


def find_filtered_students(students: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        "average_above_85": students[students["average_score"] > 85],
        "score_below_60": students[(students[SUBJECTS] < 60).any(axis=1)],
        "attendance_below_80": students[students["attendance"] < 80],
        "age_18_to_20_average_above_80": students[
            students["age"].between(18, 20) & (students["average_score"] > 80)
        ]
    }
