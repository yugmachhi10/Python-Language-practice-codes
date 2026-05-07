
import statistics 
l = list(map(lambda x: int(x), input().split()))
#l = [int(x) for x in input().split()]
print(l)
print(("Mean:%0.2f"%statistics.mean(l))) # Compute the mean of the list of numbers
print(("Median:%0.2f"%statistics.median(l))) # Compute the median of the list of numbers
print(("Mode:%d"%statistics.mode(l))) # Compute the mode of the list of numbers

"""Code by Yug
Roll No 25FC155
Batch:-F3
div:-A
Input:1 2 3 4 5 6 7 8 9 10
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
Mean:5.50
Median:5.50
Mode:1"""