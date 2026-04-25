"""
        Map Function

- Map function applies a given function to all items in collection
- map(function,collection)

"""

celsium_temps = [0.0,10.0,20.0,30.0,40.0]

def c_to_f(temp):
    return (temp * 9/5) + 32

result = map(c_to_f, celsium_temps)

result = map(lambda temp:(temp * 9/5) + 32,celsium_temps)

print(list(result))