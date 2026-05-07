import sys
#Title Define a class Student with attributes: name, roll_number, and marks.
class student:
    def input_info(self):
        self.name = input("Enter name: ")
        self.marks = float(input("Enter marks: "))
        self.roll_number = int(input("Enter roll number: "))
    def print_info(self):
        print("Name:",self.name)
        print("Marks:",self.marks)
        print("Roll Number:",self.roll_number)


s1 = student()
s1.input_info()


s2 = student()
s2.input_info()


s1.print_info()
s2.print_info()



'''Output:-
Code by Yug
Roll_No:-25FC155
DIV:-A
Batch:F(3)
Enter name: priyesh 
Enter marks: 78
Enter roll number: 51
Enter name: arnav
Enter marks: 89
Enter roll number: 52
Name: priyesh 
Marks: 78.0
Roll Number: 51
Name: arnav
Marks: 89.0
Roll Number: 52'''



print(sys.getsizeof(s1))
































'''n = int(input("Enter the number of student data you want to enter: "))

for i in range(n):
    s=student()
    s.input_info()
    s.print_info()'''



'''class Student:
    cnt  = 0
    def __init__(self):
        Student.cnt += 1
        print("object:",Student.cnt)

    def input_info(self):
        self.roll_number = int(input("Enter roll number: "))
    def print_info(self):
        print("Roll Number:",self.roll_number)

student = []
n = int(input("Enter the number of student data you want to enter: "))
for i in range(n):
    s = Student()
    s.input_info()

    student.append(s)
for i in range(n):
    print(student[i].roll_number)'''