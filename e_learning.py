"""
Learning System (shown in the canvas). It includes:

User model (Student, Instructor)

Content model (Course, Module, Lesson)

Assessments and Submissions (submit & grade)

Enrollment records and a simple Gradebook

An ELearningPlatform manager with methods to create courses, enroll students, submit and grade assessments, search courses, and generate transcripts

A runnable demo under if __name__ == "__main__": that shows typical usage (create instructor, course, enroll students, submit & grade) and prints transcripts

How to run it:

Open the code document titled E Learning System in the canvas.

Save it as e_learning_system.py locally (or copy/paste).

Run python e_learning_system.py (requires Python 3.8+).

What I can do next (pick any):

Expand the prototype with persistence (save/load JSON), or a tiny CLI or web API (Flask/FastAPI).

Add role-based access control and permissions.

Add auto-graded quizzes and basic analytics dashboards.

Convert it into a multi-file package or provide unit tests and type checks.
"""
class eLearning:
    def __init__(self):
        self.courses = []
        self.users = []
        self.enrollments = []
        self.assessments = []   
        self.submissions = []
        self.gradebook = {} 
    def add_user(self, user):
        self.users.append(user)
    def add_course(self, course):
        self.courses.append(course)
    def add_enrollment(self, enrollment):
        self.enrollments.append(enrollment)
    def add_assessment(self, assessment):
        self.assessments.append(assessment)
    def add_submission(self, submission):
        self.submissions.append(submission)
    def grade_submission(self, submission, grade):  
        submission.grade = grade
        self.gradebook[(submission.student.user_id, submission.assessment.assessment_id)] = grade
    def get_transcript(self, student):  
        transcript = []
        for (user_id, assessment_id), grade in self.gradebook.items():
            if user_id == student.user_id:
                assessment = next((a for a in self.assessments if a.assessment_id == assessment_id), None)
                if assessment:
                    transcript.append((assessment.title, grade))
        return transcript
class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
class Student(User):    
    def __init__(self, user_id, name):
        super().__init__(user_id, name)
class Instructor(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name)
class Course:
    def __init__(self, course_id, title, instructor):
        self.course_id = course_id
        self.title = title
        self.instructor = instructor
        self.modules = []
    def add_module(self, module):
        self.modules.append(module)
class Module:
    def __init__(self, module_id, title):
        self.module_id = module_id
        self.title = title
        self.lessons = []
    def add_lesson(self, lesson):
        self.lessons.append(lesson)
class Lesson:
    def __init__(self, lesson_id, title, content):
        self.lesson_id = lesson_id
        self.title = title
        self.content = content
class Enrollment:
    def __init__(self, student, course):
        self.student = student
        self.course = course
class Assessment:
    def __init__(self, assessment_id, title, course):
        self.assessment_id = assessment_id
        self.title = title
        self.course = course
class Submission:
    def __init__(self, submission_id, student, assessment, content):
        self.submission_id = submission_id
        self.student = student
        self.assessment = assessment
        self.content = content
        self.grade = None
if __name__ == "__main__":
    platform = eLearning()
    instructor = Instructor(user_id=1, name="Dr. Paul")
    platform.add_user(instructor)
    course = Course(course_id=101, title="Intro to Python", instructor=instructor)
    platform.add_course(course)
    module1 = Module(module_id=1, title="Basics")
    lesson1 = Lesson(lesson_id=1, title="Variables", content="Introduction to variables.")
    lesson2 = Lesson(lesson_id=2, title="Data Types", content="Overview of data types.")
    module1.add_lesson(lesson1)
    module1.add_lesson(lesson2)
    course.add_module(module1)
    student1 = Student(user_id=2, name="Timothy")
    student2 = Student(user_id=3, name="Apostle")
    platform.add_user(student1)
    platform.add_user(student2)
    enrollment1 = Enrollment(student=student1, course=course)
    enrollment2 = Enrollment(student=student2, course=course)
    platform.add_enrollment(enrollment1)
    platform.add_enrollment(enrollment2)
    assessment1 = Assessment(assessment_id=201, title="Quiz 1", course=course)
    platform.add_assessment(assessment1)
    submission1 = Submission(submission_id=301, student=student1, assessment=assessment1, content="Alice's answers")
    submission2 = Submission(submission_id=302, student=student2, assessment=assessment1, content="Bob's answers")
    platform.add_submission(submission1)
    platform.add_submission(submission2)
    platform.grade_submission(submission1, 95)
    platform.grade_submission(submission2, 88)
    print(Submission)
    print(f"Transcript for {student1.name}: {platform.get_transcript(student1)}")
    print(f"Transcript for {student2.name}: {platform.get_transcript(student2)}")
    print("-----")