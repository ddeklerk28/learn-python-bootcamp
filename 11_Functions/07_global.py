def sum(a, b):
    print("Hey I am summing")
    c = a + b
    global z # Please modify global z
    z = 4
    return c

z = 3
print(z)
print(sum(4, 6))
print(z)