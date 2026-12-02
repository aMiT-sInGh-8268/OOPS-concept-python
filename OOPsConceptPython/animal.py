class Animal:  # parent class
    def getName():
        pass
    def noofLegs():
        pass

class Dog(Animal): # child class

    def __init__(self,name,legs):
        self.name = name
        self.legs = legs

    def getName(self):
        return self.name

    def noofLegs(self):
        return self.legs

name = input("Enter Name of Animal:")
legs = int(input("Enter No of Legs:"))

a1 = Dog(name,legs)

print("Name of animal is",a1.getName())
print("No of legs are",a1.noofLegs())
