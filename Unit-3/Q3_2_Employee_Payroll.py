
# Name: Riya Rani
# Roll No: RU-25-11190
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department,
                 salary, hra, da, bonus):
        super().__init__(emp_id, name, department, salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance

    def calculate_salary(self):
        return self.stipend * self.attendance / 100


employees = []

employees.append(FullTimeEmployee(
    1, "Aman", "IT", 30000, 5000, 3000, 2000))

employees.append(PartTimeEmployee(
    2, "Riya", "HR", 500, 40))

employees.append(Intern(
    3, "Rahul", "IT", 10000, 90))

total = 0

print("--- MONTHLY PAYROLL ---")

for emp in employees:
    emp.display_info()
    total += emp.calculate_salary()

print("Total Expenditure:", total)
