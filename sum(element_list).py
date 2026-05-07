from functools import reduce

numbers = [12, 34, 56, 78, 90]

result = reduce(lambda x, y: x + y, numbers)

print("Sum of elements:", result)

"""Code by Yug
Roll No 25FC155
Batch:-F3
div:-A
Output:
Sum of elements: 270"""