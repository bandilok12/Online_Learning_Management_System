from validation import validate_id,validate_text

class Course:
    """Represent a course owned by an instructor"""

    def __init__(self,course_id,course_name,instructor):
        """Initialize a course and its related collections"""
        self.course_id = validate_id(course_id)
        self.course_name = validate_text(course_name,"Course name")
        self.instructor = instructor
        self.modules = {}
        self.assignments = {}
        self.students = {}