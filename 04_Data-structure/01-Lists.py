"Declaration"
my_list = ['banana','mango','grapes','orange']


#we can store multiple data types in list
my_list = ["haresh", 21, True, 23.63, "shweta"]


"--- Accessing elements of list ---"
my_list[0]
my_list[-2]
my_list[len(my_list)-1]


"--- Modify element of list ---"
my_list[0] = "harrya"


"--- append ---"  # use to add single item in list ---"
my_list.append(3)
my_list.append([9,11,13])


"--- extend ---" # use to add multple items in list
my_list.extend([9,11,13])
my_list.extend("harrya")


"--- insert ---"  # insert item at particular position
my_list.insert(1,"kambli")


"--- remove ---"   # remove item by value
my_list.remove("kambli")


"--- pop ---"   # removes last item in list and returns
last_item = my_list.pop()


"--- del ---"   # removes item by index
del my_list[3]


# Find length of list
len(my_list)


# Find count of item
my_list.count(3)


# Find index of item
my_list.index("shweta")


"--- sorting ---"
numbers = [1,3,5,2,9,5]

numbers.sort()
numbers.reverse()





