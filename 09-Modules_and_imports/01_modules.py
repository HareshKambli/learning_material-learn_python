"""
Modules is simply a python file .py which contains code - functions, classes, variables
that you can reuse in other files

Modules in python
    - Built-in modules : come with python (math, os, sys, datetime)
    - Third-party modules : installed via pip  (numpy, pandas, requests)
    - Your own modules : .py file you create
"""

import math

math.pi()
math.sqrt(16)
math.floor(4.9)
math.ceil(4.1)


#------------------------------------------------

from math import pi,sqrt, floor
# No need to prefix with math. - 

print(pi)
print(sqrt(25))
print(floor(3.9))

#------------------------------------------------------

from math import *
print(pi)

# This works but avoid in real projects as it makes unclear where
# name comes from

#--------------------------------------------------------

import numpy as np
import pandas as pd

arr = np.array([1,2,3])

