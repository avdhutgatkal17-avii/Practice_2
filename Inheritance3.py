
# UNIVERSITY STUDENT MANAGEMENT SYSTEM
# Using Inheritance

# Base Class

class Person:

    def __init__(self, name, age, address):

        self.name = name
        self.age = age
        self.address = address

    def display_person(self):

        print("\nName:", self.name)
        print("Age:", self.age)
        print("Address:", self.address)


# Derived Class

class Student(Person):

    def __init__(self, name, age, address,
                 roll_number, course):

        super().__init__(name, age, address)

        self.roll_number = roll_number
        self.course = course

    def display_student(self):

        self.display_person()

        print("Roll Number:", self.roll_number)
        print("Course:", self.course)


# Multilevel Inheritance

class Undergraduate(Student):

    def __init__(self, name, age, address,
                 roll_number, course, semester, marks):

        super().__init__(
            name, age, address, roll_number, course
        )

        self.semester = semester
        self.marks = marks

    def calculate_result(self):

        if self.marks >= 75:
            return "Distinction"

        elif self.marks >= 60:
            return "First Class"

        elif self.marks >= 40:
            return "Pass"

        else:
            return "Fail"

    def display_details(self):

        print("\n===== UNDERGRADUATE STUDENT =====")

        self.display_student()

        print("Semester:", self.semester)
        print("Marks:", self.marks)

        print("Result:", self.calculate_result())


# Another Derived Class

class Postgraduate(Student):

    def __init__(self, name, age, address,
                 roll_number, course, specialization,
                 project_marks):

        super().__init__(
            name, age, address, roll_number, course
        )

        self.specialization = specialization
        self.project_marks = project_marks

    def calculate_result(self):

        if self.project_marks >= 75:
            return "Excellent"

        elif self.project_marks >= 60:
            return "Very Good"

        elif self.project_marks >= 40:
            return "Pass"

        else:
            return "Fail"

    def display_details(self):

        print("\n===== POSTGRADUATE STUDENT =====")

        self.display_student()

        print("Specialization:", self.specialization)

        print("Project Marks:", self.project_marks)

        print("Project Result:", self.calculate_result())


# Creating Undergraduate Object

student1 = Undergraduate(
    "Rahul", 20, "Nashik",
    101, "BCA", 6, 82
)


# Creating Postgraduate Object

student2 = Postgraduate(
    "Avdhut", 21, "Pune",
    201, "MCA", "Artificial Intelligence", 88
)


# Displaying Student Details

print("\n================================")
print("   UNIVERSITY MANAGEMENT SYSTEM")
print("================================")

student1.display_details()

student2.display_details()


# Summary

print("\n===== UNIVERSITY SUMMARY =====")

print("Undergraduate Student:", student1.name)

print("Postgraduate Student:", student2.name)

print("Total Students: 2")

print("\nStudent Records Generated Successfully!")
