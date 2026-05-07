"""
EXPERIMENT A: Implementation of List Operations in Python

Operations Performed:
Creation of list
Adding elements using append() and insert()
Removing elements using remove(), pop(), and del
Modifying list elements using indexing
Sorting the list in ascending and descending order
Finding maximum, minimum, and sum of elements
Removing duplicate elements from the list
Extracting sub-lists using slicing
"""
# 1. Creation of list

my_list = [5, 3, 8, 1, 2]
print("Original List:", my_list)

# 2. Adding elements using append() and insert()
my_list.append(10)
print("After appending 10:", my_list)

my_list.insert(2, 7)
print("After inserting 7 at index 2:", my_list)

# 3. Removing elements using remove(), pop(), and del
my_list.remove(3)
print("After removing 3:", my_list)

popped_element = my_list.pop(4)
print("After popping element at index 4 (value {}):".format(popped_element), my_list)

del my_list[1]
print("After deleting element at index 1:", my_list)

# 4. Modifying list elements using indexing
my_list[0] = 9
print("After modifying element at index 0 to 9:", my_list)

# 5. Sorting the list in ascending and descending order
my_list.sort()
print("Sorted List (Ascending):", my_list)
my_list.sort(reverse=True)
print("Sorted List (Descending):", my_list)

# 6. Finding maximum, minimum, and sum of elements
max_value = max(my_list)
min_value = min(my_list)
sum_value = sum(my_list)
print("Maximum value:", max_value)
print("Minimum value:", min_value)
print("Sum of elements:", sum_value)

# 7. Removing duplicate elements from the list
my_list_with_duplicates = [1, 2, 3, 4, 2, 5, 1]
unique_list = list(set(my_list_with_duplicates))
print("List with duplicates:", my_list_with_duplicates)
print("List after removing duplicates:", unique_list)

# 8. Extracting sub-lists using slicing
sub_list = my_list[1:4]
print("Extracted sub-list (index 1 to 3):", sub_list)

"""Code By Yug
Div:- A
BatchF(3)
Original List: [5, 3, 8, 1, 2]
After appending 10: [5, 3, 8, 1, 2, 10]
After inserting 7 at index 2: [5, 3, 7, 8, 1, 2, 10]
After removing 3: [5, 7, 8, 1, 2, 10]
After popping element at index 4 (value 2): [5, 7, 8, 1, 10]
After deleting element at index 1: [5, 8, 1, 10]
After modifying element at index 0 to 9: [9, 8, 1, 10]
Sorted List (Ascending): [1, 8, 9, 10]
Sorted List (Descending): [10, 9, 8, 1]
Maximum value: 10
Minimum value: 1
Sum of elements: 28
List with duplicates: [1, 2, 3, 4, 2, 5, 1]
List after removing duplicates: [1, 2, 3, 4, 5]
Extracted sub-list (index 1 to 3): [9, 8, 1]"""