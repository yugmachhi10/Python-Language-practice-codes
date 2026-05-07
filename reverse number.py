#Write a program using a while loop to reverse a given number.
num=int(input("Enter a number: "))
rev=0
while num>0:
    digit=num%10
    rev=rev*10+digit
    num=num//10
print("The reverse number is:",rev)

"""code by Yug
Batch (F3)
Roll no. 25FC155
Output is :-
Enter a number: 12345
The reverse number is: 54321
"""