"""
Decorator is a function that 
    takes function as input
    Wraps it with extra behaviour
    Returns the wrapped version


Original function
|
|---- Decorator
            |
            |- Do something before
            |- Call original function
            |- Do something after

"""

# Building your first decorator

# step 1 - write a normal function
def greet():
    print("Hello")


# step 2 - write a wrapper 
def my_decorator(func):
    def wrapper():
        print("Before")
        func()
        print("After")
    return wrapper

# step 3 - apply manually
greet = my_decorator(greet)
greet()


# step 4 - use @ syntax (same thing, cleaner)
@my_decorator
def greet():
    print("Hello")

greet()



# basic wrapper breaks whenever original function takes arguments
# Therefore always use *args, **kwargs so that it will accept any number of arguments or 
# any type of arguments

def my_decorator(func):
    def wrapper(*args, **kwargs):           # ✅ accepts anything
        print("Before")
        result = func(*args, **kwargs)      # passes everything through
        print("After")
        return result                       # return result too!
    return wrapper

@my_decorator
def add(a, b):
    return a + b

@my_decorator
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(add(3, 4))                    # 7
print(greet("Harrya"))              # Hello, Harrya!
print(greet("Harrya", greeting="Namaste"))  # Namaste, Harrya!