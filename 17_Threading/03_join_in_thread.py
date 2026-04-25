" Why join() matters in thread? "

import threading
import time

def task():
    time.sleep(2)
    print("Task done!")

t = threading.Thread(target=task)
t.start()

# WITHOUT join()
print("Main program ends")      # prints before task is done!
# Main program ends
# Task done!   ← 2 seconds later


# WITH join()
t2 = threading.Thread(target=task)
t2.start()
t2.join()                       # main waits here
print("Main program ends")      # prints AFTER task finishes
# Task done!
# Main program ends


" join() makes the main thread wait for the specified thread to complete. "

