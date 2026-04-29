class Employee:
    company = "HP"

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def print_info(self):
        return print(f"Name: {self.name}, Salary: {self.salary}")

    # Static Methods
    @staticmethod
    def get_tax_rate():
        return 0.15

    # Class Methods
    @classmethod
    def print_company(cls):
        print(cls.company)

e1 = Employee("Dirk", 10000)
e1.print_info()

print(e1.get_tax_rate())
Employee.print_company()