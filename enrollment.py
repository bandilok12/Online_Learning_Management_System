from validation import validate_id,validate_text,validate_marks,LMS_Error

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

    def submit_assignment(self,assignment_id,answer):
        """Record a student's answer for an existing assignment"""
        assignment_id = validate_id(assignment_id)
        self.course.get_assignment(assignment_id)
        if assignment_id in self.submissions:
            raise LMS_Error("Assignment already submitted")
        self.submissions[assignment_id] = {
            "answer":validate_text(answer,"Answer"),"score":None}

    def grade_assignment(self,assignment_id,score):
        """Store or update a numeric score for a submitted assignment"""
        assignment_id = validate_id(assignment_id)
        assignment = self.course.get_assignment(assignment_id)
        if assignment_id not in self.submissions:
            raise LMS_Error("Student has not submitted this assignment")
        try:
            score = int(score)
        except (TypeError,ValueError):
            raise LMS_Error("Score must be a whole number") from None
        self.submissions[assignment_id]["score"] = score