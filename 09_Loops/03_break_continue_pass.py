# fizz buzz using continue statement
for i in range(1, 11):
    if i % 2 == 0:
        print("Even")
    else:
        print("Odd")


for i in range(5):
    if i == 3:
        break
    print(i)

for i in range(5):
    if i == 3:
        continue
    print(i)

# pass statement can be used as a no-op in python
i = 3

if i == 12:
    pass
