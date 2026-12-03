import curses
import os
import zipfile

import numpy as np

from .domains import Course, Student
from .input import read_courses, read_marks, read_students
from .output import show_courses, show_students_by_gpa

DATA_FOLDER = os.path.dirname(os.path.abspath(__file__))
TEXT_FILES = (
    "students.txt",
    "courses.txt",
    "marks.txt",
)


def calculate_gpa(student: Student, courses: list[Course]) -> float:
    marked = [
        course
        for course in courses
        if course.course_id in student.marks and course.credits > 0
    ]
    if not marked:
        return 0.0

    marks = np.array(
        [student.marks[course.course_id] for course in marked],
        dtype=float,
    )
    credits = np.array([course.credits for course in marked], dtype=float)
    return float(np.average(marks, weights=credits))


def save_to_dat() -> None:
    sources = []
    for filename in TEXT_FILES:
        file_path = os.path.join(DATA_FOLDER, filename)
        if os.path.isfile(file_path):
            sources.append((file_path, filename))

    if not sources:
        return

    dat_file = os.path.join(DATA_FOLDER, "student.dat")
    temp_file = dat_file + ".tmp"

    with zipfile.ZipFile(
        temp_file,
        "w",
        compression=zipfile.ZIP_DEFLATED,
    ) as archive:
        for file_path, filename in sources:
            archive.write(file_path, arcname=filename)

    os.replace(temp_file, dat_file)
    print("Data saved and compressed to student.dat")


def load_from_dat() -> None:
    dat_file = os.path.join(DATA_FOLDER, "student.dat")

    with zipfile.ZipFile(dat_file, "r") as archive:
        archive.extractall(DATA_FOLDER)

    print("Existing data was decompressed.")


def _read_rows(filename: str) -> list[list[str]]:
    path = os.path.join(DATA_FOLDER, filename)
    rows = []

    with open(path, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue

            parts = [value.strip() for value in line.split(" | ")]
            if len(parts) != 3:
                continue
            rows.append(parts)

    return rows


def load_students() -> list[Student]:
    students_by_id: dict[str, Student] = {}
    order: list[str] = []

    for student_id, name, dob in _read_rows("students.txt"):
        if student_id not in students_by_id:
            order.append(student_id)
        students_by_id[student_id] = Student(name, student_id, dob)

    return [students_by_id[student_id] for student_id in order]


def load_courses() -> list[Course]:
    courses_by_id: dict[str, Course] = {}
    order: list[str] = []

    for course_id, name, credits in _read_rows("courses.txt"):
        if course_id not in courses_by_id:
            order.append(course_id)
        courses_by_id[course_id] = Course(course_id, name, float(credits))

    return [courses_by_id[course_id] for course_id in order]


def load_marks(students: list[Student]) -> None:
    students_by_id = {
        student.student_id: student for student in students
    }

    for student_id, course_id, mark in _read_rows("marks.txt"):
        student = students_by_id.get(student_id)
        if student is None:
            continue
        student.marks[course_id] = float(mark)


def main(screen) -> None:
    curses.echo()
    screen.addstr("hello student gpa\n\n")
    screen.refresh()

    dat_file = os.path.join(DATA_FOLDER, "student.dat")

    if os.path.exists(dat_file):
        load_from_dat()

        students = load_students()
        courses = load_courses()
        load_marks(students)
    else:
        students = read_students(screen)
        courses = read_courses(screen)
        read_marks(screen, students, courses)

    show_courses(screen, courses)

    for student in students:
        student.gpa = calculate_gpa(student, courses)

    students.sort(key=lambda student: student.gpa, reverse=True)
    show_students_by_gpa(screen, students)


if __name__ == "__main__":
    try:
        curses.wrapper(main)
    finally:
        save_to_dat()
