# Create a tuple with different types of data
my_tuple = (1, "Hello", 3.14, True)
print("Original Tuple:", my_tuple)

# Access elements by their position (index)
print("Element at index 1 (positive indexing):", my_tuple[1])
print("Element at index -1 (negative indexing):", my_tuple[-1])

# Find the position of an element
index_of_hello = my_tuple.index("Hello")
print("Index of 'Hello':", index_of_hello)

# Count how many times an element appears
count_of_true = my_tuple.count(True)
print("Count of True in the tuple:", count_of_true)

# Try to change a tuple (this will show an error - tuples cannot be changed)
try:
    my_tuple[0] = 10
except TypeError as e:
    print("Error: Cannot modify a tuple -", e)

# To change a tuple, convert it to a list, make changes, then convert back
temp_list = list(my_tuple)
temp_list[0] = 10
modified_tuple = tuple(temp_list)
print("Modified Tuple:", modified_tuple)

"""Code By Yug
Div:- A
Batch:-F(3)
Original Tuple: (1, 'Hello', 3.14, True)
Element at index 1 (positive indexing): Hello
Element at index -1 (negative indexing): True
Index of 'Hello': 1
Count of True in the tuple: 2
Error: Cannot modify a tuple - 'tuple' object does not support item assignment
Modified Tuple: (10, 'Hello', 3.14, True)"""