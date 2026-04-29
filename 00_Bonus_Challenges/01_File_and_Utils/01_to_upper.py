# Write a program that reads a file and creates another file with all words
# converted to uppercase

f = open("sample.txt", "r")

contents = f.read()
f.close()

f = open("upper_case.txt", "w")
f.write(contents.upper())
f.close()