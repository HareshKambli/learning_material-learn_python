"""
Inheritance lets one class acquire the properties and methods of another class

Think of it like genetics — a child inherits traits from a parent, 
but can also have their own unique traits.

Animal (Parent)
├── Dog (Child)  — inherits from Animal + has own stuff
└── Cat (Child)  — inherits from Animal + has own stuff
"""

class Animal:
    def __init__(self,name, age):
        self.name = name
        self.age = age

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")


class Dog(Animal):
    def bark(self):
        print(f"{self.name} is barking")


dog1 = Dog("tommy",5)
dog1.bark()
dog1.eat()
dog1.sleep()

# Dog didn't define eat() or sleep() — it got them for free from Animal.



#--------------------------------------------------------------------
"       Method overriding         "

" If a child class and parent class have same method then the method of child class is called"
#--------------------------------------------------------------------

class Cat(Animal):
    def meow(self):
        print(f"{self.name} is meowing")

    def sleep(self):
        print(f"{self.name} is sleeping in house")


cat1 = Cat("Daisy",3)
cat1.sleep()


