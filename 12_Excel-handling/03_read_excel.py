import openpyxl

# Load existing file
wb = openpyxl.load_workbook("./employees.xlsx")

# Get sheet by name
ws = wb["Employees"]


# read using row and column number
print(ws.cell(row=2, column=3).value)

# sheet dimension
ws.max_row
ws.max_column


# Print all values

for row in ws.iter_rows():    
    print(row)                          # this will print cell object  eg. <Cell 'Employees'.A1>


for row in ws.iter_rows(values_only=True):
    print(row)                              # this will print values of cells


# to skip header
for row in ws.iter_rows(min_row=2, values_only=True):
    print(row)






