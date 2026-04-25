import json

# open json file
with open("data.json","r") as f:
    personal_info = json.load(f)

# Now 'person_info' is dictionary

print(type(personal_info))
print(personal_info["name"])
print(personal_info["skills"])           # ['Python', 'QA', 'ML']
print(personal_info["active"])           # True  ← back to Python True
print(personal_info["score"])            # None  ← back to Python None
print(personal_info["address"]["city"])  # Mumbai


# loop through keys
for k in personal_info.keys():
    print(f"{k} is {personal_info[k]}")
