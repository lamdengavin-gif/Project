from models.Student import Student

class Course:
    def __init__(self, course_code: str, course_name: str):
        self.__course_code = course_code
        self.__course_name = course_name
        self.__students = []

    def add_student(self, student: Student):
        if not isinstance(student, Student):
            raise TypeError("Must be a Student object")
        self.__students.append(student)

    def remove_student(self, student_id: str):
        self.__students = [
            s for s in self.__students
            if s.person_id != student_id
        ]

    def get_students(self):
        return list(self.__students)

    def get_course_average(self):
        if not self.__students:
            return 0.0

        total = sum(s.get_average_grade() for s in self.__students)
        return total / len(self.__students)

    def __str__(self):
        return f"{self.__course_code} - {self.__course_name}"