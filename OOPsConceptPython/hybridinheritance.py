class vehicle:
    def vehicle_info(self):
        print("This is a vehicle.")

class car(vehicle):
    def car_info(self):
        print("This is a car.")

class Trunck(vehicle):
    def truck_info(self):
        print("This is a truck.")

#sports car can inherit from car class and vehicle class
class SportsCar(car, vehicle):
    def sports_car_info(self):
        print("This is a sports car.")

#create object of SportsCar
s_car = SportsCar()

s_car.vehicle_info()  # Inherited from vehicle class
s_car.car_info()      # Inherited from car class
s_car.sports_car_info() # Inherited from sports car class