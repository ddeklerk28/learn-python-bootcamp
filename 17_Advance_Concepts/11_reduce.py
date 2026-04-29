from functools import reduce

a = [1, 2, 3, 4, 6]

def add(a, b):
    print(f"left op: {a}, right op: {b}")
    return a + b

c = reduce(add, a)
print(c)