a = 4
b = 2
c = 1

average = (a + b + c) / 3
print(average)

def average(a, b, c):
    return (a + b + c) / 3

def printAverage(a, b, c, mu):
    print(f"mu of {a}, {b}, and {c} is {mu}")

def calculateAndPrintMu(a, b, c):
    mu = average(a, b, c)
    printAverage(a, b, c, mu)

calculateAndPrintMu(4, 2, 1)