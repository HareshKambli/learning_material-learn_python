"""
Polymorphism means same method names behaves differently depending on which object calls it

"""

class Dog:
    def speak(self):
        print("woof")

class Cat:
    def speak(self):
        print("meow")

class Human:
    def speak(self):
        print("Hello")


def make_it_speak(animal):
    animal.speak()

make_it_speak(Dog())



#-----------------------------------------------------------------
"  Polymorphism with built-in function  "
#-----------------------------------------------------------------

# len() works on strings, lists, dicts, tuples
print(len("hello"))        # 5
print(len([1, 2, 3]))      # 3
print(len({"a": 1}))       # 1


# + operator works differently per type
print(2 + 3)               # 5       (addition)
print("Hi"+"there")         # Hi there (concatenation)
print([1, 2] + [3, 4])     # [1, 2, 3, 4] (merge)


# * operator
print(3 * 4)               # 12
print("ha" * 3)            # hahaha
print([0] * 4)             # [0, 0, 0, 0]
