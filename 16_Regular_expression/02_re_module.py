import re

"""
re.match(pattern, string)       # match at START of string
re.search(pattern, string)      # match ANYWHERE in string
re.findall(pattern, string)     # find ALL matches → list
re.finditer(pattern, string)    # find ALL matches → iterator
re.sub(pattern, replace, string)# replace matches
re.split(pattern, string)       # split by pattern
re.compile(pattern)             # compile pattern for reuse

"""

text = "Harrya works at TechCorp in Mumbai"
print(re.search("Harrya",text))   # return match object
print(re.search("Shweta",text))     # None


#  . (Dot) matches any single character
re.findall("H.r","Harrya shweta Hur, Hero")


# ^ - start of string 
# $ - end of string

text = "Python is great"
re.search("^Python", text)
print(re.search("^great", text))
re.search("great$", text)


# [] - Matches one character from set
# [abc]   — matches a, b, or c
# [a-z]   — matches any lowercase letter
# [A-Z]   — matches any uppercase letter
# [0-9]   — matches any digit
# [a-zA-Z0-9] — matches any letter or digit
# [^abc]  — matches anything EXCEPT a, b, c

text = "Harrya123"
re.findall("[a-zA-Z0-9]", text)
re.findall("[a-z]", text)
re.findall("[^a-z]", text)