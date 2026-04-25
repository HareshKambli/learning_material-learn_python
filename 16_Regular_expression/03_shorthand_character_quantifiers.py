import re

"""
Shorthand   Meaning             Same as
\d          Any digit           [0-9]
\D          Any non-digit       [^0-9]
\w          Word character      [a-zA-Z0-9_]
\W          Non-word character  [^a-zA-Z0-9_]
\s          Whitespace          [ \t\n\r]
\S          Non-whitespace      [^ \t\n\r]

"""

"""
Quantifier  Meaning
*           0 or more
+           1 or more
?           0 or 1 (optional)
{n}         exactly n times
{n,}        n or more times
{n,m}       between n and m times

"""

text = "Harrya scored 95 marks in 3 subjects"

re.findall(r"\d+", text)
re.findall(r"\w+", text)
re.findall(r"\s", text)


text = "colour color colouur"

# * — zero or more u's
re.findall(r"colou*r", text)         # ['colour', 'color', 'colouur']

# + — one or more u's
re.findall(r"colou+r",text)         # ['colour', 'colouur']

# ? — zero or one u (optional)
print(re.findall(r"colou?r", text))     # ['colour', 'color']

# {2} — exactly 2 u's
print(re.findall(r"colou{2}r", text))   # ['colouur']




"""
Greedy vs Non-greedy
By default, quantifiers are greedy — they match as much as possible.
Add ? to make them non-greedy — match as little as possible.
"""

text = "<h1>Hello</h1>"

# greedy — matches as much as possible
print(re.findall(r"<.*>", text))    # ['<h1>Hello</h1>']  ← whole thing

# non-greedy — matches as little as possible
print(re.findall(r"<.*?>", text))   # ['<h1>', '</h1>']   ← each tag
