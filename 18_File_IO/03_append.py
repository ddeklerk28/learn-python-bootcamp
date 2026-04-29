# Append to an existing file called "John Doe.tx"

f = open("John Doe.txt", "a")

string = '''
The female equivalent is called a Jane Doe.
'''

f.write(string)

f.close()