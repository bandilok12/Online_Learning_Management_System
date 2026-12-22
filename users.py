from validation import validate_id,validate_text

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