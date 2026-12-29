from validation import validate_id,validate_text,validate_marks,check_duplicate,get_record,LMS_Error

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

    def add_student(self,enrollment):
        """Add the student's enrollment to this course roster"""
        if enrollment.course is not self:
            raise LMS_Error("Enrollment belongs to a different course")
        student_id = enrollment.student.student_id
        check_duplicate(self.students,student_id,"Course student")
        self.students[student_id] = enrollment

    def add_module(self,module_id,title,content):
        """Add Learning content using a nested dictionary"""
        module_id = validate_id(module_id)
        check_duplicate(self.modules,module_id,"Learning module")
        self.modules[module_id] = {"title":validate_text(title,"Module title"),"content":validate_text(content,"Module content")}

    def get_module(self,module_id):
        """Return the specified learning module"""
        return get_record(self.modules,module_id,"Learning module")

    def add_assignment(self,assignment_id,title,description,max_marks):
        """Add an assignment with valid maximum marks"""
        assignment_id = validate_id(assignment_id)
        check_duplicate(self.assignments,assignment_id,"Assignment")
        self.assignments[assignment_id] = {
            "title":validate_text(title,"Assignment title"),
            "description":validate_text(description,"Assignment description"),
            "max_marks":validate_marks(max_marks,1,100,"Maximum marks")}

    def get_assignment(self,assignment_id):
        """Return the specified assignment."""
        return get_record(self.assignments,assignment_id,"Assignment")


    def view_roster(self):
        """Print all students enrolled in this course"""
        print(f'\nStudent Roster: {self.name} ({self.course_id})')
        if not self.students:
            print("No students enrolled")
        for enrollment in self.students.values():
            print(f'{enrollment.student.student_id}: {enrollment.student.name}')

    def to_dict(self):
        """Convert course data to a dictionary for TXT file storage"""
        return {"course_id":self.course_id,"name":self.name,
                "instructor_id":self.instructor.instructor_id,
                "modules":self.modules,"assignments":self.assignments}