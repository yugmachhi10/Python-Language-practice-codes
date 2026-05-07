import csv
with open("data.csv","w",newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Id","Name","Age"])
    writer.writerow(["1","Alice",30])
    writer.writerow(["2","Bob",25])

with open("data.csv","r") as f:
    reader=csv.reader(f)
    for row in reader:
        print(row)

id1 = input("Enter Id to search: ")
with open("data.csv","r") as f:
    reader=csv.reader(f)
    for row in reader:
        if row[0] == id1:
            print("Name:",row[1],"Age:",row[2])
            break
    else:
        print("Id not found.")