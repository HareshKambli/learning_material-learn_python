
"Tuple is similar to list but tuple is immutable"

empty = ()
point = (3,5,1,6)
colors = ("red","blue","orange")


colors[0] = "blue"    #this will throw error as we cant change elements in tuple


colors.count("red")

colors.index("blue")

len(colors)

max(point)
min(point)
sum(point)

sorted(point)    #returns sorted list

del point


# unpacking tuple
# unpacking means assigning each value of tuple to variable

fruits = ("apple","banana","cherry","grapes")

red,yellow,bluew,green = fruits
print(red)
print(green)

red,yellow,*green = fruits
print(green)     

red, *yellow, green = fruits
print(yellow)