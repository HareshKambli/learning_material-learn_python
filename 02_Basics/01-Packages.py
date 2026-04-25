"""
# Packages

# Packages are collection of python code that solves specific problems

# eg.
# pandas = work with spreadsheets and Data
# numpy = fast mathematical operation
# openai = connect to ai models


#  pip is used to install package

#  eg.   pip install pandas
# type above command in Terminal and hit enter, python will install request package

# How this happen?
#   pip connected to PyPI(Python Package Index) - a huge website where developer share their code
#   Downloaded the request package 
#   Saved it in your .venv folder specifically in .venv/lib/python3.x/site-packages
"""

# To use package
import requests

response = requests.get("https://api.github.com")
print(response.status_code)
