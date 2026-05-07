"""
EXPERIMENT D: Implementation of Dictionary Operations in Python

Operations Performed:
Dictionary creation, accessing values using keys, adding key-value pairs, updating existing values, removing elements using pop() and del, clearing dictionary, and displaying keys(), values(), and items().
"""
# Create a dictionary to store student details
student = {
    "Name": "Anaya",
    "Rollno": 23,
    "Marks": 85.5
}
# Add a new key-value pair
student["DOB"] = "01/01/2000"

# Update an existing key-value pair
student["Marks"] = 90.0

# Delete a key-value pair
del student["Rollno"]

# Iterate through keys, values, and items
print("Keys:")
for key in student.keys():
    print(key)
print("\nValues:")
for value in student.values():
    print(value)
print("\nItems:")
for key, value in student.items():
    print(f"{key}: {value}")    

# Count the frequency of each character in a given string using a dictionary
input_string = "hello world"
char_frequency = {}
for char in input_string:
    if char in char_frequency:
        char_frequency[char] += 1
    else:
        char_frequency[char] = 1
print("\nCharacter Frequency:")
for char, frequency in char_frequency.items():
    print(f"{char}: {frequency}")

"""Code By Yug
Div:- A
Batch:-F(3)
Keys:
Name
Marks
DOB

Values:
Anaya
90.0
01/01/2000

Items:
Name: Anaya
Marks: 90.0
DOB: 01/01/2000

Character Frequency:
h: 1
e: 1
l: 3
o: 2
 : 1
w: 1
r: 1
d: 1"""






