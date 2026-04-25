"""
A regular expression is a pattern used to search, match, or manipulate text.
"""

# without regex - checking if string is valid email

def is_valid_email(email):
    if "@" not in email:
        return False
    parts = email.split("@")
    if(len(parts)!=2):
        return False
    if "." not in parts[1]:
        return False
    return True

is_valid_email("abc@gmail.com")



# with regex - one line does the same
import re
pattern = r"^[\w.-]+@[\w.-]+\.\w+$"
is_valid = bool(re.match(pattern, "abc@gmail.com"))



