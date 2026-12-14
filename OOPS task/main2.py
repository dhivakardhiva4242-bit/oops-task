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


employees = [
    Developer("Arun", 50000),
    Manager("Priya", 70000),
    Intern("Karthik", 10000)
]

for emp in employees:
    print(f"{emp.name} ({type(emp).__name__}): ₹{emp.calculate_salary():.2f}")