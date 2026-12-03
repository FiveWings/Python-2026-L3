import math
import os

from .domains import Course, Student

DATA_FOLDER = os.path.dirname(os.path.abspath(__file__))


def get_input(screen, message: str) -> str:
    screen.clear()
    screen.addstr(message)
    screen.refresh()
    return screen.getstr().decode("utf-8").strip()


def get_number(screen, message: str, cast):
    error = ""
    while True:
        raw = get_input(screen, f"{error}{message}")
        try:
            return cast(raw)
        except ValueError:
            error = "Please enter a valid number.\n"


def floor_mark(score: float) -> float:
    """Floor a mark to one decimal place without binary float error."""
    return math.floor(score * 10 + 1e-8) / 10


def read_students(screen) -> list[Student]:
    count = get_number(screen, "How many students? ", int)
    students = []

    for number in range(count):
        name = get_input(screen, f"Name of student {number + 1}: ")
        student_id = get_input(screen, f"ID of {name}: ")
        dob = get_input(screen, f"Date of birth of {name}: ")
        students.append(Student(name, student_id, dob))

    with open(
        os.path.join(DATA_FOLDER, "students.txt"),
        "w",
        encoding="utf-8",
    ) as file:
        for student in students:
            file.write(
                f"{student.student_id} | {student.name} | {student.dob}\n"
            )

    return students


def read_courses(screen) -> list[Course]:
    count = get_number(screen, "How many courses? ", int)
    courses = []

    for number in range(count):
        course_id = get_input(screen, f"ID of course {number + 1}: ")
        course_name = get_input(screen, f"Name of course {course_id}: ")
        credits = get_number(screen, f"Credits for {course_name}: ", float)
        courses.append(Course(course_id, course_name, credits))

    with open(
        os.path.join(DATA_FOLDER, "courses.txt"),
        "w",
        encoding="utf-8",
    ) as file:
        for course in courses:
            file.write(
                f"{course.course_id} | {course.name} | {course.credits}\n"
            )

    return courses


def read_marks(screen, students: list[Student], courses: list[Course]) -> None:
    for course in courses:
        for student in students:
            message = (
                f"GPA mark for {student.name} ({student.student_id})\n"
                f"Course: {course.name} ({course.course_id})\n"
                f"Enter mark: "
            )
            score = get_number(screen, message, float)
            student.marks[course.course_id] = floor_mark(score)

    with open(
        os.path.join(DATA_FOLDER, "marks.txt"),
        "w",
        encoding="utf-8",
    ) as file:
        for student in students:
            for course_id, mark in student.marks.items():
                file.write(
                    f"{student.student_id} | {course_id} | {mark}\n"
                )
