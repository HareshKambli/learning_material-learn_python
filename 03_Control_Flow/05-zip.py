"""
zip combines multiple iterables (lists, tuple, sets, dict) into single iterable

"""

names = ["haresh","shweta","sandeep"]
age = [30,31,54]

# zip will create a zip object with a value from each iterables into tuple
# we can convert zip object to any iterables like list, tuple, set, dictionary

data_list = zip(names, age)
print(list(data_list))
print(tuple(data_list))
print(dict(data_list))




#example 2

company_1 = {"name":"tiaa","location":"powai","years":100}
company_2 = {"name":"vistra","location":"vikhroli"}

company_data = zip(company_1, company_2)

company_dict = dict(company_data)