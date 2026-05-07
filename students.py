"""Write a python program to store student records in a file students.txt.
Each record should contain fields: Roll_no,name,marks.
Provide options to: add record
dipslay record
search record 
exit
"""
def add_record():
    roll_no = input("Enter Roll No: ")
    name = input("Enter Name: ")
    marks = input("Enter Marks: ")
    with open("students.txt", "a") as file:
        file.write(f"{roll_no},{name},{marks}\n")
def display_records():
    with open("students.txt", "r") as file:
        records = file.readlines()
        for record in records:
            print(record.strip())   
def search_record():
    search_roll_no = input("Enter Roll No to search: ")
    with open("students.txt", "r") as file:
        records = file.readlines()
        for record in records:
            roll_no, name, marks = record.strip().split(",")
            if roll_no == search_roll_no:
                print(f"Record found: Roll No: {roll_no}, Name: {name}, Marks: {marks}")
                return      
        print("Record not found.")
def main():
    while True:
        print("\nOptions:")
        print("1. Add Record")
        print("2. Display Records")
        print("3. Search Record")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            add_record()
        elif choice == '2':
            display_records()
        elif choice == '3':
            search_record()
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()