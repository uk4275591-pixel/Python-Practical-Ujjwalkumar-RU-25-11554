# Name: Ujjwal Kumar
# Roll Number: RU-25-11554
# Unit: 3 | Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name = emp_id, name
        self.department, self.base_salary = department, base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department,
              f"Monthly salary: Rs.{self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, *args, hourly_rate, hours):
        super().__init__(*args)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

class Intern(Employee):
    def __init__(self, *args, stipend, attendance_factor):
        super().__init__(*args)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = [
    FullTimeEmployee("E01", "Aman", "IT", 30000, hra=5000, da=3000, bonus=2000),
    PartTimeEmployee("E02", "Neha", "HR", 0, hourly_rate=300, hours=60),
    Intern("E03", "Ravi", "IT", 0, stipend=12000, attendance_factor=0.9)
]

total = 0
print("MONTHLY PAYROLL REPORT")
for employee in employees:
    employee.display_info()
    total += employee.calculate_salary()
print(f"Total expenditure: Rs.{total:.2f}")
