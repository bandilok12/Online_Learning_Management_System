def register_student(lms):
    """Read student details and register the student"""
    lms.register_student(input("Student ID: "),input("Student name: "))
    print("Student registered successfully")

def register_instructor(lms):
    """Read instructor details and register the instructor"""
    lms.register_instructor(input("Instructor ID: "),input("Instructor name: "))
    print("Instructor registered successfully")

def create_course(lms):
    """Create a course for an existing instructor"""
    lms.create_course(input("Course ID: "),input("Course name: "),input("Instructor ID: "))
    print("Course created successfully")

def enroll_student(lms):
    """Enroll a registered student into a course"""
    lms.enroll_student(input("Student ID: "),input("Course ID: "))
    print("Course enrollment successful")

def view_courses(lms):
    """Display all available courses and instructors"""
    print("\nAvailable Courses")
    if not lms.courses:
        print("No courses created")
    for course in lms.courses.values():
        print(f'{course.course_id}: {course.name} | Instructor: {course.instructor.name}')

def view_users(lms):
    """Display registered students and instructors"""
    print("\nRegistered Students")
    if not lms.students:
        print("No students registered")
    for student in lms.students.values():
        print(f'{student.student_id}: {student.name}')
    print("\nRegistered Instructors")
    if not lms.instructors:
        print("No instructor registered")
    for instructor in lms.instructors.values():
        print(f'{instructor.instructor_id}: {instructor.name}')

def view_roster(lms):
    """Display the roster of a course"""
    lms.get_course(input("Course ID: ")).view_roster()

def view_student_courses(lms):
    """Display all courses enrolled by a student"""
    student = lms.get_student(input("Student ID: "))
    print(f'\nCourses enrolled by {student.name}')
    if not student.enrollments:
        print("No course enrollments")
    for enrollment in student.enrollments.values():
        print(f'{enrollment.course.course_id}: {enrollment.course.name}')

        
def main():
    """Provide an executable entry point while LMS features are developed."""
    print("Online Learning Management System - development in progress.")

main()
