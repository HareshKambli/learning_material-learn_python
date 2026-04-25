"""
Getter and Setter method works but they are not very user friendly

Hence python provides @property decorator to make getter and setter method feel like
normal attribute access

"""

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age     #private

    @property
    def age(self):
        return self.__age
    
    @age.setter
    def age(self, value):
        if(value<0):
            print("Age cannot be negative")
        elif value>150:
            print("invalid age")
        else:
            self.__age = value

p = Person("haresh",30)
print(p.age)
p.age = 31
print(p.age)
p.age = -5
p.age = 200

# p.age look like normal variable access but under the hood its calling getter and setter methods

" @property with deleter "
# we cant direct delete private variables outside class,
# so to do that deleter is used

class Employee:
    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            raise TypeError("Name must be a string")
        self.__name = value.strip()

    @name.deleter
    def name(self):
        print("Deleting name...")
        del self.__name


e = Employee("    Harrya  ")
print(e.name)      # Harrya  ← setter auto-stripped spaces

e.name = "Rahul"
print(e.name)       # Rahul

del e.name          # Deleting name...



# @property makes a method behave like an attribute. No parentheses needed when accessing.

class Circle:
    def __init__(self, radius: float) -> None:
        self.radius = radius

    @property
    def area(self) -> float:
        return 3.14159 * self.radius ** 2


c = Circle(5)
print(c.area)       # 78.53975  ← accessed like attribute, runs like method
c.area = 100        # AttributeError — no setter defined