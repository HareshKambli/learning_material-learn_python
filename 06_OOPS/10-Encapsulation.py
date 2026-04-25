"""
Encapsulations means controlling who can access and modify the data

use double underscore before variable name that makes it private
__balance

"""

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance     #private

acc = BankAccount("haresh",10000)

# If we try to access private varibale directly, it will throw error
print(acc.__balance)    #AttributeError: 'BankAccount' object has no attribute '__balance'



" To access private variables, there are 'Getter' and 'Setter' methods "
" Getter method read the value"
" Setter method change the value "

" Without Encapsulation data can be set to non sensical values. "
" With Encapsulation, you add gatekeeper between outside code and internal data"

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age     #private

    
    def get_age(self):
        return self.__age
    

    def set_age(self, age):
        if(age<0):
            print("Age cannot be negative")
        elif age>150:
            print("invalid age")
        else:
            self.__age = age

p = Person("haresh",30)

# If we try to access private varibale directly, it will throw error
print(p.get_age())
p.set_age(31)
print(p.get_age())
p.set_age(-5)
p.set_age(180)
print(p.get_age())



