# check = True
# while check:
#     try:
#         a = int(input("Enter number 1: "))
#         b = int(input("Enter number 2: "))
#
#         if a == 0 and b == 0:
#             check = False
#         print(f"The quotient is {a / b}")
#
#     except ValueError:
#         print("Please don't perform bad typecasts")
#
#     except ZeroDivisionError:
#         print("Hey don't divide by zero")
#
#     except Exception as e:
#         print("Unknown error occurred!", e)

check = True
while check:
    a = int(input("Enter number 1: "))
    b = int(input("Enter number 2: "))

    if a == 0:
        check = False

    if b == 0:
        raise ValueError("Division by zero is an illegal operation")

    print(f"The quotient is {a / b}")
