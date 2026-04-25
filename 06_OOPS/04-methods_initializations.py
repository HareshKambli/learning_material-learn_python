"""
An instance method is simply a function defined inside a class that operates on a specific object (instance).

"""

class House:
    def __init__(self, floor, balcony, furnish):
        self.area_in_sqft = 600
        self.floor = floor
        self.balcony = balcony
        self.furnish = furnish

    def calculate_cost(self):
        if(self.balcony==True and self.furnish=="furnished"):
            return self.floor * 1000000
        elif self.balcony==True and self.furnish=="non-furnished":
            return self.floor * 800000
        elif self.balcony==False and self.furnish=="furnished":
            return self.floor * 750000
        else:
            return self.floor * 600000


haresh_house = House(5, False, "furnished")
shweta_house = House(3,True, "non-furnished")

print(haresh_house.area_in_sqft)

haresh_house_cost = haresh_house.calculate_cost()
print(haresh_house_cost)


"""
    'Calculate_cost' -  is an instance method
    haresh_house.calculate_cost()  -  here calculate_cost belongs to haresh_house, uses haresh_house data 
"""


