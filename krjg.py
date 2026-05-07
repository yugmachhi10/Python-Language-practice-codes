'''Use the os module to get the current working directory 
   list the files in the current directory
   create a new directory called 

import os
print(os.getcwd()) # Get the current working directory
print(os.listdir()) # List the files in the current directory

#os.mkdir('abc') # Create a new directory called 'abc'
print(os.path.abspath('abc')) # Print the absolute path of the new directory'''







"""Use the datetime module to get the current date and time
   compute the difference between two dates

from datetime import datetime, timedelta

now = datetime.now() # Get the current date and time
print(now) # Print the current date and time

d1 = datetime(2026, 1, 1) # Create a date object for January 1, 2026
d2 = datetime(2021, 1, 1) # Create a date object for January 1, 2021
print(d1, d2)
diff = d2 - d1 # Compute the difference between the two dates
print(diff) # Print the difference between the two dates"""







"""Use the statistics module to compute the mean, median, and mode of a list of numbers

#import statistics
from statistics import mean, median, mode 
l = list(map(lambda x: int(x), input().split()))
#l = [int(x) for x in input().split()]
print(l)
print(("Mean:%0.2f"%mean(l))) # Compute the mean of the list of numbers
print(("Median:%0.2f"%median(l))) # Compute the median of the list of numbers
print(("Mode:%d"%mode(l))) # Compute the mode of the list of numbers"""







"""Implement afunction that demonstartes both *args and **kwargs usage

def f(*x,**y):
    for i in x:
        print(i)
    for k,v in y.items():
        print(k,":",v)
f(10,20,"Hello",44.99,Name="John",Roll=100,percentage=77)"""

"""Built a supermarket system
def billing(*prod, **cust_info):
    total = 0
    for p in prod:
        total += p[1]
    print("Customer Name:", cust_info.get("Name"))
    print("Customer ID:", cust_info.get("ID"))
    print("Total Bill: %0.2f"%total)
    billing(50,90,40,20,cust_info={"Name":"John","ID":1001})

print("")"""

























