# 1.1 Create a string variable name with your full name. Print:
# The first character
# The last character
# The length of the string

name = "Dirk de Klerk"
print(name[0])
print(name[-1])
print(len(name))

# 2.2 Concatenate two strings: "Hello" and "World" with a space in between.
str1 = "Hello"
str2 = "World"

print(str1, str2)
print(str1 + " " + str2)

# 2.1 Given text = "Python Programming" , do the following:
# 1.Print the first 6 characters
# 2.Print the last 6 characters
# 3.Print every second character from the string
text = "Python Programming"
print(text[:6])
print(text[-6:])
print(text[::2])

# Reverse the string text using slicing.
print(text[::-1])

# 3.1 Take the string " i love python programming " and:
# 1.Remove extra spaces from both ends
# 2.Convert it to title case
# 3.Count how many times "o" appears
str = " i love python programming "
print(str.strip())
print(str.title())
print(str.count("o"))

# 3.2 Check if the string "123abc" is alphanumeric.
alpha_num = "123abc"
print(alpha_num.isalnum())

# 4.1 Using format() , create a sentence:
# "My name is John and I am 25 years old."
# by passing "John" and 25 as variables.
name = "John"
age = 25
print("My name is {} and I am {} years old".format(name, age))
# 4.2 Do the same using f-strings
print(f"My name is {name} and I am {age} years old")

# 5.1 Given sentence = "Coding in Python is fun" , replace "fun" with
# "awesome" and print it.
sentence = "Coding in Python is fun"
print(sentence.replace("fun", "awesome"))
print(sentence.find("Python"))
print(sentence.upper())

# 6.1 Write a program that counts how many vowels are in a given string.
vowel_str = "The quick brown fox jumps over the lazy dog"
vowels = ["a", "e", "i", "o", "u"]
counter = 0
# for v in vowels:
#     counter += vowel_str.count(v)

for c in vowel_str:
    if c in vowels:
        counter += 1

print(f"There are {counter} vowels in the string")

# 6.2 Take a user input string and check if it is a palindrome (same forwards and
# backwards).
user_input = input("Please enter a string to test: ")
rev_user_inpt = user_input[::-1]
if user_input.lower() == rev_user_inpt.lower():
    print(f"{user_input} is a palindrome!")
else:
    print(f"{user_input} is not a palindrome!")