"""
Understand 3 levels of excel

Workbook  -> entire .xlsx file
    |__ Worksheet   ->  sheet in excel file
        |__ Cell  -> one indivisual cell


"""

import openpyxl

wb = openpyxl.Workbook()
ws = wb.active
ws["A1"] = "Hello"
wb.save("./demo.xlsx")