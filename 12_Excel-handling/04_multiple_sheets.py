import openpyxl

wb = openpyxl.Workbook()

# Rename default sheet
wb.active.title = "Employees"

# Create additional sheets
ws2 = wb.create_sheet("Salaries")
ws3 = wb.create_sheet("Summary", 0)    # 0 = insert at first position

# Write to specific sheet
wb["Employees"].append(["Harrya", "QA", 70000])
wb["Salaries"].append(["Month", "Total"])
wb["Salaries"].append(["April", 395000])
ws3.append(["Shweta", "QA", 70000])

# Delete a sheet
del wb["Summary"]
print(wb.sheetnames)    # ['Employees', 'Salaries']

wb.save("employees.xlsx")

