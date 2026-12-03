import curses
import math
import numpy as np


def get_input(screen, message):
    screen.clear()
    screen.addstr(message)
    screen.refresh()
    return screen.getstr().decode("utf-8").strip()


def get_number(screen, message, cast):
    error = ""
    while True:
        raw = get_input(screen, f"{error}{message}")
        try:
            return cast(raw)
        except ValueError:
            error = "Please enter a valid number.\n"


def pause(screen):
    screen.addstr("\nPress any key to continue...")
    screen.refresh()
    screen.getch()


def floor_mark(score):
    """Floor a mark to one decimal place without binary float error."""
    return math.floor(score * 10 + 1e-8) / 10


def calc_gpa(student_id, courses, marks):
    student_marks = []
    course_credits = []

    for course in courses:
        course_id = course["id"]
        course_marks = marks.get(course_id, {})
        if student_id in course_marks and course["credits"] > 0:
            student_marks.append(course_marks[student_id])
            course_credits.append(course["credits"])

    if not student_marks:
        return 0.0

    return float(
        np.average(
            np.array(student_marks),
            weights=np.array(course_credits),
        )
    )


def main(screen):
    curses.echo()

    screen.addstr("NICE LABWORK\n\n")
    number_of_students = get_number(
        screen, "Number of students: ", int
    )

    students = []
    for number in range(number_of_students):
        student_number = number + 1
        name = get_input(
            screen,
            f"Enter the name for student {student_number}: ",
        )
        student_id = get_input(
            screen,
            f"Enter the ID for student {student_number} ({name}): ",
        )
        date_of_birth = get_input(
            screen,
            f"Enter the date of birth for student {student_number} "
            f"({name}): ",
        )

        students.append({
            "name": name,
            "id": student_id,
            "dob": date_of_birth,
        })

    screen.addstr("\n")
    number_of_courses = get_number(
        screen, "Number of courses: ", int
    )

    courses = []
    for number in range(number_of_courses):
        course_number = number + 1
        course_id = get_input(
            screen,
            f"Enter the ID for course {course_number}: ",
        )
        course_name = get_input(
            screen,
            f"Enter the name for course {course_number} "
            f"({course_id}): ",
        )
        credits = get_number(
            screen,
            f"Enter the number of credits for course "
            f"{course_name} ({course_id}): ",
            float,
        )

        courses.append({
            "id": course_id,
            "name": course_name,
            "credits": credits,
        })

    marks = {}
    for course in courses:
        course_id = course["id"]
        marks[course_id] = {}

        for student in students:
            score = floor_mark(
                get_number(
                    screen,
                    f"Enter the GPA mark for student "
                    f"{student['name']} ({student['id']}) "
                    f"in course {course['name']} ({course_id}): ",
                    float,
                )
            )
            marks[course_id][student["id"]] = score

    for student in students:
        student["gpa"] = calc_gpa(
            student["id"],
            courses,
            marks,
        )

    students.sort(
        key=lambda student: student["gpa"],
        reverse=True,
    )

    screen.clear()
    screen.addstr("STUDENTS SORTED BY GPA\n\n")
    for number, student in enumerate(students, start=1):
        screen.addstr(
            f"{number}. {student['name']} "
            f"({student['id']}) - "
            f"GPA: {student['gpa']:.2f}\n"
        )

    pause(screen)


if __name__ == "__main__":
    curses.wrapper(main)
