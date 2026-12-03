import builtins


def read_int(prompt):
    while True:
        try:
            return int(builtins.input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_float(prompt):
    while True:
        try:
            return float(builtins.input(prompt))
        except ValueError:
            print("Please enter a number.")


class Student:
    """Represents a student with name, ID, and date of birth."""

    def __init__(self, name="", student_id="", dob=""):
        self.__name = name
        self.__student_id = student_id
        self.__dob = dob

    @property
    def name(self):
        return self.__name

    @property
    def student_id(self):
        return self.__student_id

    @property
    def dob(self):
        return self.__dob

    def input(self, index=None):
        """Prompt user to enter student info."""
        label = f" number {index}" if index is not None else ""
        self.__name = builtins.input(f"Enter name for student{label}: ").strip()
        self.__student_id = builtins.input("Enter ID for student: ").strip()
        self.__dob = builtins.input("Enter day of birth of student: ").strip()

    def list(self):
        """Display this student's details."""
        print(
            f"ID: {self.__student_id} | Name: {self.__name} | "
            f"DoB: {self.__dob}"
        )

    def __str__(self):
        return f"{self.__name} ({self.__student_id})"


class Course:
    """Represents a course with an ID and name."""

    def __init__(self, course_id="", name=""):
        self.__course_id = course_id
        self.__name = name

    @property
    def course_id(self):
        return self.__course_id

    @property
    def name(self):
        return self.__name

    def input(self, index=None):
        """Prompt user to enter course info."""
        label = f" number {index}" if index is not None else ""
        self.__course_id = builtins.input(
            f"For course{label}, enter ID: "
        ).strip()
        self.__name = builtins.input("Enter course name: ").strip()

    def list(self):
        """Display this course's details."""
        print(f"ID: {self.__course_id} | Name: {self.__name}")

    def __str__(self):
        return f"{self.__name} ({self.__course_id})"


class MarkSheet:
    """Stores and manages marks for a single course."""

    def __init__(self, course):
        self.__course = course
        self.__marks = {}

    @property
    def course(self):
        return self.__course

    def input(self, students):
        """Prompt user to enter marks for every student in the given list."""
        print(f"\nEntering marks for course: {self.__course.course_id}")
        for student in students:
            score = read_float(
                f"Mark for {student.name} and ({student.student_id}): "
            )
            self.__marks[student.student_id] = score

    def get_mark(self, student_id):
        """Return a student's mark, or 'N/A' if not recorded."""
        return self.__marks.get(student_id, "N/A")

    def list(self, students):
        """Display marks for this course."""
        print(f"\n=== Marks for Course {self.__course.course_id} ===")
        for student in students:
            score = self.get_mark(student.student_id)
            print(f"{student.name} ({student.student_id}): {score}")


class SchoolManager:
    """Top-level manager that ties Students, Courses, and Marks together."""

    def __init__(self):
        self.__students = []
        self.__courses = []
        self.__courses_by_id = {}
        self.__mark_sheets = {}

    def input_students(self):
        """Ask user for the number of students, then input each one."""
        num = read_int("Enter the number of students: ")
        for i in range(num):
            student = Student()
            student.input(i + 1)
            self.__students.append(student)

    def input_courses(self):
        """Ask user for the number of courses, then input each one."""
        num = read_int("\nEnter number of courses: ")
        for i in range(num):
            course = Course()
            course.input(i + 1)
            self.__courses.append(course)
            self.__courses_by_id[course.course_id] = course

    def input_marks(self):
        """Let user select a course and enter marks for all students."""
        if not self.__courses:
            print("No courses found.")
            return
        if not self.__students:
            print("No students found.")
            return

        print("List of courses: ")
        for course in self.__courses:
            course.list()

        selected_id = builtins.input("Select a course ID: ").strip()
        course_obj = self.__find_course(selected_id)
        if course_obj is None:
            print("Course not found!")
            return

        mark_sheet = MarkSheet(course_obj)
        mark_sheet.input(self.__students)
        self.__mark_sheets[selected_id] = mark_sheet

    def list_courses(self):
        """Print all courses."""
        print("\n=== Course List ===")
        for course in self.__courses:
            course.list()

    def list_students(self):
        """Print all students."""
        print("\n=== Student List ===")
        for student in self.__students:
            student.list()

    def list_marks(self):
        """Ask for a course ID and display the marks."""
        view_cid = builtins.input("\nEnter Course ID to view marks: ").strip()
        mark_sheet = self.__mark_sheets.get(view_cid)
        if mark_sheet is None:
            print("No marks recorded for this course.")
            return
        mark_sheet.list(self.__students)

    def __find_course(self, course_id):
        """Return the Course with the given ID, or None."""
        return self.__courses_by_id.get(course_id)


if __name__ == "__main__":
    manager = SchoolManager()

    manager.input_students()
    manager.input_courses()
    manager.input_marks()

    manager.list_courses()
    manager.list_students()
    manager.list_marks()
