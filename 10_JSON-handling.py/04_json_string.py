
#  These work with json string instead of files
#  useful for API and networking data

# json.dumps()  ->  python object to json string

import json

person = {
    "name": "Harrya",
    "age": 30,
    "skills": ["Python", "QA"]
}

# convert to JSON string
json_string = json.dumps(person, indent=4)
print(type(json_string))
print(json_string)


#--------------------------------------------------------------------

# json.loads()    ->  json string to python object

# imagine this comes from api response
json_string = '{"name": "Harrya", "age": 30, "skills": ["Python", "QA"]}'

# convert to python dictionary
data = json.loads(json_string)

print(type(data))           # <class 'dict'>
print(data["name"])         # Harrya
print(data["skills"][0])    # Python


json_string_temp = "{'name': 'haresh', 'age': 30, 'skills': ['Python', 'QA']}"
data_temp = json.loads(json_string_temp)
# This code will throw JSONDecodeError because strings inside json should be enclosed with
# double quotes only



