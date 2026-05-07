"""
Set operations: union, intersection, difference, symmetric difference.
Check subset and superset relationships.
Remove duplicates from a list using a set.
Find common elements between two lists using sets.
"""

# Create two sets of integers
set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

print("Set 1:", set1)
print("Set 2:", set2)

# Union - combine all elements from both sets
union_set = set1.union(set2)
print("Union (all elements):", union_set)

# Intersection - find common elements
intersection_set = set1.intersection(set2)
print("Intersection (common elements):", intersection_set)

# Difference - elements in set1 but not in set2
difference_set = set1.difference(set2)
print("Difference (in set1 only):", difference_set)

# Symmetric difference - elements in either set but not in both
symmetric_difference_set = set1.symmetric_difference(set2)
print("Symmetric difference (not in both):", symmetric_difference_set)

# Check if set1 is a subset of set2
is_subset = set1.issubset(set2)
print("Is set1 a subset of set2?", is_subset)

# Check if set1 is a superset of set2
is_superset = set1.issuperset(set2)
print("Is set1 a superset of set2?", is_superset)

# REMOVE DUPLICATES FROM A LIST USING SET
print("\n--- Removing Duplicates from a List ---")

# List with duplicate elements
list_with_duplicates = [1, 2, 2, 3, 4, 4, 5]
print("Original list with duplicates:", list_with_duplicates)

# Convert list to set to remove duplicates
unique_set = set(list_with_duplicates)
print("Set with unique elements:", unique_set)

# Convert back to list if needed
unique_list = list(unique_set)
print("List with unique elements:", unique_list)

# Simpler way - directly convert list to set
simple_removal = list(set(list_with_duplicates))
print("Unique elements (simple way):", simple_removal)

# Find common elements between two lists
print("\n--- Finding Common Elements ---")
list1 = [1, 2, 3, 4, 5]
list2 = [4, 5, 6, 7, 8]
common_elements = set(list1).intersection(set(list2))
print("Common elements between list1 and list2:", common_elements)

"""Code By Yug
Div:- A
Batch:-F(3)
Set 1: {1, 2, 3, 4, 5}
Set 2: {4, 5, 6, 7, 8}
Union (all elements): {1, 2, 3, 4, 5, 6, 7, 8}
Intersection (common elements): {4, 5}
Difference (in set1 only): {1, 2, 3}
Symmetric difference (not in both): {1, 2, 3, 6, 7, 8}
Is set1 a subset of set2? False
Is set1 a superset of set2? False

--- Removing Duplicates from a List ---
Original list with duplicates: [1, 2, 2, 3, 4, 4, 5]
Set with unique elements: {1, 2, 3, 4, 5}
List with unique elements: [1, 2, 3, 4, 5]
Unique elements (simple way): [1, 2, 3, 4, 5]

--- Finding Common Elements ---
Common elements between list1 and list2: {4, 5}"""