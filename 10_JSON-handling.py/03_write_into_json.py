import json

data = {
    "name": "shweta",
    "age": 31,
    "skills": ["Java", "Dev", "ML"],
    "active": True,
    "score": None,
    "address": {
        "city": "Mumbai",
        "country": "India"
    }
}

with open("data.json","w") as json_file:
    json.dump(data, json_file)


# Noticed? -> Python True becomes true in json and None become null in json file

# above code will write data with no indent, in single line

with open("data.json","a") as json_file:
    json.dump(data, json_file, indent=4)




# Common pattern - read, modify and write back

# step 1 - read json
with open("data.json","r") as json_file:
    info = json.load(json_file)


# step 2 - modify data
info["name"] = "meow"
info["age"] = 30
info["skills"].append("javascript")

# step 3 - write back to json file
with open("data.json","w") as json_file:
    json.dump(info, json_file, indent = 4)


