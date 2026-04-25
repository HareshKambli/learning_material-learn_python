"  enumurate function gives index and value of items in collections"

marks = [12,32,65,78,92,95,64]


#normal way
for i in range(1,len(marks)):
    print((f"Roll no. {i} has marks {marks[i]} "))


#by using enumerate
for index, mark in enumerate(marks):
    print(f"Roll no. {index} has marks {mark} ")


#we can mention start position of index
for index, mark in enumerate(marks, 1):
    print(f"Roll no. {index} has marks {mark} ")