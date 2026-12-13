
# Employee Payroll Management System

# Parent Class
class Employee:

    def __init__(self, employee_id, name, department):

        self.employee_id = employee_id
        self.name = name
        self.department = department

    def calculate_salary(self):

        return 0

    def display_details(self):

        print("\nEmployee ID:", self.employee_id)
        print("Employee Name:", self.name)
        print("Department:", self.department)

# Child Class 1
class FullTimeEmployee(Employee):

    def __init__(self, employee_id, name, department,
                 basic_salary, bonus):

        super().__init__(employee_id, name, department)

        self.basic_salary = basic_salary
        self.bonus = bonus

    # Overriding parent method
    def calculate_salary(self):

        return self.basic_salary + self.bonus

    def display_details(self):

        print("\n----- FULL TIME EMPLOYEE -----")

        super().display_details()

        print("Basic Salary:", self.basic_salary)
        print("Bonus:", self.bonus)
        print("Total Salary:", self.calculate_salary())

# Child Class 2
class PartTimeEmployee(Employee):

    def __init__(self, employee_id, name, department,
                 working_hours, hourly_rate):

        super().__init__(employee_id, name, department)

        self.working_hours = working_hours
        self.hourly_rate = hourly_rate

    # Overriding parent method
    def calculate_salary(self):

        return self.working_hours * self.hourly_rate

    def display_details(self):

        print("\n----- PART TIME EMPLOYEE -----")

        super().display_details()

        print("Working Hours:", self.working_hours)
        print("Hourly Rate:", self.hourly_rate)
        print("Total Salary:", self.calculate_salary())

# Child Class 3
class Manager(Employee):

    def __init__(self, employee_id, name, department,
                 basic_salary, allowance, performance_bonus):

        super().__init__(employee_id, name, department)

        self.basic_salary = basic_salary
        self.allowance = allowance
        self.performance_bonus = performance_bonus

    # Overriding parent method
    def calculate_salary(self):

        return (
            self.basic_salary
            + self.allowance
            + self.performance_bonus
        )

    def display_details(self):

        print("\n----- MANAGER DETAILS -----")

        super().display_details()

        print("Basic Salary:", self.basic_salary)
        print("Allowance:", self.allowance)
        print("Performance Bonus:", self.performance_bonus)
        print("Total Salary:", self.calculate_salary())

# Child Class 4
class Freelancer(Employee):

    def __init__(self, employee_id, name, department,
                 projects_completed, payment_per_project):

        super().__init__(employee_id, name, department)

        self.projects_completed = projects_completed
        self.payment_per_project = payment_per_project

    # Overriding parent method
    def calculate_salary(self):

        return self.projects_completed * self.payment_per_project

    def display_details(self):

        print("\n----- FREELANCER DETAILS -----")

        super().display_details()

        print("Projects Completed:", self.projects_completed)
        print("Payment Per Project:", self.payment_per_project)
        print("Total Salary:", self.calculate_salary())

# Main Program

employee1 = FullTimeEmployee(
    101, "Rahul", "IT", 40000, 5000
)

employee2 = PartTimeEmployee(
    102, "Priya", "HR", 100, 300
)

employee3 = Manager(
    103, "Amit", "Management", 60000, 10000, 15000
)

employee4 = Freelancer(
    104, "Sneha", "Development", 5, 8000
)

# Storing different objects in one list
employees = [
    employee1,
    employee2,
    employee3,
    employee4
]

print("\n================================")
print("   EMPLOYEE PAYROLL SYSTEM")
print("================================")

total_payroll = 0

# Using polymorphism
for employee in employees:

    employee.display_details()

    salary = employee.calculate_salary()

    total_payroll += salary

print("\n================================")
print("       PAYROLL SUMMARY")
print("================================")

print("Total Employees:", len(employees))

print("Total Monthly Payroll:", total_payroll)

print("Average Employee Salary:",
      total_payroll / len(employees))

print("\nPayroll Generated Successfully!")
