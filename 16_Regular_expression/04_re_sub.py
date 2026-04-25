import re

# basic replacement
text = "Hello Rahul! How are you Rahul?"
result = re.sub("Rahul", "Harrya", text)
print(result)   


# replace digits with X
text = "Phone: 9876543210, Pin: 4567"
result = re.sub(r"\d","X",text)
print(result)

# limit replacements with count
text = "cat cat cat cat"
result = re.sub("cat", "dog", text, count=2)
print(result)       # dog dog cat cat



" re.split() - Split by pattern"

text = "one,two;three four|five"
result = re.split(r"[,; |]+", text)
print(result)



" re.compile()  - "
" when using same pattern multiple times, then you can compile the pattern and save in variable"

texts = "Phone: 9876543210, Pin: 4567"
# ❌ pattern compiled every single time
for text in texts:
    re.findall(r"\d+", text)

# ✅ compile once, reuse many times — faster
number_pattern = re.compile(r"\d+")

for text in texts:
    print(number_pattern.findall(text))



# checking valid email using compile
email_pattern = re.compile(r"[\w.-]+@[\w.-]+\.\w+")

emails = [
    "harrya@gmail.com",
    "not_an_email",
    "rahul@company.co.in"
]

for email in emails:
    if email_pattern.match(email):
        print(f"valid email : {email}")

    else:
        print(f"invalid email {email}")
