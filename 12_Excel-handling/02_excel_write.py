import openpyxl

# Create new workbook
wb = openpyxl.Workbook()

# Get the default active sheet
ws = wb.active

# Give the sheet a name
ws.title = "Employees"


# Write using row and column numbers
ws.cell(row=1, column=1).value = "Name"
ws.cell(row=1, column=2).value = "Role"
ws.cell(row=2, column=1).value = "Harrya"
ws.cell(row=2, column=2).value = "QA Engineer"


# write multiple rows using append
ws.append(["Name", "Role", "Salary", "City"])       #header

employees = [
    ["Harrya", "QA Engineer", 70000, "Mumbai"],
    ["Rahul",  "Developer",   85000, "Pune"],
    ["Priya",  "Manager",     120000,"Mumbai"],
    ["Arjun",  "Designer",    65000, "Delhi"],
    ["Sneha",  "Data Analyst",75000, "Bangalore"],
]

for employee in employees:
    ws.append(employee)

wb.save("./employees.xlsx")
# appends always add to next row


