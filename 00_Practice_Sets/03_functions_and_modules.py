# 1.1 Write a function greet() that prints "Hello, Python Learner!" when
# called.
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
import my_modules.my_utils

def greet():
    print("Hello, Python Learner!")

greet()

# 1.2 Write a function square(num) that returns the square of a given number. Test
# it with different numbers.

def square(num):
    return num * num

print(square(2))

# 2.1 Write a function full_name(first, last) that takes first name and last name
# as parameters and returns a single string in the format "First Last" .

def full_name(first, last):
    return f"{first} {last}"

print(full_name("Dirk", "de Klerk"))

# 2.2 Write a function calculate_area(length, width=10) that returns the area of
# a rectangle. Test it by calling the function with:
# Both length and width
# Only length (use default width)

def calculate_area(length, width=10):
    return length * width

print(calculate_area(5, 3))

# 3.1 Write a lambda function that adds two numbers and test it.
add = lambda x, y: x + y

print(add(1, 2))

# 3.2 Create a list [1, 2, 3, 4, 5] and use map() with a lambda function to get
# their squares.
values = [1, 2, 3, 4, 5]
square = lambda x: x * x

squared = list(map(square, values))

print(squared)

# 4.1 Write a recursive function factorial(n) that returns the factorial of a
# number.
def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(3))

# 4.2 Write a recursive function sum_of_digits(n) that returns the sum of all digits
# of a given number.
def sum_all_digits(n):
    if n == 1:
        return 1
    return n + sum_all_digits(n - 1)

print(sum_all_digits(10))

# 5.1 Import the math module and use it to:
#   5.1.1 Find the square root of 144
#   5.1.2 Calculate sin(90°) (hint: use math.radians() )
import math
print(math.sqrt(144))
print(math.sin(math.radians(90)))

# 5.2 Install and import the requests module (if available) and use it to fetch data
# from "https://api.github.com".
import requests
# print(requests.api.get('https://api.github.com').status_code)

# 6.1 Write a function increment() that has a local variable counter initialized to
# 0 and increments it by 1 each time it is called. Observe whether the value
# persists across function calls.
def increment():
    counter = 0
    counter += 1
    print(counter)

increment()
increment()
increment()

# 6.2 Write a function multiply(a, b) that has a proper docstring explaining what
# it does. Then use help(multiply) to display the docstring.
def multiply(a, b):
    '''Returns the product of two numbers

    Parameters:
        a (int): The first operand
        b (int): The second operand

    Returns:
        int: The product of a and b
    '''
    return a * b

# 7.1 Write a recursive function fibonacci(n) that prints the first n Fibonacci
# numbers.
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def print_fib(n):
    for i in range(n):
        print(fibonacci(i), end=", ")

print_fib(5)

# 7.2 Write a function safe_divide(a, b) that returns the result of a / b , but
# returns "Cannot divide by zero" if b is 0 .
def safe_divide(a, b):
    if b == 0:
        return "Division by zero is not defined"
    return a / b

print(safe_divide(1, 2))
print(safe_divide(1, 0))

# 7.3 Create a small module my_utils.py with a function is_even(n) that returns
# True if n is even. Import and use it in another Python file.

print(my_modules.my_utils.is_even(2))
print(my_modules.my_utils.is_even(1))