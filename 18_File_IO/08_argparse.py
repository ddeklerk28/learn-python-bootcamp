import argparse

parser = argparse.ArgumentParser(description="Simple Calculator")

parser.add_argument("num1", type=float, help="First operand")
parser.add_argument("num2", type=float, help="Second operand")
parser.add_argument("operator", choices=["add", "sub", "mul", "div"],
                    help="Operation to perform")

args = parser.parse_args()
num1 = args.num1
num2 = args.num2

match args.operator:
    case "add":
        result = num1 + num2
    case "sub":
        result = num1 - num2
    case "mul":
        result = num1 * num2
    case "div":
        result = num1 / num2
    case _:
        result = ""

print(f"The result is {result}")

