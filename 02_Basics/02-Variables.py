
name = "Haresh"

age = 25

is_student = False


""" 
rules for variables naming
    1. should not start with number
    2. should not contain hyphen
    3. should not be same as keyword
"""
# ----------------------------------------------

"Multiple variable assignment"

a,b,c = 1,2,3

x=y=z = 0
# ----------------------------------------

"Dynamic typing - Python variables dont need type declaration"

"Check variable type"
type(name)    #str
type(age)    #int
type(is_student)    #bool

# --------------------------------------------------


"Variables are actually reference to objects in memory"

a=10
b=a    #10

a=5
print(b)  #10
print(a)  #5
