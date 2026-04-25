" Write a program to check how long function takes to run "


import functools
import time

def timer(func):
    @functools.wraps(func)       # to reserve identity of original function. Otherwise __name__ will give wrapper function's name
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end - start:.4f} seconds")
        return result
    return wrapper


@timer
def slow_task():
    time.sleep(1.2)
    print("Task done!")


slow_task()