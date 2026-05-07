'''define a class employee with attributes name and salary, and emplye_id
use constructor to initialize the attributes
define destructor to print a message when an object is destroyed
create and delete an object of the employee class to see the destructor in action'''


class Employee(object):
    def __init__(self,name,salary,employee_id):
        self.name = name
        self.salary = salary
        self.employee_id = employee_id

    def display_info(self):
        print(f"Employee Name: {self.name}, Salary: {self.salary}, Employee ID: {self.employee_id}")
    
    '''def __del__(self):
        print("Destructor is invoked    ")'''



def demo():
    e1 = Employee("sachin", 50000, "1")
    e1.display_info()
    
    e2 = Employee("priyesh", -60000, "2")
    e2.display_info()

    del e1
    e2.display_info()
demo()