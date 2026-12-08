from data_analyzer import analyze_subjects, compare_groups, create_report
from data_loader import load_students
from data_processor import (
    SUBJECTS,
    add_student_metrics,
    find_filtered_students,
    split_by_group
)


def main() -> None:
    students = load_students()

    print("Первые 5 записей:")
    print(students.head())
    print("\nПоследние 5 записей:")
    print(students.tail())
    print("\nРазмер DataFrame:", students.shape)
    print("\nИнформация о данных:")
    students.info()
    print("\nПропущенные значения:")
    print(students.isna().sum())
    print("\nКоличество студентов в группах:")
    print(students["group"].value_counts())
    print("\nКоличество уникальных возрастов:", students["age"].nunique())

    students = add_student_metrics(students)

    print("\nКоличество дубликатов:", students.duplicated().sum())

    groups = split_by_group(students)
    print("\nОтдельные DataFrame по группам:")
    for group_name, group_data in groups.items():
        print(f"\nГруппа {group_name}:")
        print(group_data)

    print("\nСредний балл групп:")
    print(compare_groups(students))

    filtered = find_filtered_students(students)
    filter_titles = {
        "average_above_85": "Студенты со средним баллом выше 85",
        "score_below_60": "Студенты с оценкой ниже 60 хотя бы по одному предмету",
        "attendance_below_80": "Студенты с посещаемостью ниже 80%",
        "age_18_to_20_average_above_80": "Студенты 18–20 лет со средним баллом выше 80"
    }

    for key, title in filter_titles.items():
        print(f"\n{title}:")
        print(filtered[key])

    sorted_students = students.sort_values("average_score", ascending=False)
    print("\nСтуденты по среднему баллу:")
    print(sorted_students[["name", "average_score", "performance"]])
    print("\nТри лучших студента:")
    print(sorted_students.head(3))

    subject_stats = analyze_subjects(students)
    print("\nСтатистика по дисциплинам:")
    print(subject_stats)

    report = create_report(students, subject_stats)
    print("\nИтоговый отчет:")
    print(report)
    print("\nОтчет сохранен в output/students_report.csv")


if __name__ == "__main__":
    main()
