from users import Student,Instructor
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