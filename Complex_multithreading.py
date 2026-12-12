
# Parent Class
class Person:

    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display_person(self):
        print("\n----- Personal Details -----")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)


# Child Class
class Student(Person):

    def __init__(self, name, age, gender, roll_no, course, marks):

        # Calling parent class constructor
        super().__init__(name, age, gender)

        self.roll_no = roll_no
        self.course = course
        self.marks = marks

    def display_student(self):
        print("\n----- Student Details -----")
        print("Roll Number:", self.roll_no)
        print("Course:", self.course)
        print("Marks:", self.marks)

    def calculate_grade(self):

        if self.marks >= 90:
            grade = "A+"
        elif self.marks >= 75:
            grade = "A"
        elif self.marks >= 60:
            grade = "B"
        elif self.marks >= 40:
            grade = "C"
        else:
            grade = "Fail"

        print("Grade:", grade)

    def display_all(self):
        self.display_person()
        self.display_student()
        self.calculate_grade()


# Creating object
s1 = Student("Avdhut", 21, "Male", 101, "MCA", 85)

# Calling methods
s1.display_all()
