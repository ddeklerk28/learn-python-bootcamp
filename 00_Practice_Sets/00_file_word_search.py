import argparse

# Extract file and keyword from arguments
parser = argparse.ArgumentParser("Simple word occurrence counter")

parser.add_argument("file", type=str, help="The file to be searched for the given keyword")
parser.add_argument("keyword", type=str, help="The keyword to be searched for in the file")

args = parser.parse_args()
file = args.file
keyword = args.keyword

# Read file contents
f = open(file, "r")
counter = 0
for line in f.readlines():
    for word in line.split():
        if keyword.lower() == word.lower():
            counter += 1

print(f"\"{keyword}\" occurred {counter} times")
# Tokenize file contents

# Count occurrences of keyword in contents