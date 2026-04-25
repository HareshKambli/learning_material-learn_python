"""
super() gives you access to the parent class from inside the child class.
The most common use: calling the parent's __init__ so you don't have to repeat the setup code.

"""

# without super()
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Dog(Animal):
    def __init__(self, name, age, breed):
        self.name = name    # ← repeated!
        self.age = age      # ← repeated!
        self.breed = breed

# You're manually copying Animal's __init__ — that's bad. 
# If Animal changes, you have to update Dog too.


# with super()
class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Dog(Animal):
    def __init__(self,name,age,breed):
        super().__init__(name,age)
        self.breed = breed


# super().__init__(name, age) says: "Run the parent's __init__ with these arguments, then continue with mine."


# You can use super() to call the parent's version of any method, not just __init__.
# Lets say you have same method in child class as of parent class,
# then as per method overriding, child's method will be called
# but if you want to call parent's method then use super keyword


class Animal:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def describe(self):
        print(f"I am {self.name}, age {self.age}.")

class Dog(Animal):
    def __init__(self,name,age,breed):
        super().__init__(name,age)
        self.breed = breed

    def describe(self):
        super().describe()                        # run parent's describe first
        print(f"My breed is {self.breed}.")       # then add Dog-specific info


d = Dog("Bruno", 3, "Labrador")
d.describe()
# I am Bruno, age 3.
# My breed is Labrador.