balance=5000
b=float(input("Enter the amount to be withdrawn:- "))
print(f"Your current balance is {balance} rupees")
if(b>balance):
    print("Insufficient Balance")
else:
    balance=balance-b
    print(f"You have withdrawn {b} rupees \nyour remaining balance is {balance } rupees")

"""Code by Yug
Output for insufficient balance is:-
Enter the amount to be withdrawn:- 34000
Insufficient Balance
 
Output for withdrawn amount is:-
Your current balance is 5000 rupees
You have withdrawn 578.6 rupees
your remaining balance is 4421.4 rupees"""