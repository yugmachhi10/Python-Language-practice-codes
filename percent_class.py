english=float(input("Enter the marks of English(out of 100):- "))
maths=float(input("Enter the marks of maths(out of 100):- "))
marathi=float(input("Enter the marks of marathi(out of 100):- "))
geography=float(input("Enter the marks of Geography(out of 100):- "))
history=float(input("Enter the marks of History(out of 100):- "))


agr=english+maths+marathi+geography+history
percent=agr/5

print("Percentage of student is:- ",percent)

if(percent>=90):
    print ("Student has A grade")
elif(percent>=70):
    print("Student has B grade")
elif(percent>=50):
    print("Student has C grade")    
elif(percent>=35):
    print("Student has D grade")
else:
    print("Student failed in exam")

"""Code by Yug
Output is 
Enter the marks of English(out of 100):- 78
Enter the marks of maths(out of 100):- 87
Enter the marks of marathi(out of 100):- 65
Enter the marks of Geography(out of 100):- 23
Enter the marks of History(out of 100):- 56
Percentage of student is:-  61.8
Student has c grade"""