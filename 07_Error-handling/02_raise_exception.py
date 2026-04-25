
" You can raise exception manually as well "

def set_age(age):
    if not isinstance(age, int):
        raise TypeError("Age must be integer")
    if age < 0 or age > 150:
        raise ValueError("Invalid age")
    print(f"Age is set to {age}")

set_age(25)
set_age(-5)
set_age(200)
set_age("old")



" Re-raising excpetion "
" You can catch an exception, do some operation and raise again"
def process():
    try:
        result = 10/0
    except ZeroDivisionError:
        print("Logging error")
        raise

try:
    process()
except Exception:
    print("Zero division error")