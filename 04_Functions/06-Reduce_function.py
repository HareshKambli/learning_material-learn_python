"""
            Reduce function

This fuction redces elements in an collection to a single value

reduce(function, collections)

"""


from functools import reduce

prices = [10,30,56,72,45]

def add(x,y):
    return x+y

total = reduce(add, prices)

# using lambda
total = reduce(lambda x,y:x+y, prices)