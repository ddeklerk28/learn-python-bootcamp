def is_greater_than_9(x):
    return x > 9

a = [1, 3, 5, 6, 67, 66, 77]

ls = list(filter(is_greater_than_9, a))
print(ls)

ls2 = list(filter(lambda x: x > 9, a))
print(ls2)