'''
Program Name:
Author: Benjamin Hudson
Last Updated: 11/16/2025
Purpose: Create and Populate 'Vehicle' and 'Automobile'
    Prompt for user data input.
'''

class Vehicle:
    def __init__(self, type):
        self.__type = type
    
    def getType(self):
        return self.__type


class Automobile(Vehicle):
    def __init__(self):
        super().__init__("car")

    def setYear(self, newYear):
        self.__year = newYear
    def setMake(self, newMake):
        self.__make = newMake
    def setModel(self, newModel):
        self.__model = newModel
    def setNumDoors(self, newNumDoors):
        #while (newNumDoors != 2 and newNumDoors != 4):
        #    print("Enter The Number of Doors: (2 or 4)")
        #    newNumDoors = input()
        self.__numDoors = newNumDoors
    def setRoof(self, newRoof):
        #if (newRoof.lower() == "sun roof"):
        #    newRoof = "sun"
        self.__roof = newRoof

    def getYear(self):
        return self.__year
    def getMake(self):
        return self.__make
    def getModel(self):
        return self.__model
    def getNumDoors(self):
        return self.__numDoors
    def getRoof(self):
        return self.__roof
    

yourCar = Automobile()

print("Please Enter Car Make: ")
yourCar.setMake(input())

print("Please Enter Car Model: ")
yourCar.setModel(input())

print ("Please Enter Car Year: ")
yourCar.setYear(input())

print("Enter Number of Doors: (2 or 4)")
yourCar.setNumDoors(input())

print("Enter a Roof Type: (Solid roof or Sun Roof)")
yourCar.setRoof(input())


#print("Looks like you have a", yourCar.getYear(), yourCar.getMake(), yourCar.getModel(), "with", yourCar.getNumDoors(), "windows and aB", yourCar.getRoof(), "roof!")
print("Your Vehicle")
print("Vehicle type: ", yourCar.getType())
print("Year: ", yourCar.getYear())
print("Make: ", yourCar.getMake())
print("Model: ", yourCar.getModel())
print("Number of doors: ", yourCar.getNumDoors())
print("Type of roof: ", yourCar.getRoof())