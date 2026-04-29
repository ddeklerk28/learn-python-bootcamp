
def repeat(n):
    def decorator(func):
        def wrapper():
            for i in range(n):
                func()
        return wrapper
    return decorator

def print_hello():
    print("Hello")

_decorator = repeat(3)
_print_hello = _decorator(print_hello)
_print_hello()