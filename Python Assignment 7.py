# ------------------------------------------------- #
# Title: Assignment07
# Description: A program that registers students for courses,
#              using data classes, JSON processing, and validation.
# Developer: Alex Pennington
# Date: 12/01/2025
# ------------------------------------------------- #

import json

# ------------------------------------------------- #
#               CONSTANTS
# ------------------------------------------------- #

MENU: str = '''---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course
    2. Show current data  
    3. Save data to a file
    4. Exit the program
-----------------------------------------
'''

FILE_NAME: str = "Enrollments.json"

# ------------------------------------------------- #
#               ERROR HANDLING FUNCTION
# ------------------------------------------------- #
def output_error_messages(message: str, error: Exception = None):
    """
    Displays error messages to the user.
    """
    print("\nERROR:", message)
    if error:
        print("DETAILS:", error)
    print()


# ------------------------------------------------- #
#               DATA CLASSES
# ------------------------------------------------- #

class Person:
    """Stores data about a person."""

    def __init__(self, first_name: str = "", last_name: str = ""):
        self.first_name = first_name
        self.last_name = last_name

    # ----- Properties -----
    @property
    def first_name(self):
        return self.__first_name

    @first_name.setter
    def first_name(self, value: str):
        if value.strip() == "":
            raise ValueError("First name cannot be empty.")
        self.__first_name = value.strip().title()

    @property
    def last_name(self):
        return self.__last_name

    @last_name.setter
    def last_name(self, value: str):
        if value.strip() == "":
            raise ValueError("Last name cannot be empty.")
        self.__last_name = value.strip().title()


class Student(Person):
    """Stores data about a student including the course name."""

    def __init__(self, first_name: str = "", last_name: str = "", course_name: str = ""):
        super().__init__(first_name, last_name)
        self.course_name = course_name

    # ----- Properties -----
    @property
    def course_name(self):
        return self.__course_name

    @course_name.setter
    def course_name(self, value: str):
        if value.strip() == "":
            raise ValueError("Course name cannot be empty.")
        self.__course_name = value.strip().title()

    # ----- Convert object to dict -----
    def to_dict(self) -> dict:
        """Return dictionary form for saving to JSON."""
        return {
            "FirstName": self.first_name,
            "LastName": self.last_name,
            "CourseName": self.course_name
        }

    # ----- Convert dictionary to Student object -----
    @staticmethod
    def from_dict(data: dict):
        """Create a Student object from a dictionary."""
        return Student(
            first_name=data["FirstName"],
            last_name=data["LastName"],
            course_name=data["CourseName"]
        )


# ------------------------------------------------- #
#               FILE PROCESSOR CLASS
# ------------------------------------------------- #

class FileProcessor:
    """Processes data to and from a JSON file."""

    @staticmethod
    def read_data_from_file(file_name: str, student_data: list):
        """Reads JSON data from file and loads it into a list of Student objects."""
        try:
            with open(file_name, "r") as file:
                rows = json.load(file)
                for row in rows:
                    student_data.append(Student.from_dict(row))

        except FileNotFoundError as e:
            output_error_messages("File not found. Creating a new one after save.", e)
        except Exception as e:
            output_error_messages("Error reading file.", e)

    @staticmethod
    def write_data_to_file(file_name: str, student_data: list):
        """Writes Student object data to a JSON file."""
        try:
            rows = [student.to_dict() for student in student_data]

            with open(file_name, "w") as file:
                json.dump(rows, file, indent=4)

            print("\nData successfully saved!\n")

        except Exception as e:
            output_error_messages("Error writing to file.", e)


# ------------------------------------------------- #
#                    IO CLASS
# ------------------------------------------------- #

class IO:
    """Handles user input and program output."""

    @staticmethod
    def output_menu(menu: str):
        """Displays the menu."""
        print(menu)

    @staticmethod
    def input_menu_choice() -> str:
        """Gets the user's menu choice."""
        choice = input("Please choose an option: ")
        return choice.strip()

    @staticmethod
    def output_student_courses(student_data: list):
        """Displays all students in CSV-style rows."""
        print("\n--- Current Student Registrations ---")
        if not student_data:
            print("No registrations found.")
        else:
            for student in student_data:
                print(f"{student.first_name}, {student.last_name}, {student.course_name}")
        print()

    @staticmethod
    def input_student_data(student_data: list):
        """
        Gets user input for student info and adds a Student object to the list.
        """
        try:
            first = input("Enter first name: ")
            last = input("Enter last name: ")
            course = input("Enter course name: ")

            new_student = Student(first, last, course)
            student_data.append(new_student)

            print("\nStudent added successfully!\n")

        except Exception as e:
            output_error_messages("Invalid student data entered.", e)


# ------------------------------------------------- #
#                  MAIN PROGRAM
# ------------------------------------------------- #

menu_choice: str = ""
students: list = []

# Load existing data
FileProcessor.read_data_from_file(FILE_NAME, students)

# Menu loop
while True:
    IO.output_menu(MENU)
    menu_choice = IO.input_menu_choice()

    if menu_choice == "1":
        IO.input_student_data(students)

    elif menu_choice == "2":
        IO.output_student_courses(students)

    elif menu_choice == "3":
        FileProcessor.write_data_to_file(FILE_NAME, students)

    elif menu_choice == "4":
        print("Program ended.")
        break

    else:
        output_error_messages("Please choose a valid option (1-4).")
