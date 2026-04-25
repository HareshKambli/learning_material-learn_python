"""
__init__ is a special method that runs automatically the moment you create an object from a class.
Think of it as the "setup" step — it initializes the object with its starting data.
"""

class House:
    def __init__(self, floor, balcony, tiles):
        self.area_in_sqft = 600
        self.floor = floor
        self.balcony = balcony
        self.furnish = tiles


haresh_house = House(5, False, "furnished")
shweta_house = House(3,True, "non-furnished")

print(haresh_house.area_in_sqft)
print(shweta_house.furnish)


"""
What is self?
self refers to the specific object being created. 
When you make two house, self makes sure each house remembers its own floor, balcony etc. not someone else's.
"""


