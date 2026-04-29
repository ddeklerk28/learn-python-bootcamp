# Create a list containing multiplication table of 5

a = 5
table = []
for i in range(1, 11):
    table.append(5*i)

print(table)

# above example in comprehension mode
comp_table = [5 * i for i in range(1, 11)]

print(comp_table)

def alter_element(n):
    return n * 6

comp_table2 = [alter_element(i) for i in range(1, 11)]
print(comp_table2)