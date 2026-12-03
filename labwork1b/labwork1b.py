def read_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a whole number.")


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number.")


num_students = read_int("Enter the number of students:")
students = []

for i in range(num_students):
    name = input(f"Enter name for student number {i + 1}: ").strip()
    student_id = input("Enter ID for student: ").strip()
    dob = input("Enter day of birth of student: ").strip()
    students.append({"name": name, "id": student_id, "dob": dob})

num_courses = read_int("\nEnter number of courses: ")
courses = []

for i in range(num_courses):
    course_id = input(f"For course number {i + 1}, enter ID: ").strip()
    course_name = input("Enter course name: ").strip()
    courses.append({"id": course_id, "name": course_name})

courses_by_id = {course["id"]: course for course in courses}

if not courses:
    print("No courses found.")
if not students:
    print("No students found")
else:
    print("List of courses: ")
    for course in courses:
        print(f"ID: {course['id']} | Name: {course['name']}")

mark = {}
selected_course = input("Select a course ID: ").strip()

if selected_course in courses_by_id:
    mark[selected_course] = {}
    print(f"\nEntering marks for course: {selected_course}")
    for student in students:
        score = read_float(
            f"Mark for {student['name']} and ({student['id']}): "
        )
        mark[selected_course][student["id"]] = score
else:
    print("Course not found!")

print("\n=== Course List ===")
for course in courses:
    print(f"ID: {course['id']} | Name: {course['name']}")

print("\n=== Student List ===")
for student in students:
    print(
        f"ID: {student['id']} | Name: {student['name']} | "
        f"DoB: {student['dob']}"
    )

view_cid = input("\nEnter Course ID to view marks: ").strip()

if view_cid in mark:
    print(f"\n=== Marks for Course {view_cid} ===")
    for student in students:
        student_id = student["id"]
        score = mark[view_cid].get(student_id, "N/A")
        print(f"{student['name']} ({student_id}): {score}")
else:
    print("No marks recorded for this course.")
