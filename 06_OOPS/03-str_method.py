"""
__str__  : this method controls what should be returned when object is represented
            as string

"""

class House:
    def __init__(self, floor, balcony, tiles):
        self.area_in_sqft = 600
        self.floor = floor
        self.balcony = balcony
        self.furnish = tiles

    def __str__(self):
        return f"This is an object of haresh's home which is on {self.floor}"


haresh_house = House(5, False, "furnished")

#without __str__ method
print(haresh_house)    #<__main__.House object at 0x000002A4127816A0>


#with __str__ method
print(haresh_house)



