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

        
def main():
    """Provide an executable entry point while LMS features are developed."""
    print("Online Learning Management System - development in progress.")

main()
