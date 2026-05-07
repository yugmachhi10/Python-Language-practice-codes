#create a program that takes list as a input and returns largest and samllest element in the list using function

lst = [3, 5, 1, 8, 2]
def max_min(lst):
    max_num = lst[0]
    min_num = lst[0]
    for num in lst:
        if num > max_num:
            max_num = num
        elif num < min_num:
            min_num = num
    return max_num, min_num
largest, smallest = max_min(lst)
print("Largest element in the list is:", largest)
print("Smallest element in the list is:", smallest)

        