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
    def __init__(self, name, salary):
        self.name = name
        self.basic_salary = salary

    def calculate_salary(self):
        return self.basic_salary


class Developer(Employee):
    def calculate_salary(self):
        bonus = self.basic_salary * 20 / 100
        return self.basic_salary + bonus


class Manager(Employee):
    def calculate_salary(self):
        bonus = self.basic_salary * 30 / 100
        return self.basic_salary + bonus


class Intern(Employee):
    def calculate_salary(self):
        return self.basic_salary + 2000


e1=Developer("Kavin", 30000)
e2=Manager("Arun", 40000)
e3=Intern("Rahul", 10000)

employees=[e1, e2, e3]

for i in employees:
    print(i.name, i.calculate_salary())
