"""
        Type of Exception


1. ValueError : wrong value type
2. TypeError  : wrong data type
3. NameError  : Variable not defined
4. IndexError : list index out of range
5. KeyError   : dict key not found
6. AttributeError : Object has no attribute
7. ZeroDivisionError : dividing by zero
8. FileNotFoundError : file doesnt exist
9. ImportError : Module not found
10. StopIteration : Iterator exhausted
11. RunTimeError : general runtime error

"""

" When something goes wrong in program, exception occurs which stops execution "
" With error handling, your program fails gracefully instead of crushing "

"""
Syntax:

try:
    code that might fail
except someError:
    what to do if it fails

"""

try:
    div = 10/0
except ZeroDivisionError:
    print("cannot divide by zero")


" catching multiple exception "
def process_input(value):
    try:
        number = int(value)
        result = 100 / number
        print(f"Result: {result}")
    except ValueError:
        print("Not a valid number!")
    except ZeroDivisionError:
        print("Cannot divide by zero!")

process_input("abc")    # Not a valid number!
process_input("0")      # Cannot divide by zero!
process_input("5")      # Result: 20.0

# Python checks each except block top to bottom and runs first match


" Catching any exception "
try:
    div = 10/0
except Exception as e:
    print(f"something went wrong: {e}")



" finally "
# finally run no matter what - whether an exception occured or not

try:
    f = open("data.txt")
    fi = f.read()
except FileNotFoundError:
    print("File not found!")
finally:
    print("This always runs!")



" else "
# else runs when no error occurs
try:
    result = int("42")
except ValueError:
    print("Conversion failed!")
else:
    print(f"Conversion succeeded: {result}")   # only runs when no exceptionn



" try/except/else/finally block"
def check(num):
    try:
        intnum = int(num)
    except ValueError as e:
        print(f"Exception occured: {e}")
    else:
        print(f"conversion success: {intnum}")
    finally:
        print("program finish")

check(10)




