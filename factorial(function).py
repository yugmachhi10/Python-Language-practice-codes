def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
    
number = int(input("Enter a number: "))
print("The factorial of",number, "is:",factorial(number))
    
"""Code by Yug 
Roll No 25FC155
Batch:-F3
div:-A
Enter a number: 7
The factorial of 7 is: 5040"""