from datetime import date

class Grade:
    # subject, score,date_recorded:
    def __init__(self, subject: str, score: float, date_recorded: str = None):
        self.subject = subject
        self.score = score
        self.date_recorded = date_recorded if date_recorded else str(date.today())

    @property
    def subject(self):
        return self.__subject

    @subject.setter
    def subject(self, sub: str):
        if not sub or not sub.strip():
            raise ValueError("Subject cannot be empty")
        self.__subject = sub.strip().title()

    @property
    def score(self):
        return self.__score

    @score.setter
    def score(self, value: float):
        try:
            value = float(value)
        except:
            raise ValueError("Score must be a number")
        
        if value < 0 or value > 100:
                raise ValueError("Score must be between 0 and 100")

        self.__score = round(value,2)

    @property
    def date_recorded(self):
        return self.__date_recorded

    @date_recorded.setter
    def date_recorded(self, value: str):
        if not value:
            raise ValueError("Date cannot be empty")

        self.__date_recorded = value

    
    def letter_grade(self) -> str:
        if self.__score >= 90:
            return "A"
        elif self.__score >= 80:
            return "B"
        elif self.__score >= 70:
            return "C"
        elif self.__score >= 60:
            return "D"
        else:
            return "F"
    def to_dictionary(self):
        return {
            "subject": self.__subject,
            "score": self.__score,
            "date_recorded": self.__date_recorded,
            "letter_grade": self.letter_grade()
        }
    
    @staticmethod
    def from_dict(data:dict) -> 'Grade':
        return Grade(subject=data["subject"],score=float(data["score"]),date_recorded=data["date_recorded"])

    def __str__(self):
        return(f"Subjet:{self.__subject:<15} | " f"Score:{self.__score:>6} | " f"Grade: {self.letter_grade()} | " f"Date: {self.__date_recorded}")
    
    def __repr__(self):
        return (f"Grade(subject='{self.__subject}', score={self.__score}, date='{self.__date_recorded}')")