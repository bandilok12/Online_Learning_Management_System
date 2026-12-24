from validation import validate_id,validate_text,LMS_Error

class Enrollment:
    """Represent one student enrolled in one course"""

    def __init__(self,student,course):
        """Link a student to a course and initialize their learning record"""
        self.student = student
        self.course = course
        self.completed_modules = set()
        self.submissions = {}