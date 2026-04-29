# 1.1 Create a list fruits = ["apple", "banana", "cherry"] .
#  1.1.1 Print the first fruit.
#  1.1.2 Replace "banana" with "orange" .
#  1.1.3 Print the length of the list.
fruits = ["apple", "banana", "cherry"]

print(fruits[0])
fruits[1] = "orange"
print(fruits)
print(len(fruits))

# 1.2 Create a list of numbers from 1 to 10 .
#  1.2.1 Print the first three numbers using slicing.
#  1.2.2 Print the last three numbers using slicing.
ls = [x for x in range(1, 11)]
print(ls)
print(ls[:3])
print(ls[-3:])

# 2.1 Start with numbers = [5, 2, 9, 1, 7] and do the following:
#  2.1.1 Sort the list in ascending order.
#  2.1.2 Append the number 10 to the list.
#  2.1.3 Remove the number 2 from the list.
numbers = [5, 2, 9, 1, 7]
numbers.sort()
print(numbers)
numbers.append(10)
print(numbers)
numbers.remove(2)
print(numbers)

# 2.2 Create a list names = ["Alice", "Bob", "Charlie"] and use the insert()
# method to add "David" at index 1 .
names = ["Alice", "Bob", "Charlie"]
names.insert(1, "David")
print(names)

# 3.1 Create a tuple coordinates = (10, 20) and print both elements
coords = (10, 20)
print(coords[0])
print(coords[1])

# 3.2 Try to modify the tuple by setting coordinates[0] = 50 — note what
# happens.
# coords[0] = 50

# 3.3 Convert the tuple to a list, change its first element to 50 , and convert it back
# to a tuple.
print(coords, type(coords))
coords = list(coords)
print(coords, type(coords))

coords[0] = 50
coords = tuple(coords)
print(coords, type(coords))

# 4.1 Create a set my_set = {1, 2, 3, 3, 4} and print it. (What happens to
# duplicate 3 ?)
my_set = {1, 2, 3, 3, 4}
print(my_set) # the 3 duplicate will be removed

# 4.2 Add 5 to the set, remove 2 , and check if 4 is in the set.
my_set.add(5)
print(my_set)
my_set.remove(2)
print(my_set)

# 4.3 Create two sets, a and b. Find their:
#   4.3.1 Union
#   4.3.2 Intersection
#   4.3.3 Difference (a - b)
a = {1, 2, 3}
b = {3, 4, 5}
print(a.union(b))
print(a.intersection(b))
print(a.difference(b))

# 5.1 Create a dictionary student = {"name": "John", "age": 20, "grade": "A"} and:
#   5.1.1 Print the value of "name" .
#   5.1.2 Change "grade" to "A+" .
#   5.1.3 Add a new key "city" with value "Delhi" .
student = {"name": "John", "age": 20, "grade": "A"}
print(student)
print(student["name"])
student["grade"] = "A+"
print(student)
student["city"] = "Delhi"
print(student)

# 5.2 Create a dictionary of three friends and their phone numbers. Use:
#   5.2.1 keys() to get all names
#   5.2.2 values() to get all numbers
#   5.2.3 items() to loop over key-value pairs and print them
friends = {
    "Dirk": 0,
    "Carli": 1,
    "Dawie": 2
}

print(friends.keys())
print(friends.values())
print(friends.items())

for key, value in friends.items():
    print(key, value)

# 6.1 Write a program that takes a list of numbers and removes all duplicates using
# a set.
def remove_duplicates(_ls):
    temp = set(_ls)
    return list(temp)

dups_list = [1, 2, 2, 3, 4, 4, 5]
print(dups_list)
dups_list = remove_duplicates(dups_list)
print(dups_list)

# 6.2 Given a dictionary of products and their prices, find the product with the
# highest price.
products = {"apple": 4.0, "cheese": 10, "milk": 5 }

def find_highest_price(_products):
    if isinstance(_products, dict):
        highest_product, highest_price = next(iter(_products.items()))
        for key, value in _products.items():
            print(key, value)
            if value > highest_price:
                highest_price = value
                highest_product = key

        print(f"Most expensive product is {highest_product} @ R{highest_price}")

find_highest_price(products)

# 6.3 Write a program that merges two dictionaries into one.
second_products_list = { "beef": 15, "chicken": 11, "eggs": 8 }

def merge_dictionaries(dict1, dict2):
    if isinstance(dict1, dict) and isinstance(dict2, dict):
        for key, value in dict2.items():
            dict1[key] = value

print(products)
print(second_products_list)
merge_dictionaries(products, second_products_list)
print(products)