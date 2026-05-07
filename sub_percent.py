english=float(input("Enter the marks of English(out of 100):- "))
maths=float(input("Enter the marks of maths(out of 100):- "))
marathi=float(input("Enter the marks of marathi(out of 100):- "))
geography=float(input("Enter the marks of Geography(out of 100):- "))
history=float(input("Enter the marks of History(out of 100):- "))

agr=english+maths+marathi+geography+history
percent=agr/5

print(f"The Total marks are:- {agr} \nThe percent are:- {percent}")
"""Code by Yug
Output is 
Enter the marks of English(out of 100):- 100
Enter the marks of maths(out of 100):- 98
Enter the marks of marathi(out of 100):- 89
Enter the marks of Geography(out of 100):- 90
Enter the marks of History(out of 100):- 87
The Total marks are:- 464.0 
The percent are:- 92.8"""