"""
Generator is simpler way to create iterator

In iterator, you create class with two methods - __iter__ and __next__

In generator, you write only a function with yield

"""

def countUp(start, end):
    while start<=end:
        yield start
        start+=1

for num in countUp(1,5):
    print(num)



"""
yield is like return — but with a superpower.

return                          yield
──────                          ─────
exits function completely       pauses function
forgets all local variables     remembers everything
can't resume                    resumes from exact same point
called once                     called multiple times
"""


def my_generator():
    print("Step 1 — before first yield")
    yield 10                            # pauses here, returns 10

    print("Step 2 — before second yield")
    yield 20                            # pauses here, returns 20

    print("Step 3 — before third yield")
    yield 30                            # pauses here, returns 30

    print("Step 4 — function ends")


mygen = my_generator()
print(mygen)
print(next(mygen))
print(next(mygen))


# The function freezes at each yields and resumes exactly where it left off when next() is called again
# Calling a generator doesnt run it — it just creates the generator object. It only runs when you call next().
# 


