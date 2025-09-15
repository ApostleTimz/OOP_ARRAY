class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_info(self):
        return f"Name: {self.name}, Email: {self.email}"


class Student(User):
    def __init__(self, name, email, student_id):
        super().__init__(name, email)
        self.student_id = student_id
        self.courses = []

    def enroll(self, course):
        self.courses.append(course)
        return f"{self.name} enrolled in {course.title}"


class Instructor(User):
    def __init__(self, name, email, expertise):
        super().__init__(name, email)
        self.expertise = expertise

    def teach(self, course):
        course.instructor = self
        return f"{self.name} is teaching {course.title}"


class Course:
    def __init__(self, title):
        self.title = title
        self.instructor = None


if __name__ == "__main__":
    student1 = Student("Timothy", "bulusakwashikitimothy@gmail.com", "S001")
    instructor1 = Instructor("Apostle", "blockfuse.com", "Computer Science")
    course1 = Course("Python Basics")

    print(student1.enroll(course1))
    print(instructor1.teach(course1))
    print(student1.display_info())
    print(instructor1.display_info())
