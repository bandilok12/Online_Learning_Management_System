from validation import validate_id,validate_text,LMS_Error

class Enrollment:
    """Represent one student enrolled in one course"""

    def __init__(self,student,course):
        """Link a student to a course and initialize their learning record"""
        self.student = student
        self.course = course
        self.completed_modules = set()
        self.submissions = {}

    def complete_module(self,module_id):
        """Mark an existing course module complete only once"""
        module_id = validate_id(module_id)
        self.course.get_module(module_id)
        if module_id in self.completed_modules:
            raise LMS_Error("Learning module is already completed")
        self.completed_modules.add(module_id)