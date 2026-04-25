

" Functions is defined using def word "

def greet():
    print("Hello")

greet()


#-----------------------------------------------------------------
" --- Function with parameter ---"
#-----------------------------------------------------------------

def check_weather(temp):
    if temp>30:
        print(" its hot ")
    else:
        print( " its pleasant ")

check_weather(40)
check_weather(28)



" ---- Function with multiple parameters ---"

def greet(first_name, last_name):
    print(f"Hello {first_name} {last_name}")

greet("haresh","kambli")        # Hello Haresh kambli
greet(first_name="haresh", last_name="kambli")  # Hello Haresh kambli
greet(last_name="kambli", first_name="haresh")  # Hello Haresh kambli
greet("kambli","haresh")        # Hello kambli haresh



def greet_default(first_name, last_name="kambli"):
    print(f"Hello {first_name} {last_name}")

greet_default("haresh")    #Hello haresh kambli
greet_default("haresh","niwate")   # haresh niwate



" --- arbitory arguments ---"
"""
 If we dont know how many arguments 
 are going to pass to the function, 
 then we use arbitory arguments"
 *args
"""

def greet(*names):
    print(f"Hello {names[2]}")

greet("haresh","harrya","harry")



"--- Arbitory keyword argument  **kwargs ---"
"""
 If we dont know how many keyword arguments 
 are going to pass to the function, 
 then we use arbitory keyword arguments.
 Use **
"""
def greet(**names):
    print(f"Hello {names["lastname"]}")

greet(firstname = "Haresh",lastname="kambli")


" --- Function with return value ---"

def calculate_square(number):
    square = number * number
    print(f"Square = {square}")
    return square

result = calculate_square(10)





