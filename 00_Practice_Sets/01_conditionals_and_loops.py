# # 1.1 Write a program that takes a number as input and checks if it is positive, negative, or zero.
# num = int(input("Enter a number: "))
# if num > 0:
#     print(num, "is a positive number")
# elif num < 0:
#     print(num, "is a negative number")
# else:
#     print(num, "is zero")
#
# # 1.2 Create a program that checks if a person is eligible to vote (age >= 18).
# age =  int(input("Enter your age:"))
#
# if age >= 18:
#     print("You may register to vote")
# else:
#     print("You may not vote yet")
#
# # 1.3 Write a program that takes a number from the user and prints “Even” if it is
# # even, otherwise “Odd”.
# num = int(input("Enter a number"))
# if num % 2 == 0:
#     print("the number is even")
# else:
#     print("the number is odd")
#
# # 2.1 Ask the user to enter a day number (1–7) and print the corresponding day of
# # the week using match case .
# day_number = int(input("Enter a number between 1 - 7 inclusive:"))
# match day_number:
#     case 1:
#         print("Monday")
#     case 2:
#         print("Tuesday")
#     case 3:
#         print("Wednesday")
#     case 4:
#         print("Thursday")
#     case 5:
#         print("Friday")
#     case 6:
#         print("Saturday")
#     case 7:
#         print("Sunday")
#     case _:
#         print("Not a valid day Number")
#
# 2.2 Write a program using match case that simulates a simple calculator
# operand1 = int(input("please enter a number: "))
# operand2 = int(input("please enter another number: "))
# operator = input("please enter a opesration (+, -, *, /): ")
#
# answer = None
# match operator:
#     case "+":
#         answer = operand1 + operand2
#     case "-":
#         answer = operand1 - operand2
#     case "*":
#         answer = operand1 * operand2
#     case "/":
#         answer = operand1 / operand2
#     case _:
#         print("not a valid operation")
#
# if answer is not None:
#     print(operand1, operator, operand2, "=", answer)
#
# # 3.1 Print numbers from 1 to 10 using a for loop
# for i in range(1, 11):
#     print(i)
#
# print()
# # 3.2 Print the multiplication table of a number (entered by user).
# multiplier = int(input("Please enter a number: "))
#
# for i in range(1, 11):
#     print(multiplier, "*", i, "=", multiplier * i)
#
# print()
# # 3.3 Calculate the sum of all numbers from 1 to 100 using a for loop.
# total = 0
# for i in range(1, 101):
#     total += i
#
# print("the sum of 1 to 100 is:", total)
#
# # 3.4 Print the following pattern using a for loop:
# # *
# # **
# # ***
# # ****
# for i in range(4):
#     print((i + 1) * "*")
#
# # 4.1 Print numbers from 1 to 10 using a while loop.
# i = 0
# while i < 10:
#     i += 1
#     print(i)
#
# print()
# # 4.2 Write a program that keeps asking the user to enter a password until they
# # enter the correct one.
# password = "123"
# attempt = input("Please enter the password: ")
# while password != attempt:
#     attempt = input("Incorrect, please try again: ")
#
# print("Welcome back user!")
#
# # 4.3 Use a while loop to reverse a given number (e.g., 123 → 321)
# num = input("Enter a number to reverse: ")
# # TODO: come back to this one
#
# # 5.1 Use a for loop to print numbers from 1 to 10, but stop the loop if the
# # number is 7 (use break ).
# for i in range(1, 11):
#     if i == 7:
#         break
#     print(i)
#
# # 5.2 Print numbers from 1 to 10, skipping the number 5 (use continue ).
# for i in range (1, 11):
#     if i == 5:
#         continue
#     print(i)
#
# # 5.3 Write a loop that goes through numbers 1 to 5, but does nothing for number
# # 3 (use pass ).
# for i in range(1, 6):
#     if i == 3:
#         pass
#     print(i)