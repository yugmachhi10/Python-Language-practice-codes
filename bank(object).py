'''Create a class of bankaccount 
initialize with default balance 
and show operation on withdraw and deposit.
display account details'''


class BankAccount:
    def input_info(self,account_number,balance,owner_number):
        self.account_number = account_number
        self.owner_number = owner_number
        self.balance = balance


    def deposit(self,amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self,amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")


    def print_info(self):
        print(f"Account Number: {self.account_number}")
        print(f"Balance: {self.balance}")   
        print(f"Owner Number: {self.owner_number}")

account = BankAccount()
account.input_info("123456789", 1000, "987654321")
account.print_info()
account.deposit(500)
account.withdraw(200)
account.print_info()


'''output:
Code by Yug Machhi
Roll_No:-25FC155
DIV:-A
Batch:F(3)
Account Number: 123456789
Balance: 1000
Owner Number: 987654321
Deposited 500. New balance: 1500
Withdrew 200. New balance: 1300
Account Number: 123456789
Balance: 1300
Owner Number: 987654321'''
