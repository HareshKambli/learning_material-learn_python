import threading
import time

def task(name, duration):
    print(f"{name} Starting...")
    time.sleep(duration)
    print(f"{name} Done after {duration}s")

start = time.time()
# create threads
t1 = threading.Thread(target=task, args=("Task1",2))
t2 = threading.Thread(target=task, args=("Task2",1))
t3 = threading.Thread(target=task, args=("Task3",3))

# Start threads
t1.start()
t2.start()
t3.start()


# to check how much time it take to execute
# wait for all task to finish
t1.join()
t2.join()
t3.join()

print(f"all task done in {time.time() - start:.2f}s")
# All task done in 3.01s   ← not 6s!


"""
Key methods
pythont = threading.Thread(target=func, args=(arg1, arg2))

t.start()           # start the thread
t.join()            # wait for this thread to finish
t.is_alive()        # True if thread still running
t.name              # thread name
t.daemon            # True = thread dies with main program
"""

