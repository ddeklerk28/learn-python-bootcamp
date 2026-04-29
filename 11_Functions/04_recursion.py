def fib(n):
    if n == 1 or n == 0:
        print(n)
        return n
    print(f"fib({n - 2}) + fib({n - 1})")
    return fib(n - 2) + fib(n - 1)

print(fib(5))
# print(fib(14))