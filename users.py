from validation import validate_id,validate_text,check_duplicate,get_record,LMS_Error
from enrollment import Enrollment

class User:
    """Represent shared user details and behavior"""

    num_users = 0 

    def __init__(self,user_id,name):
        """Initialize common user details."""
        self.user_id = validate_id(user_id)
        self.name = validate_text(name,"Name")
        User.num_users += 1

    @classmethod
    def get_num_users(cls):
        """Return the number of User objects created in this process"""
        return User.num_users

    @staticmethod
    def get_user_type():
        """Return the common user type"""
        return "User"

    def to_dict(self):
        """Convert common user attributes into a dictionary"""
        return {"user_id":self.user_id,"name":self.name}


class Student(User):
    """Represent a user who enrolls in courses"""
    def __init__(self,student_id,name):
        """Initialize the student and their enrolled courses"""
        super().__init__(student_id,name)
        self.student_id = self.user_id
        self.enrollments = {}

    @staticmethod
    def get_user_type():
        """Override the base method to identify a student"""
        return "Student"

    def enroll(self,course):
        """Create an enrollment and update both student and course"""
        check_duplicate(self.enrollments,course.course_id,"Enrollment")
        enrollment = Enrollment(self,course)
        course.add_student(enrollment)
        self.enrollments[course.course_id] = enrollment
        return enrollment

    def get_enrollment(self,course_id):
        """Return the student's enrollment for a course"""
        return get_record(self.enrollments,course_id,"Enrollment")

    def to_dict(self):
        """Convert student details and nested enrollments into a dictionary"""
        results = super().to_dict()
        results["enrollments"] = {
            course_id:enrollment.to_dict()
            for course_id,enrollment in self.enrollments.items()}
        return results


class Instructor(User):
    """Represent a user who manages courses"""
    def __init__(self,instructor_id,name):
        """Initialize the instructor and their assigned courses"""
        super().__init__(instructor_id,name)
        self.instructor_id = self.user_id
        self.courses = {}

    @staticmethod
    def get_user_type():
        """Override the base method to identify an instructor"""
        return "Instructor"

    def assign_course(self,course):
        """Link an instructor to a course they own"""
        if course.instructor is not self:
            raise LMS_Error("Courses belongs to a different instructor")
        check_duplicate(self.courses,course.course_id,"Course")
        self.courses[course.course_id] = course

    def get_course(self,course_id):
        """Course owned by the instructor"""
        return get_record(self.courses,course_id,"Instructor's course")

    def to_dict(self):
        """Convert instructor details into a dictionary"""
        return super().to_dict()
