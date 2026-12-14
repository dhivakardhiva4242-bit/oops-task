#Question 2: Employee Salary Management

#Concepts: Inheritance + Method Overriding + Polymorphism

#Create a parent class Employee with:

#. Employee name
#. Basic salary
#. Method calculate_salary()

#Create three child classes:

#1. Developer
#Override calculate_salary().
#Add 20% bonus to basic salary.
#2. Manager
#Override calculate_salary().
#Add 30% bonus to basic salary.

#3. Intern
#Override calculate_salary().
#Add ₹2,000 to basic salary.

#Requirements:

#1. Create objects for all three employees.
#2. Store them in a list.
#3. Use a loop to call calculate_salary() for every employee.

class Employee:
    def __init__(self, name, basic_salary):
        self.name = name
        self.basic_salary = basic_salary

    def calculate_salary(self):
        return self.basic_salary


class Developer(Employee):
    def calculate_salary(self):
        return self.basic_salary + self.basic_salary * 0.20


class Manager(Employee):
    def calculate_salary(self):
        return self.basic_salary + self.basic_salary * 0.30


class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000

employees = [Developer("Arun", 50000),Manager("Priya", 70000),Intern("Karthik", 10000)]

for emp in employees:
    print(f"{emp.name} ({type(emp).__name__}): ₹{emp.calculate_salary():.2f}")
