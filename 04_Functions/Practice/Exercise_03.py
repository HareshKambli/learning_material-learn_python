" Write a fucntion to return only negative number from list"

lst = [1,6,-5,-3,20,-78,-96,25,96]

result = list(filter(lambda x : x<0 , lst))
print(result)




" Write a function to find the values that are common to both list"

lst_1 = [1,6,-5,-3,20,-78,-96,25,96]
lst_2 = [20,-96,20,-78,5,4]

result = set(filter(lambda x:x in lst_1, lst_2))
print(result)