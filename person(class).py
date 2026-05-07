'''create a clss person with attributes like name, age
derive a class employee frm person adding attributes like emp_id, department
further derive a class manager employee adding attributes like team_size
demonstrate the usage of attributes and methods from all levels'''




class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

class Employee(Person):
    def __init__(self,name,age,emp_id,department):
        super().__init__(name,age)
        self.emp_id = emp_id
        self.department = department

class Manager(Employee):
    def __init__ (self,name,age,emp_id,department,):
        super().__init__(name,age,emp_id,department)

    def display(self):
        print("Name:",self.name)
        print("Age:",self.age)
        print("Employee ID:",self.emp_id)
        print("Department:",self.department)

i = int(input("Enter the number of managers: "))

for i in range(1, i+1):
    name = input(f"Enter the name of manager {i}: ")
    age = int(input(f"Enter the age of manager {i}: "))
    emp_id = input(f"Enter the employee ID of manager {i}: ")
    department = input(f"Enter the department of manager {i}: ")
    
'''m1 = Manager("Alice", 35, "E123", "HR")
m2 = Manager("Bob", 40, "E456", "Finance")
m3 = Manager("Charlie", 45, "E789", "IT")
m4 = Manager("David", 50, "E012", "Marketing")'''

for m in range(1,5):
    print(f"Manager {m}:")
    eval(f"m{m}.display()")



'''class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age
e1 = Person("Alice", 30)
print(e1.name, e1.age)

class Employee(Person):
    def __init__(self,name,age,emp_id,department):
        super().__init__(name,age)
        self.emp_id = emp_id
        self.department = department'''
