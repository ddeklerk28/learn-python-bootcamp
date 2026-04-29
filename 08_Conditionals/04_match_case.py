a = int(input("Enter a lucky number: "))

match (a):
    case 1:
        print("You got 1")
    case 2:
        print("You got 2")
    case 3:
        print("You got 3")
    case _:
        print("You got something else")