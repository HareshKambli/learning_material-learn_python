"""
To make your own iterator, implement two methods:
__iter__()    →  returns the iterator object itself (usually return self)
__next__()    →  returns next value, raises StopIteration when done

"""

class CountUp:
    def __init__(self, start, stop):
        self.current = start
        self.stop = stop

    def __iter__(self):
        return self             # return itself as a iterator
    
    def __next__(self, *args, **kwds):
        if self.current > self.stop:
            raise StopIteration             # signal no more values
        value = self.current
        self.current +=1
        return value
    

counter = CountUp(1,5)

for num in counter:
    print(num)