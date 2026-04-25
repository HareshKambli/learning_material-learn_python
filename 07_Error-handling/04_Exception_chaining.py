"""
When you are handling exception and it causes another exception 
python needs to know both  - original exception and new exception

" from e " is used to remember original cause
"""

class DatabaseError(Exception):
    pass

def fetch_user(user_id):
    try:
        # simulate a failed DB lookup
        data = {}
        return data[user_id]
    except KeyError as e:
        raise DatabaseError(f"User {user_id} not found") from e
    
# Line no 17 does 2 things simultanuosly
# Creates and raises DatabaseError
# links old error KeyError as the cause

# Its saying -  " I am raising a DatabaseError, but the reason it happended because of KeyError"



try:
    fetch_user(42)
except DatabaseError as e:
    print(f"DB Error: {e}")
    print(f"Caused by: {e.__cause__}")

# DB Error: User 42 not found
# Caused by: 42

"""
### 🔷 Real World Analogy

Think of it like a bug report chain at work:
```
Tester (Harrya) files bug:
    "Login button not working"          ← DatabaseError

Caused by developer's note:
    "DB key 'user_42' missing"          ← KeyError (from e)
```

Without `from e`, the manager only sees *"Login button not working"* and has no idea why.

With `from e`, they see the full chain — login failed **because** the DB key was missing.

"""


