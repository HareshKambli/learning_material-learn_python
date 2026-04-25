""" 
write 3 classes

Classes ->  Animal          Dog             GuidedDog
Methods ->  breathe         bark            guide
variables -> name           name, breed     name, breed, owner
"""

class Animal:
    def __init__(self, name):
        self.name = name

    def breathe(self):
        print(f"{self.name} is breathing")


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed

    def bark(self):
        print(f"{self.name} has breed {self.breed}")


class GuidedDog(Dog):
    def __init__(self, name, breed, owner):
        super().__init__(name, breed)
        self.owner = owner

    def guide(self):
        print(f"{self.name} is a dog of {self.owner} with breed {self.breed}")


dog1 = GuidedDog("bruno","german shefard","shweta")
dog1.bark()
dog1.breathe()
dog1.guide()



issubclass(Animal,Dog)