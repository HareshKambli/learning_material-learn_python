import re

# extract dates

text = "Events on 21-03-2026, 15/04/2026 and 2026.05.10"
dates = re.findall(r"\d{2}[-/.]\d{2}[-/.]\d{4}|\d{4}[-/.]\d{2}[-/.]\d{2}", text)
print(dates)