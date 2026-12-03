from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parent


def main() -> None:
    students = pd.read_csv(DATA_DIR / "students.csv")
    scores = pd.read_csv(DATA_DIR / "scores.csv")

    print(students.head())
    print(students.shape)
    print(students[["name", "GPA"]])

    high_gpa = students[students["GPA"] >= 3.5]
    print(high_gpa)

    sorted_students = students.sort_values("GPA", ascending=False)
    print(sorted_students)

    avg_gpa = students.groupby("major")["GPA"].mean()
    print(avg_gpa)

    print(students.isnull().sum())
    print(scores.isnull().sum())

    students["age"] = students["age"].fillna(students["age"].median())
    students["GPA"] = students["GPA"].fillna(students["GPA"].mean())
    scores["math"] = scores["math"].fillna(scores["math"].mean())
    scores["database"] = scores["database"].fillna(scores["database"].mean())

    merged = pd.merge(students, scores, on="student_id")
    merged["avg_score"] = merged[["python", "math", "database"]].mean(axis=1)
    print(merged[["name", "avg_score"]])

    top5 = merged.sort_values("avg_score", ascending=False).head(5)
    print(top5[["name", "avg_score"]])

    avg_by_major = merged.groupby("major")["avg_score"].mean()
    print(avg_by_major)


if __name__ == "__main__":
    main()
