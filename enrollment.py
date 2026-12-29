from validation import validate_id,validate_text,validate_marks,LMS_Error

class Enrollment:
    """Represent one student enrolled in one course"""

    pass_percentage = 70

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
        score = validate_marks(score,0,assignment['max_marks'],"Score")
        self.submissions[assignment_id]["score"] = score

    def get_graded_count(self):
        """Count graded submissions,including assignments scored zero"""
        return sum(1 for submission in self.submissions.values() if submission['score'] is not None)

    def get_progress(self):
        """Calculate completion percentage across modules and graded assignments"""
        total = len(self.course.modules) + len(self.course.assignments)
        if total == 0:
            return 0.0
        completed = len(self.completed_modules) + self.get_graded_count()
        return (completed / total)* 100

    def get_score_percentage(self):
        """Calculate total awarded marks as a percentage of all possible marks"""
        total_marks = sum(item['max_marks'] for item in self.course.assignments.values())
        if total_marks == 0:
            return 0.0
        scored_marks = sum(item['score'] for item in self.submissions.values() if item['score'] is not None)
        return (scored_marks / total_marks)*100

    def is_certificate_eligible(self):
        """Check whether all learning items are complete and passing marks earned"""
        return (bool(self.course.modules) and bool(self.course.assignments) and self.get_progress() == 100 and self.get_score_percentage() >= self.pass_percentage)

    def view_progress(self):
        """Display learning progress,scores and certificate eligibility"""
        print(f"\nStudent: {self.student.name} ({self.student.student_id})")
        print(f"Course: {self.course.name} ({self.course.course_id})")
        print(f"Modules completed: {len(self.completed_modules)}/{len(self.course.modules)}")
        print(f"Assignments graded: {self.get_graded_count()}/{len(self.course.assignments)}")
        print(f"Completion percentage: {self.get_progress():.2f}%")
        print(f"Score percentage: {self.get_score_percentage():.2f}%")
        status = "Eligible" if self.is_certificate_eligible() else "Not eligible"
        print(f"Certificate: {status}")

    def to_dict(self):
        """Convert the enrollment to JSON-compatible data"""
        return {"completed_modules":sorted(self.completed_modules),
                "submissions":self.submissions}