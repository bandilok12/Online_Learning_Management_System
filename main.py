from enrollment import Enrollment
from storage import load_data,save_data
from validation import LMS_Error,Storage_Error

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

def owned_course(lms):
    """Read instructor and course IDs and verify ownership"""
    return lms.get_instructor_course(input("Instructor ID: "),input("Course ID: "))

def student_enrollment(lms):
    """Read student and course IDs and verify enrollment"""
    return lms.get_enrollment(input("Student ID: "),input("Course ID: "))

def add_module(lms):
    """Allow the assigned instructor to add course learning content"""
    course = owned_course(lms)
    course.add_module(input("Module ID: "),input("Module title: "),input("Module content: "))
    print("Learning module added successfully")

def view_modules(lms):
    """Display all module content for an enrolled student"""
    enrollment = student_enrollment(lms)
    print(f"\nLearning Modules - {enrollment.course.name}")
    if not enrollment.course.modules:
        print("No learning modules available")
    for module_id,module in enrollment.course.modules.items():
        status = "Completed" if module_id in enrollment.completed_modules else "Pending"
        print(f"{module_id}: {module['title']} [{status}]")
        print(module["content"])

def complete_module(lms):
    """Mark a learning module complete for the enrolled student"""
    student_enrollment(lms).complete_module(input("Module ID: "))
    print("Learning module completed successfully")

def add_assignment(lms):
    """Allow the assigned instructor to create an assignment"""
    course = owned_course(lms)
    course.add_assignment(input("Assignment ID: "),input("Assignment title: "),
                          input("Description: "),input("Maximum marks (1-100): "))
    print("Assignment created successfully")

def view_assignments(lms):
    """Display assignment descriptions and the student's submission status"""
    enrollment = student_enrollment(lms)
    print(f"\nAssignments - {enrollment.course.name}")
    if not enrollment.course.assignments:
        print("No assignments available")
    for assignment_id,assignment in enrollment.course.assignments.items():
        print(f"{assignment_id}: {assignment['title']} ({assignment['max_marks']} marks)")
        print(assignment['description'])
        submission = enrollment.submissions.get(assignment_id)
        if submission is None:
            print("Status: Not submitted")
        elif submission['score'] is None:
            print("Status: Submitted, awaiting grading")
        else:
            print(f"Status: Graded | Score: {submission['score']}/{assignment['max_marks']}")

def submit_assignment(lms):
    """Save an answer submitted by an enrolled student"""
    enrollment = student_enrollment(lms)
    enrollment.submit_assignment(input("Assignment ID: "),input("Your answer: "))
    print("Assignment submitted successfully")

def grade_assignment(lms):
    """Show a submission to its instructor and record the score"""
    instructor_id = input("Instructor ID: ")
    course_id = input("Course ID: ")
    student_id = input("Student ID: ")
    assignment_id = input("Assignment ID: ")
    submission = lms.get_submission(instructor_id,student_id,course_id,assignment_id)
    print(f"Student answer: {submission['answer']}")
    lms.grade_assignment(instructor_id,student_id,course_id,assignment_id,input("Score: "))
    print("Score recorded successfully")

def view_progress(lms):
    """Display completion percentage,score and certificate eligibility"""
    student_enrollment(lms).view_progress()

def view_certificate(lms):
    """Display the certificate eligibility result and qualifying criteria"""
    enrollment = student_enrollment(lms)
    print(f"Certificate requires all modules and assignments completed,and "
          f"{Enrollment.pass_percentage}% or higher assignment marks")
    print("A course must contain at least one module and one assignment")
    enrollment.view_progress()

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
    """Display the roster of a course to its assigned instructor"""
    owned_course(lms).view_roster()

def view_student_courses(lms):
    """Display all courses enrolled by a student"""
    student = lms.get_student(input("Student ID: "))
    print(f'\nCourses enrolled by {student.name}')
    if not student.enrollments:
        print("No course enrollments")
    for enrollment in student.enrollments.values():
        print(f'{enrollment.course.course_id}: {enrollment.course.name}')

MENU = {
    "1":("Student Registration",register_student,True),
    "2":("Instructor Registration",register_instructor,True),
    "3":("Course Creation",create_course,True),
    "4":("Course Enrollment",enroll_student,True),
    "5":("Add Learning Module",add_module,True),
    "6":("View Learning Modules",view_modules,False),
    "7":("Complete Learning Module",complete_module,True),
    "8":("Create Assignment",add_assignment,True),
    "9":("View Assignments and Scores",view_assignments,False),
    "10":("Submit Assignment",submit_assignment,True),
    "11":("Score Management",grade_assignment,True),
    "12":("Course Progress and Completion Percentage",view_progress,False),
    "13":("Certificate Eligibility",view_certificate,False),
    "14":("View Available Courses",view_courses,False),
    "15":("View Registered Users",view_users,False),
    "16":("View Course Student Roster",view_roster,False),
    "17":("View Student's Enrolled Courses",view_student_courses,False)}

def main():
    """Load the saved LMS and run the interactive menu"""
    lms = load_data()
    print(f"----> Welcome to {lms.name} ---->")
    while True:
        print("\n---------- LMS MENU ----------")
        for choice, operation in MENU.items():
            print(f"{choice}. {operation[0]}")
        print("0. Exit")
        try:
            choice = input("Enter your choice: ").strip()
            if choice == "0":
                print("Thank you for using LMS")
                break
            if choice not in MENU:
                raise LMS_Error("Invalid menu choice. Please try again.")
            label, operation, changes_data = MENU[choice]
            print(f"\n--- {label} ---")
            operation(lms)
            if changes_data:
                save_data(lms)
                print("Results stored successfully")
        except LMS_Error as error:
            print("Error:", error)

main()

