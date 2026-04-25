

" Set is a collection which do not accept duplicate values"

fruits = {"apple","banana","mango"}
empty_set = set()

# create set from list
scores = [85,90,35,90,98,35,45]
scores_set = set(scores)     # {35,45,85,90,98}  duplicate items are removed


" set is unordered "
" set is unchangable means you cannot change the items, but you can remove and add items"

" True & 1 and False & 0 are considered same "


len(scores_set)


"--- Modifying set ---"

# To add single item
scores_set.add(56)

#To add multiple items
scores_set.update({72,78,68})
fruits.update(["cherry","orange"])

fruits.update({"name":"haresh","age":31})    # will add keys only in set
fruits.update({"name":"haresh","age":31}.items())   # will add both keys and values


"--- Delete operation ---"

fruits.remove("cherry")
fruits.discard("orange")
# If element not present remove method will throw error but discard() method do nothing

del fruits     # completely deletes the set
fruits.clear()   # clears the set