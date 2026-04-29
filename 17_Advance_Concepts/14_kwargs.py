def marks(**kwargs):
    for item in kwargs.keys():
        print(kwargs[item])

marks(dirk=100, carli=99)

def print_args_kwargs(*args, **kwargs):
    print(args)
    print(kwargs)

