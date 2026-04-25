"""
Race Conditions — The Core Problem
When multiple threads share data, things can go wrong:

"""

import threading

counter = 0

def increment():
    global counter
    for _ in range(100000):
        counter += 1        # ← NOT thread-safe!


t1 = threading.Thread(target=increment)
t2 = threading.Thread(target=increment)

t1.start()
t2.start()
t1.join()
t2.join()

print(counter)      # expected: 200000
                    # actual:   ~150000 ← different every run!


"""
Why does this happen?
counter += 1 is actually three operations:
Step 1 — READ  counter value
Step 2 — ADD   1 to it
Step 3 — WRITE back to counter

Thread 1: READ  (counter = 5)
Thread 2: READ  (counter = 5)   ← reads BEFORE Thread 1 writes!
Thread 1: ADD   (5 + 1 = 6)
Thread 2: ADD   (5 + 1 = 6)
Thread 1: WRITE (counter = 6)
Thread 2: WRITE (counter = 6)   ← overwrites Thread 1's result!

Result: counter = 6 instead of 7  ← one increment lost!
This is a race condition — threads racing to access shared data.

"""

# Lock — Solving Race Conditions
# A Lock allows only one thread at a time to enter a critical section:

import threading

counter = 0
lock = threading.Lock()

def increament():
    global counter
    for _ in range(1_000_000):
        lock.acquire()
        counter+=1
        lock.release()


t1 = threading.Thread(target = increament)
t2 = threading.Thread(target=increament)
t1.start()
t2.start()
t1.join()
t2.join()

print(counter)


# or you can use "with"  instead of aquire and release
def increment():
    global counter
    for _ in range(100000):
        with lock:              # ← auto acquire and release
            counter += 1        # only one thread here at a time