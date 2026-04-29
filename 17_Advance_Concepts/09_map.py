numbers = [1, 23, 5, 55, 6, 4]

def square(x):
    return x * x

new = list(map(square, numbers))
print(new)