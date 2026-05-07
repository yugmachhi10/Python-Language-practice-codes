a=int(input("Enter the start value: "))
b=int(input("Eneter the end value: "))
flag=1
int=0

for i in range(a,b+1):
    for j in range(2,i):
        if(i%j==0):
            flag=0
            break
    if flag ==1:
        
        int += 1

    flag=1
print(int)


        