from functools import reduce


def add(*args):
    print(args)
    return reduce(lambda a, b: a + b, args)

print(add(3, 5, 45, 200, 100))