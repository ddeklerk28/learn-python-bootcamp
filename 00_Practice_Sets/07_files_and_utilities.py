# 1. File I/O Basics

# 1.1 Create a text file notes.txt using Python and write "Learning Python is
# fun!" into it.
f = open("notes.txt", "w")

f.write("Learning Python is fun!")

f.close()

# 1.2 Open notes.txt , read its content, and print it to the console
f = open("notes.txt", "r")

line = f.read()
print(f"File contents: {line}")
f.close()

# 2. Read, Write, and Append Files

# 2.1 Write a program that writes three lines of text to a file tasks.txt.
f = open("tasks.txt", "w")

text = '''This is the first sentence
This is the second sentence
This is the third sentence'''

f.write(text)
f.close()

# 2.2 Open tasks.txt in append mode and add a new line "Task Completed!".
f = open("tasks.txt", "a")

f.write("\nTask Completed!")
f.close()

# 2.3 Read the file and print all lines as a list using readlines().
f = open("tasks.txt", "r")

lines = f.readlines()
f.close()

print(lines)

# 3. OS Shutil Modules

# 3.1 Use the os module to:
import os

#   3.1.1 Print the current working directory
print(os.getcwd())

#   3.1.2 List all files and folders in the current directory
print(os.listdir())

#   3.1.3 Create a new folder my_folder
if "my_folder" in os.listdir():
    pass
else:
    os.mkdir("my_folder")

# 3.2 Use the shutil module to:
import shutil

#   3.2.1 Copy a file from one folder to another
shutil.copy("notes.txt", "./my_folder")
#   3.2.2 Move a file to a new folder
shutil.move("tasks.txt", "./my_folder")
#   3.2.3 Delete a file (careful: irreversible!)
os.remove("./my_folder/tasks.txt")