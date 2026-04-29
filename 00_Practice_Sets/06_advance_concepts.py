import time
from functools import reduce


# 1. Decorators

# 1.1 Write a decorator logger that prints "Function is being called" before
# the function runs. Use it to decorate a function say_hello() that prints
# "Hello!" .

def logger(func):
    def decorated_func():
        print("Function is being called")
        func()
    return decorated_func

@logger
def say_hello():
    print("Hello")

say_hello()

# 1.2 Write a decorator timer that calculates how long a function takes to execute.
# Test it with a function that sums numbers from 1 to 1,000,000.
def timer_decorator(func):
    def enhanced_func(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Function took {end_time - start_time} seconds to execute")
        return result
    return enhanced_func

@timer_decorator
def sum_n_digits(n):
    acc = 0
    for i in range(1, n+1):
       acc += i
    return acc

print(sum_n_digits(10000000))

# 2. Getters and Setters

# 2.1 Create a class Employee with a private attribute _salary.
class Employee:
    def __init__(self, salary):
        self._salary = salary

    #   2.1.1 Use @property to define a getter for salary.
    @property
    def salary(self):
        return self._salary

    #  2.1.2 Use @salary.setter to prevent setting negative values (print a warning
    #  instead).
    @salary.setter
    def salary(self, new_salary: int):
        if new_salary < 0:
            print("cannot set a negative value as salary")
        else:
            self._salary = new_salary

    def __repr__(self):
        return f"Employee remuneration: R{self._salary}"

# 2.1.3 Create an object and test by setting positive and negative salaries
e = Employee(12000)
print(e)
e.salary = 13000
print(e)
e.salary = -12

# 3. Static & Class Methods

# 3.1 Create a class MathUtils with:
class MathUtils:
    #   3.1.1 A @staticmethod called add(a, b) that returns a + b .
    @staticmethod
    def add(a, b):
        return a + b

    #   3.1.2 A @classmethod called description(cls) that prints "This is a
    #   utility class for math operations."
    @classmethod
    def description(cls):
        print("This is a utility class for math operations")

# 3.2 Call both methods without creating an object.
print(MathUtils.add(3, 4))
print(MathUtils.description())

# 4. Magic/Dunder Methods

# 4.1 Create a class Book with attributes title and author .
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    # 4.1.1 Implement __str__() so that printing the object displays "Title by
    # Author".
    def __str__(self):
        return f"{self.title} by {self.author}"

    # 4.1.2 implement __len__() so that len(book) returns the length of the title
    def __len__(self):
        return len(self.title)

# 4.2 Create two Book objects and test these methods.
a = Book("Danny the Champion of the World", "Roald Dahl")
b = Book("Atomic Habits", "James Clear")
print(a)
print(len(a))
print(b)
print(len(b))

# 5. Exception Handling and Custom Errors

# 5.2 Create a custom exception NegativeNumberError and raise it when the user
# enters a negative number.
class NegativeNumberError(Exception):
    pass

# 5.1 Write a program that asks the user to enter a number and handles:
# try:
#     val = int(input("Please enter a number: "))
#
#     if val < 0:
#         raise NegativeNumberError("Error: Number cannot be negative")
#     quotient = 44 / val
# # 5.1.1 ValueError if the input is not a number
# except ValueError as e:
#     print("please provide a valid number")
# # 5.1.2 ZeroDivisionError if you try to divide by zero
# except ZeroDivisionError as e:
#     print("you are not allowed to divide by zero")
# except NegativeNumberError as e:
#     print(e)

# 6. map(), filter(), and reduce()

# 6.1 Use map() to convert [1, 2, 3, 4, 5] into their cubes
nums = [1, 2 ,3 ,4, 5]
cubes = map(lambda x: x * x * x, nums)
print(list(cubes))

# 6.2 Use filter() to get only even numbers from [10, 11, 12, 13, 14].
evens = filter(lambda x: x % 2 == 0, nums)
print(list(evens))

# 6.3 Use reduce() from functools to find the product of all elements
# in [1, 2, 3, 4, 5]
product = reduce(lambda a, b: a * b, nums)
print(product)

# 7. Walrus Operator

# 7.1 Use the walrus operator to read input until the user enters "quit" . Print each
# input as it is entered.
while (val := input("Please enter a number: ")) != 'q':
    print(f"val: {val}")

# 7.2 Use the walrus operator in a list comprehension to store lengths of words
# from ["python", "rocks", "ai"] in a list while filtering out words shorter
# than 4 characters.
words = ["python", "rocks", "ai"]
lengths = [n for word in words if (n := len(word)) >= 4]
print(lengths)

# 8. *args and **kwargs

# 8.1 Write a function sum_all(*args) that accepts any number of integers and
# returns their sum.
def sum_all(*args):
    total = 0
    for i in args:
        total += i
    return total

print(sum_all(1, 3, 5, 789))

# 8.2 Write a function print_details(**kwargs) that prints key-value pairs passed
# as arguments, for example:
def print_details(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_details(name="Dirk", age=37, city="Cape Town")

# 9. Bonus Challenges

# 9.1 Combine a decorator with *args and **kwargs support so it can wrap any
# function regardless of its parameters.
def announce_invocation_decorator(base_func):
    def decorated_func(*args, **kwargs):
        print(f"{base_func} will be invoked")
        return base_func(*args, **kwargs)
    return decorated_func

@announce_invocation_decorator
def print_all_args(*args):
    for i in args:
        print(i)

@announce_invocation_decorator
def print_key_value_pairs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_all_args(1, 2, 3, 4, 5, 'q')
print_key_value_pairs(name="Dirk", age=37)

# 9.2 Implement __add__ in a Vector class so that adding two Vector objects
# returns a new Vector with summed components.
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        self.x += other.x
        self.y += other.y
        return self

    def __str__(self):
        return f"({self.x}, {self.y})"


a = Vector(1, 2)
b = Vector(2, 1)
# c = Vector(0, 0)
print(a, b)

c = a + b
print(a, b, c)

# 9.3 Create a small program where invalid user input raises a custom exception,
# logs the error, and continues execution instead of crashing
class NotAWholeNumberError(Exception):
    pass

try:
    user_input = int(input("Enter a whole number: "))

    if user_input < 0:
        raise NotAWholeNumberError("provided value is not of the whole number set {0, 1, 2, 3, 4}")
    result = 100 / user_input
    print(result)
except NotAWholeNumberError as e:
    print(f"Error: {e}")
except Exception as e:
    print(f"Error: {e}")

print("Program continues after handled exception")