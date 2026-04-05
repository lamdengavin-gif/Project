import json
from models.Student import Student
from models.Course import Course
from models.Grade import Grade

class GradingSystem:
    
    def __init__(self):
        self.__students = {}

    
    def add_student(self, student: Student):
        self.__students[student.person_id] = student

    def get_student(self, student_id: str):
        return self.__students.get(student_id)

    def get_all_students(self):
        return self.__students.values()

    
    def assign_grade(self, student_id: str, subject: str, score: float):
        student = self.get_student(student_id)
        if not student:
            raise ValueError("Student not found")

        grade = Grade(subject, score)
        student.add_grade(grade)

    
    def save_to_file(self, filename="data.json"):
        data = {}

        for student_id, student in self.__students.items():
            data[student_id] = {
                "name": student.name,
                "email": student.email,
                "grades": [
                    g.to_dictionary() for g in student.get_grades()
                ]
            }

        with open(filename, "w") as f:
            json.dump(data, f, indent=4)

    
    def load_from_file(self, filename="data.json"):
        try:
            with open(filename, "r") as f:
                data = json.load(f)

            for student_id, info in data.items():
                student = Student(student_id, info["name"], info["email"])

                for g in info["grades"]:
                    grade = Grade(
                        g["subject"],
                        g["score"],
                        g["date_recorded"]
                    )
                    student.add_grade(grade)

                self.add_student(student)

        except FileNotFoundError:
            print("No saved data found. Starting fresh.")