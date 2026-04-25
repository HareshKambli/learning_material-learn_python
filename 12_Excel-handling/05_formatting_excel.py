from openpyxl import Workbook
from openpyxl.styles import Font, Color, PatternFill, Alignment

wb = Workbook()
ws = wb.active

# Bold, large, colored font
ws["A1"] = "Employee Report"
ws["A1"].font = Font(
    name="Arial",
    size=14,
    bold=True,
    italic=False,
    color="1F4E79"      # dark blue — hex color without #
)

# Different styles
ws["A2"] = "Normal text"
ws["B2"] = "Bold text"
ws["C2"] = "Italic text"

ws["B2"].font = Font(bold=True)
ws["C2"].font = Font(italic=True, color="FF0000")   # red italic


# cell background color
ws["A1"].fill = PatternFill(fill_type="solid", fgColor="2E75B6")        # blue background

ws["B2"].alignment = Alignment(
    horizontal="center",    # left, center, right
    vertical="center",      # top, center, bottom
    wrap_text=True          # wrap long text
)




wb.save("formatted.xlsx")