#parent class
class vehicle:
    def vehicle_info(self):
        print("I am parent class.")

#first child class
class car(vehicle):
    def car_info(self):
        print("I am first child .")

#child of car class
class SportsCar(car):
    def sports_car_info(self):
        print("I am child of child.")

s1 = SportsCar()
s1.vehicle_info()
s1.car_info()
s1.sports_car_info()