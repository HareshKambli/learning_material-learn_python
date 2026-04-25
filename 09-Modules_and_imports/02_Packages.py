"""
A package is a folder of multiples modules with special __init__.py

File structure
    |-main.py
    |-package_practice/                    <- This is a package
        |- __init__.py          <- makes it package (can be empty)
        |- calculator.py
        |- greetings.py

"""

" utils/__init__.py"
## can be empty, OR can expose what you want at package level


" Importing from package "

# import whole package
import package_practice

print(package_practice.calculator.area_of_rectangle(20,15))


# import specific module from package
from package_practice import greetings
print(greetings.greet("haresh"))

# import specific function from module in package
from package_practice.calculator import area_of_rectangle
print(area_of_rectangle(10,5))





