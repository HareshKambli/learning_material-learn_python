"""
        csv.writer

This method writes rows of csv as list

"""

import csv

# data as list of lists
employees = [
    ["name", "role", "salary", "city"],        # header row
    ["Harrya", "QA Engineer", 70000, "Mumbai"],
    ["Rahul", "Developer", 85000, "Pune"],
    ["Priya", "Manager", 120000, "Mumbai"],
    ["Arjun", "Designer", 65000, "Delhi"],
]

with open("./employee.csv","w", newline="") as f:
    write = csv.writer(f)
    write.writerows(employees)


# Why newline ?  - without newline on window you get blank lines between rows
with open("./employee.csv","w") as f:
    write = csv.writer(f)
    write.writerows(employees)


#-----------------------------------------------------------------
" DictWriter"
# DictWriter lets you write rowws as dictionary
employees = [
    {"name": "Harrya", "role": "QA Engineer", "salary": 70000, "city": "Mumbai"},
    {"name": "Rahul",  "role": "Developer",   "salary": 85000, "city": "Pune"},
    {"name": "Priya",  "role": "Manager",     "salary": 120000,"city": "Mumbai"},
    {"name": "Arjun",  "role": "Designer",    "salary": 65000, "city": "Delhi"},
]

with open("./employee.csv","w", newline="") as f:
    field_names = ["name","role","salary","city"]
    writer = csv.DictWriter(f, fieldnames = field_names)

    writer.writeheader()
    writer.writerows(employees)

