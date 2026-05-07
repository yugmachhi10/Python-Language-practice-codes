"""write a program to filter a even number form a list using filter and lambda function """

l = [1,2,3,4,5,6,7,8,9,10]
even = list(filter(lambda x: x%2==0, l))
print(list(even))

def is_even(num):
    if num % 2 == 0:
        return True
    else:
        return False
u=list(filter(is_even, l))
print(list(u))