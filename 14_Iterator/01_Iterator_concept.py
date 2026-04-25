"""
Iterable
│
├── An object you CAN loop over
├── Has __iter__() method
├── Examples: list, tuple, string, dict, set, file
└── Calling iter() on it gives you an Iterator


Iterator
│
├── An object that DOES the looping
├── Has both __iter__() AND __next__() methods
├── Remembers current position
└── Returns next value each time you call next()

"""

my_list = [1,2,3]

my_iter = iter(my_list)

print(type(my_list))    # <class 'list'>
print(type(my_iter))    # <class 'list_iterator'>

# next() gets next value from iterator
print(next(my_iter))    # 1
print(next(my_iter))    # 2
print(next(my_iter))    # 3
print(next(my_iter))    # StopIteration ← no more values