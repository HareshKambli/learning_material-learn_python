
""" Create a list of 3 elements and find cube of each element """

lst = [2,3,5]

result = map(lambda x:x**3, lst)
print(list(result))