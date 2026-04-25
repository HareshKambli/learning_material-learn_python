"""
An abstract class is a class that cannot be instantiated directly — it exists only to be inherited from.
It defines a blueprint that child classes must follow — forcing them to implement certain methods.
"""

# Real world analogy
# "Vehicle" is abstract — you can't just drive a "Vehicle"
# You drive a Car, Bike, or Truck — specific implementations

"""
Vehicle (abstract)
├── must have: start(), stop(), fuel_type()
│
├── Car    → implements start(), stop(), fuel_type()
├── Bike   → implements start(), stop(), fuel_type()
└── Truck  → implements start(), stop(), fuel_type()
"""

class Vehicle:
    def start(self):
        pass                # ← does nothing

    def stop(self):
        pass                # ← does nothing

class Car(Vehicle):
    def start(self):
        print("Car started")

class Bike(Vehicle):
    pass                    # ← forgot to implement start()!


# No error raised — but Bike.start() does nothing
b = Bike()
b.start()                   # silent failure — prints nothing



" ---------------------  abc module ---------------------"

from abc import ABC, abstractmethod
# ABC        → inherit from this to make a class abstract
# @abstractmethod → marks a method as required in all subclasses

class Vehicle(ABC):
    @abstractmethod
    def start(self) -> None:        # ← must be implemented by subclasses
        pass

    @abstractmethod
    def stop(self) -> None:
        pass

    @abstractmethod
    def fuel_type(self) -> str:
        pass

    def describe(self) -> None:     # ← regular method — not abstract
        print(f"This vehicle uses {self.fuel_type()}")


v = Vehicle()
# TypeError: Can't instantiate abstract class Vehicle
# with abstract methods: start, stop, fuel_type

class Car(Vehicle):
    def start(self) -> None:
        print("Car engine started 🚗")

    def stop(self) -> None:
        print("Car engine stopped")

    def fuel_type(self) -> str:
        return "Petrol"


class ElectricCar(Vehicle):
    def start(self) -> None:
        print("Electric motor started ⚡")

    def stop(self) -> None:
        print("Electric motor stopped")

    def fuel_type(self) -> str:
        return "Electric"


class Bike(Vehicle):
    pass                    # ← still missing abstract methods!


c  = Car()                  # ✅ works — all methods implemented
e  = ElectricCar()          # ✅ works
b  = Bike()                 # ❌ TypeError — missing start, stop, fuel_type

c.start()                   # Car engine started 🚗
c.describe()                # This vehicle uses Petrol

e.start()                   # Electric motor started ⚡
e.describe()                # This vehicle uses Electric




" Practical example "

class Employee(ABC):
    def __init__(self, name, base_salary):
        self.name = name
        self.base_salary = base_salary

    @abstractmethod
    def calculate_bonus(self):
        pass


    @abstractmethod
    def get_role(self):
        pass

    def total_compensation(self):
        return self.base_salary + self.calculate_bonus()
    
    def display(self):
        print(f"""
                Name : {self.name}
                Role       : {self.get_role()}
                Base Salary: ₹{self.base_salary:,.0f}
                Bonus      : ₹{self.calculate_bonus():,.0f}
                Total      : ₹{self.total_compensation():,.0f}
              """)
        

class Manager(Employee):
    def get_role(self):
        return "Manager"
    

    def calculate_bonus(self):
        return self.base_salary * 0.30
    

class Developer(Employee):
    def __init__(self, name, base_salary, projects):
        super().__init__(name, base_salary)
        self.projects = projects


    def get_role(self) -> str:
        return "Developer"

    def calculate_bonus(self) -> float:
        return self.projects * 5000         # ₹5000 per project
    

class Intern(Employee):
    def get_role(self) -> str:
        return "Intern"

    def calculate_bonus(self) -> float:
        return 0                            # no bonus for interns


# Instantiate specific types
m = Manager("Priya", 120000)
d = Developer("Rahul", 85000, projects=4)
i = Intern("Arjun", 25000)


m.display()
d.display()

# polymorphism — process all uniformly
employees = [m, d, i]
total_payroll = sum(e.total_compensation() for e in employees)
print(f"Total Payroll: ₹{total_payroll:,.0f}")
# Total Payroll: ₹3,06,000


