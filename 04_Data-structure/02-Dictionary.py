

person = {
    "name":"Haresh",
    "age":25,
    "city":"Mumbai"
}


person["name"]
person["age"]     # If element not found, it will throw error

person.get("age")    #if element not found this will return None


# Modify content of dictionary
person["name"] = "shweta"


# Add element in dictionary
person["job"] = "IT"


# delete any key value pair
del person["job"]

removed_item = person.pop("job")       # removes the key (job) and return value of key (job)

person.popitem()     # removes last inserted item and returns that item

person.clear()     # empties the list

del person        # deletes entire dictionary


# Get all keys
person.keys()

for i in person.keys():
    print(i)


# Get all values
person.values()


# Get all items
person.items()

for k,v in person.items():
    print(f"the key {k} has value {v}")


# check if key exists
if "name" in person:
    print("item exists")


# update multiple values
person.update({"name":"haresh","age":31,"job":"IT"})


# copy of dictionary
copied_person = person.copy()
