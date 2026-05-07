"""def add (a,b):
    return a + b
result = add(5, 3)
print("The sum is:", result)"""


"""def greet(name):
    return "Hello, " + name + "!"
greeting = greet("Alice")
print(greeting)"""


"""def factorial(n):
    if n == 0 and n == 1:
        return 1
    else:
        return n * factorial(n - 1)"""


"""def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
number = int(input("Enter a number: "))
if is_even(number):
    print(number, "is even.")
else:
    print(number, "is odd.")"""


"""def prime_check(num):
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number.")
            break
    else:
        print(num, "is a prime number.")

number = int(input("Enter a number: "))
prime_check(number)"""


"""def palindrome_check(string):
    if string == string[::-1]:
        print(string, "is a palindrome.")
    else:
        print(string, "is not a palindrome.")

word = input("Enter a word: ")
palindrome_check(word)"""


#use a lamda ( function without name)function to calculate the square of a number
square = lambda x: x ** 2
number = int(input("Enter a number :- "))
print("The square of", number, "is:", square(number))

"""add = lambda x,y:x+y
x=int(input("Enter a number :-"))
y=int(input("Enter a number:- "))
print("The addition is ",add(x,y))"""

"""write a program to filter a even number form a list using filter and filter function """

"""Code by Yug
Roll No 25FC155
Batch:-F3
div:-A
Enter a number :- 5
The square of 5 is: 25"""