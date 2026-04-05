from abc import ABC, abstractmethod

class Person(ABC):
# __init__ you need to have the ID,Name,Email
    def __init__(self, person_id:str , name:str , email:str):
        self.person_id = person_id
        self.name = name
        self.email = email
    
    #Getters

    @property
    def person_id(self):
        return self.__person_id
    
    @property
    def name(self):
        return self.__name

    @property
    def email(self):
        return self.__email

    #Setters

    @name.setter
    def name(self, new_name:str):
        if not new_name.strip():
            raise ValueError("Name cannot be empty")
        self.__name = new_name

    @email.setter
    def email(self, new_email: str):
        if not new_email.strip():
            raise ValueError("Email cannot be empty")
        self.__email = new_email

    @person_id.setter
    def person_id(self, value: str):
        if not value.strip():
            raise ValueError("ID cannot be empty.")
        self.__person_id = value

    #Abstract Method (polymorphism)

    @abstractmethod
    def display_info(self):
        pass

    def __str__(self):
        return f"[{self.__class__.__name__}]ID: {self.__person_id}, Name: {self.__name}, Email: {self.__email}"