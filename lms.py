from users import Student,Instructor
from course import Course
from validation import validate_id,validate_text,check_duplicate,get_record,LMS_Error

class LearningManagementSystem:
    """Coordinate the registers and relationships of the LMS"""

    def __init__(self,name):
        """Initialize the LMS and its main dictionaries"""
        self.name = validate_text(name,"LMS name")
        self.students = {}
        self.instructors = {}
        self.courses = {}

    def register_student(self,student_id,name):
        """Register a student with a unique student ID"""
        student_id = validate_id(student_id)
        check_duplicate(self.students,student_id,"Student")
        student = Student(student_id,name)
        self.students[student_id] = student
        return student

    def register_instructor(self,instructor_id,name):
        """Register an instructor with a unique instructor ID"""
        instructor_id = validate_id(instructor_id)
        check_duplicate(self.instructors,instructor_id,"Instructor")
        instructor = Instructor(instructor_id,name)
        self.instructors[instructor_id] = instructor
        return instructor

    def get_student(self,student_id):
        """Find a registered student by ID"""
        return get_record(self.students,student_id,"Student")

    def get_instructor(self,instructor_id):
        """Find a registered instructor by IDs"""
        return get_record(self.instructors,instructor_id,"Instructor")

    def get_course(self,course_id):
        """Find a created course by ID"""
        return get_record(self.courses,course_id,"Course")

    def create_course(self,course_id,name,instructor_id):
        """Create a course and assign it to a registered instructor"""
        course_id = validate_id(course_id)
        check_duplicate(self.courses,course_id,"Course")
        instructor = self.get_instructor(instructor_id)
        course = Course(course_id,name,instructor)
        instructor.assign_course(course)
        self.courses[course_id] = course
        return course

    def enroll_student(self,student_id,course_id):
        """Enroll an existing student in an existing course"""
        student = self.get_student(student_id)
        course = self.get_course(course_id)
        return student.enroll(course)

    def get_enrollment(self,student_id,course_id):
        """Find the student's enrollment in a given course"""
        return self.get_student(student_id).get_enrollment(course_id)

    def get_instructor_course(self,instructor_id,course_id):
        """Return a course only when assigned to the specified instructor"""
        return self.get_instructor(instructor_id).get_course(course_id)

    def grade_assignment(self,instructor_id,student_id,course_id,assignment_id,score):
        """Allow an instructor to record a submitted assignment's marks"""
        self.get_instructor_course(instructor_id,course_id)
        enrollment = self.get_enrollment(student_id,course_id)
        enrollment.grade_assignment(assignment_id,score)

    def get_submission(self,instructor_id,student_id,course_id,assignment_id):
        """Return a student's submission to an instructor"""
        course = self.get_instructor_course(instructor_id,course_id)
        assignment_id = validate_id(assignment_id)
        course.get_assignment(assignment_id)
        enrollment = self.get_enrollment(student_id,course_id)
        if assignment_id not in enrollment.submissions:
            raise LMS_Error("Student has not submitted this assignment")
        return enrollment.submissions[assignment_id]

    def to_dict(self):
        """Convert all linked objects into a nested dictionary"""
        results = {
            "name":self.name,
            "students":{},
            "instructors":{},
            "courses":{}}
        for student_id,student in self.students.items():
            results["students"][student_id] = student.to_dict()
        for instructor_id,instructor in self.instructors.items():
            results["instructors"][instructor_id] = instructor.to_dict()
        for course_id,course in self.courses.items():
            results["courses"][course_id] = course.to_dict()
        return results