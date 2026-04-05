from models.Person import Person


class Teacher(Person):

    def __init__(self, person_id: str, name: str, email: str, subject: str):
        super().__init__(person_id, name, email)
        self.subject = subject
    
    #Getter
    @property
    def subject(self):
        return self.__subject

    #Setter
    @subject.setter
    def subject(self, new_subject: str):
        if not new_subject.strip():
            raise ValueError("Subject cannot be empty")
        self.__subject = new_subject

    def assign_grade(self, student , subject:str,score:float):
        from models.Grade import Grade
        grade = Grade(subject,score)
        student.add_grade(grade)
        print(f" Grade Assigned is for  {student.name}, got {score} in {subject}")

    def display_students(self,students : list):
        
        print("=== All Students and Their Averages ===")

        if not students:
            print("No students available.")
            return
        
        for student in students:
            print(f"  {student.name:<20} | "
                  f"Avg: {student.get_average_grade():>6} | "
                  f"Grade: {student.get_average_performance()} | "
                  f"Status: {student.get_status()}")
             
    def display_info(self):

        print(f"[Teacher] {self.name} | ID: {self.person_id} | "f"Email: {self.email} |Subject: {self.subject}")


    #for saving the files (dict for csv)  
    def to_dict(self)-> dict:
        #keys: person_id,name,email,subject
            return {
        "person_id": self.person_id,
        "name": self.name,
        "email": self.email,
        "subject": self.subject,
        "type": "teacher"
        }

    def __str__(self):
            return f"Teacher: {self.name} | ID: {self.person_id} | Subject: {self.__subject}"