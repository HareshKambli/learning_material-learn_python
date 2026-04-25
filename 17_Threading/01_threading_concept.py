"""
🔷 Part 1: What is Threading?
A thread is an independent flow of execution inside a program. 
Threading lets your program do multiple things at the same time within a single process.

Without Threading              With Threading
─────────────────              ──────────────
Task A runs                    Task A runs ──┐
Task A finishes                Task B runs ──┤ simultaneously
Task B runs                    Task C runs ──┘
Task B finishes                All finish faster
Task C runs


🔷 Part 2: The GIL — Global Interpreter Lock

Before diving in — you must understand the GIL.
GIL (Global Interpreter Lock)
│
├── A mutex that allows only ONE thread to execute Python
│   bytecode at a time
│
├── Means threading does NOT give true parallelism
│   for CPU-bound tasks
│
└── BUT — threads release GIL during I/O operations
      (file read, network, sleep, database)
      → so threading IS useful for I/O-bound tasks


Threading is great for:           Threading won't help for:
────────────────────              ───────────────────────
Network requests                  Heavy math calculations
File reading/writing              Image processing
Database queries                  Data crunching
Web scraping                      CPU-intensive algorithms
Waiting for user input            → use multiprocessing instead

"""