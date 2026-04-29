# Write to a file called "John Doe.txt"
# It should contain data about John Doe

f = open("John Doe.txt", "w")

string = '''
John Doe is the name used for unidentified male victims in forensics.
I am not sure where this nomenclature comes from
'''

f.write(string)
f.close()