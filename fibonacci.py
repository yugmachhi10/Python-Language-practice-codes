#Program to display Fibonacci series up to n terms.
n=int(input("Enter the number of terms in fibonacci series: "))
a=0
b=1
i=0

while i<n:
    print(a)
    c=a+b
    a=b
    b=c
    i+=1

"""code by Yug
Batch (F3)
Roll no. 25FC155
Output is :-
Enter the number of terms in fibonacci series: 10
0
1
1
2
3
5
8
13
21
34"""