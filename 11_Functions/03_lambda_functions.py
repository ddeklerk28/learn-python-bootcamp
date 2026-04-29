square = lambda x: x*x
print(square(2))

sum = lambda x, y: x + y
print(sum(1, 2))

numbers = [1, 2, 3, 4]
squares = list(map(square, numbers))

print(squares)