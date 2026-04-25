"""
Consider the two dictionaries below. 
Create a third dictionary with dictionary keys 1 and dictionary values 2.
"""

dict1 = {'a':1,'b':2}
dict2 = {'c':4,'d':5}

dict3={}

dict1_key_list = list(dict1.keys())
dict2_value_list = list(dict2.values())

for i in range(0,len(dict1_key_list)):
    dict3[dict1_key_list[i]]=dict2_value_list[i]


print(dict3)