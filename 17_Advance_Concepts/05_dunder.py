from doctest import debug


class Employee:
    company = "HP"
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def __str__(self):
        return f"Name: {self.name}, salary: {self.salary}"

    def __repr__(self):
        return f"Employee(name='{self.name}', salary={self.salary})"

    def __len__(self):
        return len(self.name)

e = Employee("Harry", 43566)
print(e.name, e.salary)
print(e)
print(len(e))
print(repr(e))