

import csv

with open("./employee.csv","r") as f:
    reader = csv.reader(f)

    for row in reader:
        print(row)


# skip header row
with open("./employee.csv","r") as f:
    reader = csv.reader(f)
    next(reader)        # skips header row

    for row in reader:
        print(f"{row[0]} works as {row[1]} earns {row[2]}")



# load all rows in list
with open("./employee.csv","r") as f:
    reader = csv.reader(f)
    header = next(reader)
    data = list(reader)



#----------------------------------------------------------------
"  DictReader  "

# DictReader reads each row as a dictionary
# can be access by column name instead of index

with open("./employee.csv","r") as f:
    reader = csv.DictReader(f)

    # for row in reader:
    #     print(row)


    # Access by column name - much cleaner
    for row in reader:
        name = row["name"]
        role = row["role"]
        salary  =  int(row["salary"])
        city   = row["city"]
        print(f"{name} | {role} | ₹{salary} | {city}")