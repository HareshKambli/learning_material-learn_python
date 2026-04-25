import openpyxl
from openpyxl.chart import BarChart, Reference

wb = openpyxl.Workbook()
ws = wb.create_sheet("bar")

ws.append(["Name", "Salary"])
data = [
    ["Harrya", 70000],
    ["Rahul",  85000],
    ["Priya",  120000],
    ["Arjun",  65000],
    ["Sneha",  75000],
]
for row in data:
    ws.append(row)

# Create chart
chart = BarChart()
chart.title = "Employee salaries"
chart.y_axis.title = "Salary"
chart.x_axis.title = "Employee"

chart.style       = 10          # built-in style 1–48
chart.width       = 15
chart.height      = 10

# Data reference — salary column (B2:B6)
data_ref = Reference(ws, min_col=2, min_row=1, max_row=6)

# Category reference — names column (A2:A6)
cats_ref = Reference(ws, min_col=1, min_row=2, max_row=6)

chart.add_data(data_ref)
chart.set_categories(cats_ref)

# Place chart at cell D2
ws.add_chart(chart, "D2")

wb.save("./employees.xlsx")


# ----------------- line chart ---------------------------------

from openpyxl.chart import LineChart, Reference

wb = openpyxl.Workbook()
ws2 = wb.create_sheet("line_chart")

# Monthly sales data
ws2.append(["Month", "Sales", "Target"])
monthly = [
    ["Jan", 45000, 50000],
    ["Feb", 52000, 50000],
    ["Mar", 48000, 55000],
    ["Apr", 61000, 55000],
    ["May", 58000, 60000],
    ["Jun", 67000, 60000],
]
for row in monthly:
    ws2.append(row)

chart = LineChart()
chart.title        = "Monthly Sales vs Target"
chart.y_axis.title = "Amount (₹)"
chart.x_axis.title = "Month"
chart.style        = 12
chart.width        = 18
chart.height       = 12

# Both Sales and Target columns
data_ref = Reference(ws2, min_col=2, max_col=3, min_row=1, max_row=7)
cats_ref = Reference(ws, min_col=1, min_row=2, max_row=7)

chart.add_data(data_ref, titles_from_data=True)
chart.set_categories(cats_ref)

ws2.add_chart(chart, "E2")
wb.save("./employees.xlsx")