# name = "Dirk" # Strings are immutable
#
# # name[0] = "R" # Illegal
#
# length = len(name)
# print('name length:', length)
#
# s = "hello, World!"
# print(s)
# print(s.upper())
# print(s.lower())
# print(s.capitalize())
# print(s.title())
#
# spaced_text = " Hello, World! "
# print(spaced_text.strip()) # removes leading and trailing whitespace
# print(spaced_text.lstrip()) # removes leading whitespace
# print(spaced_text.rstrip()) # removes trailing whitespace
#
# text = "Python is fun"
# print(text.find("is"))
# print(text.replace("fun", "awesome"))

# text = "Apples,Bananas,Pineapples"
# ls = text.split(",")
# print(ls)
# print(",".join(ls))
# print(", ".join(ls))
# print("+".join(ls))

alpha_text = "Python"
print(alpha_text.isalpha())
digit_text = "123"
print(digit_text.isdigit())
alpha_num_text = "python123"
print(alpha_num_text.isalnum())
space_text = " "
print(space_text.isspace())

print(alpha_num_text.isalpha())