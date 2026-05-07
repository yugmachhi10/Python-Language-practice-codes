selling_price=float(input("Enter the Selling Price:- "))
cost_price=float(input("Enter the Cost price:- "))

"""if(cost_price>selling_price):
    print("Loss=",cost_price-selling_price)
else:
    print("Profit=",selling_price-cost_price)"""

c=cost_price-selling_price
d= selling_price-cost_price

if(cost_price>selling_price):
    print(f"Loss is of {c} rupees")
else:
    print(f"Profit is of {d} rupees ",)

"""Code by Yug
Output is 
Enter the Selling Price:- 540
Enter the Cost price:- 600
Loss is of 60.0 rupees"""