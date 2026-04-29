class Employee:
    company = "Asus" # static attribute

    def __init__(self, salary, name, bond, company):
        self.salary = salary
        self.name = name
        self.bond = bond
        self.company = company

    def get_salary(self):
        return self.salary

    def get_info(self):
        return f"The name of the employee is {self.name}"

e1 = Employee(12000, "Dirk", 12, "Tesla")
print(e1.company)
# print(dir(e1))
print(Employee.company)