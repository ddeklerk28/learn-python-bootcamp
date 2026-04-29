# String formatting

str_template = "Dear {}, You are awesome. Take this ${} bag"
dirk = "Dirk"
dirk_value = "10,000"

dirk_string = str_template.format(dirk, dirk_value)
print(dirk_string)

# f Strings
print(f"{dirk} you are awesome take this ${dirk_value} bag")