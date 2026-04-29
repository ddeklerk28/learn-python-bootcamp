def add(a, b):
    return a + b

c = add(3, 5)
print(c)

# default arguments
def greet(name = "Dirk"):
    return f"Hello, {name}"

print(greet())
print(greet(name="Frikkie"))