from models.Student import Student
from models.Teacher import Teacher
from models.Course import Course
from Core.GradingSystem import GradingSystem

class Menu:
    def __init__(self):
        
        self.system = GradingSystem()
        self.teacher = None
        self.course = {}
        self.system.load_from_file()
    
    #Main
    def main_menu(self):
        print("\n===== COURSE MANAGEMENT SYSTEM =====")

        while True:
            print("\n---------Main Menu---------")
            print("1. Teacher Setup")
            print("2. Student Management")
            print("3. Course Management")
            print("4. Grade Management")
            print("5. View Reports")
            print("6. Save and Exit")

            choice = input("Enter your choice (1-6): ")

            try:
                if choice == "1":
                    self.teacher_menu()
                    # placeholder for teacher features

                elif choice == "2":
                    self.student_menu()
                    # placeholder for student menu

                elif choice == "3":
                    self.course_menu()
                    # placeholder

                elif choice == "4":
                    self.grade_menu()
                    # placeholder

                elif choice == "5":
                    self.report_menu()
                    # placeholder (display students etc.)

                elif choice == "6":
                    print("Saving data...")
                    self.system.save_to_file()
                    print("Goodbye!")
                    break

                else:
                    print("Invalid choice. Try again.")

            except Exception as e:
                print(f"Error: {e}")

    #Teacher Menu

    def teacher_menu(self):
        while True:
            print("\n--- Teacher Setup ---")
            print("1. Create Teacher")
            print("2. View Teacher Info")
            print("3. Back")

            choice = input("Enter your choice (1-3): ")

            try:
                # 1. CREATE TEACHER
                if choice == "1":
                    person_id = input("Enter Teacher ID: ").strip()
                    name = input("Enter Name: ").strip()
                    email = input("Enter Email: ").strip()
                    subject = input("Enter Subject: ").strip()

                    self.teacher = Teacher(person_id, name, email, subject)
                    print(f"Teacher {name} created successfully!")

                # 2. VIEW TEACHER
                elif choice == "2":
                    if not self.teacher:
                        print("No teacher found. Please create one first.")
                    else:
                        print("\n--- Teacher Info ---")
                        self.teacher.display_info()   # uses print()

                # 3. BACK
                elif choice == "3":
                    print("Returning to Main Menu...")
                    break

                else:
                    print("Invalid choice. Try again.")

            except Exception as e:
                print(f" Error: {e}")

    def student_menu(self):
        while True:
            print("\n--- STUDENT MANAGEMENT---")
            print("1. Add Student")
            print("2. View All Students")
            print("3. Search Student")
            print("4. Back")

            choice = input("Enter your choice (1-4): ").strip()

            try:
                if choice == "1":
                    # Add Student
                    person_id = input("Enter Student ID: ").strip()
                    name = input("Enter Name: ").strip()
                    email = input("Enter Email: ").strip()

                    student = Student(person_id, name, email)
                    self.system.add_student(student)

                    print(f"Student {name} has been added!")

                elif choice == "2":
                    # View All Students
                    students = list(self.system.get_all_students())

                    if not students:
                        print("No students available.")
                    else:
                        print("\n--- All Students ---")
                        for student in students:
                            student.display_info()

                elif choice == "3":
                    # Search Student
                    student_id = input("Enter Student ID: ").strip()
                    student = self.system.get_student(student_id)

                    if student is None:
                        print("Student not found.")
                    else:
                        print("\n--- Student Info ---")
                        student.display_info()

                elif choice == "4":
                    # Back
                    print("Returning to Main Menu...")
                    break

                else:
                    print("Invalid choice.")

            except Exception as e:
                print(f" Error: {e}")

    def course_menu(self):

        while True:
            print("\n--- Course Management ---")
            print("1. Create Course")
            print("2. Add Student to Course")
            print("3. View Course Info")
            print("4. Remove Student from Course")
            print("5. Back")

            choice = input("Enter your choice (1-5): ").strip()

            try:
                # 1. CREATE COURSE
                if choice == "1":
                    course_code = input("Enter Course Code").strip()
                    course_name = input("Enter Course Name: ").strip
                    course =Course(course_code,course_name)

                    if course_name in self.course:
                        print(" Course already exists.")
                    else:
                        self.course[course_code] = course
                        print(f"Course {course_name} created!")

                # 2. ADD STUDENT TO COURSE
                elif choice == "2":
                    course_code = input("Enter Course Code: ").strip()
                    course = self.course.get(course_code)
                    if not course:
                        print("Course not found.")
                        return

                    student_id = input("Enter Student ID: ")
                    student = self.system.get_student(student_id)

                    if not student:
                        print("Student not found.")
                        return

                    course.add_student(student)
                    print("Student added to course!")

                # 3. VIEW COURSE INFO
                elif choice == "3":
                    course_code = input("Enter Course code: ").strip()
                    course = self.course.get(course_code)

                    if course is None:
                        print("Course not found.")
                    else:
                        print("\n--- Course Info ---")
                        print(f"\nCourse: {course}")
                        print(f"Course Average: {course.get_course_average()}")
                        print("Students:")
                        for student in course.get_student():
                            print(f"{student.name} | Avg: {student.get_avarage_grade()} |"
                                  f"Grade: {student.get_avarage_perforamnce()}"
                                  f"Status: {student.get_status()}")
                        

                # 4. REMOVE STUDENT FROM COURSE
                elif choice == "4":
                    course_code = input("Enter Course Code: ").strip()
                    course = self.course.get(course_code)

                    student_id = input("Enter Student ID: ")

                    if course is None:
                        print(" Course not found.")
                    else:
                        course.remove_student(student_id)
                        print(" Student removed from course!")

                # 5. BACK
                elif choice == "5":
                    print("Returning to Main Menu...")
                    break

                else:
                    print("Invalid choice.")

            except Exception as e:
                print(f"Error: {e}")

    def grade_menu(self):

        while True:
            print("\n--- Grade Management ---")
            print("1. Assign Grade")
            print("2. Remove Grade")
            print("3. View Student")
            print("4. Back")

            choice = input("Enter your choice (1-4): ")

            try:
                # 1. ASSIGN GRADE
                if choice == "1":
                    student_id = input("Enter Student ID: ").strip()
                    subject = input("Enter Subject: ").strip()
                    score = float(input("Enter Score: "))

                    student = self.system.get_student(student_id)

                    if student is None:
                        print(" Student not found.")
                    else:
                        self.system.assign_grade(student_id, subject, score)
                        print(" Grade assigned!")

                # 2. REMOVE GRADE
                elif choice == "2":
                    student_id = input("Enter Student ID: ").strip()
                    subject = input("Enter Subject to remove: ").strip()

                    student = self.system.get_student(student_id)

                    if student is None:
                        print("Student not found.")
                    else:
                        student.remove_grade(subject)
                        print("Grade removed!")

                # 3. VIEW STUDENT
                elif choice == "3":
                    student_id = input("Enter Student ID: ").strip()
                    student = self.system.get_student(student_id)

                    if student is None:
                        print(" Student not found.")
                    else:
                        print("\n--- Student Info ---")
                        for grade in student.get_grade():
                            print(grade)

                # 4. BACK
                elif choice == "4":
                    print("Returning to Main Menu...")
                    break

                else:
                    print("Invalid choice.")

            except Exception as e:
                print(f" Error: {e}")

    def report_menu(self):
        while True:
            print("\n--- Reports ---")
            print("1. View All Students")
            print("2. View Student Report")
            print("3. View Course Report")
            print("4. Back")

            choice = input("Enter your choice (1-4): ")

            try:
                # 1. VIEW ALL STUDENTS
                if choice == "1":
                    students = list(self.system.get_all_students())

                    if not students:
                        print(" No students available.")
                    else:
                        print("\n--- All Students ---")
                        for student in students:
                            student.display_info()

                # 2. VIEW STUDENT REPORT
                elif choice == "2":
                    student_id = input("Enter Student ID: ").strip()
                    student = self.system.get_student(student_id)

                    if student is None:
                        print(" Student not found.")
                    else:
                        print("\n--- Student Report ---")
                        student.display_info()

                # 3. VIEW COURSE REPORT
                elif choice == "3":
                    course_code = input("Enter Course Name: ").strip()
                    course = self.course.get(course_code)

                    if course is None:
                        print(" Course not found.")
                    else:
                        print("\n--- Course Report ---")
                        print(f"\nCourse: {course}")
                        print(f"Course Average: {course.get_course_average()}")
                        print("Students:")
                        for student in course.get_student():
                            student.display_info()
                # 4. BACK
                elif choice == "4":
                    print("Returning to Main Menu...")
                    break

                else:
                    print("Invalid choice.")

            except Exception as e:
                print(f"Error: {e}")