from models.Person import Person
from models.Grade import Grade

class Student(Person):

    def __init__(self, person_id: str, name: str, email: str):
        super().__init__(person_id, name, email)
        self.__grades = []
    
    def add_grade(self, grade: 'Grade'):

        if not isinstance(grade, Grade):
            raise TypeError("grade must be a Grade object")

        self.__grades.append(grade)
    
    def remove_grade(self, subject: str):
        original_count = len(self.__grades)

        new_grades = []
        for g in self.__grades:
            if g.subject.lower() != subject.lower():
                new_grades.append(g)
        self.__grades = new_grades

        if len(self.__grades) == original_count:
            raise ValueError(f"No grade for {subject} has been recorded")
        
    def get_grades(self):
        return list(self.__grades)
    
    def get_average_grade(self) -> float:
        if not self.__grades:
            return 0.0

        total = 0
        for grade in self.__grades:
            total += grade.score

        return total / len(self.__grades)
    
    def get_average_performance(self) -> str:
        avg = self.get_average_grade()

        if avg >= 90:
            return "A"
        elif avg >= 80:
            return "B"
        elif avg >= 70:
            return "C"
        elif avg >= 60:
            return "D"
        else:
            return "F"

    def get_status(self) -> str:
        avg = self.get_average_grade()

        return "Pass" if avg >= 60 else "Fail"
    
    def display_info(self):
        print(f"[Student] {self.name} | ID: {self.person_id} | "f"Average: {self.get_average_grade()} | Grade: {self.get_average_performance()}")
