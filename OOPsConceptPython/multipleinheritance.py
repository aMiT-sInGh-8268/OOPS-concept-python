#Multiple Inheritance
'''class vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside car class")

class Sportscar(car):
    def sportscar_info(self):
        print("Inside sportscar class")

s_car = Sportscar()
s_car.vehicle_info()
s_car.car_info()
s_car.sportscar_info()'''

#another example of multiple inheritance
'''
class family:
    def family_info(self):
        print("Sansaar")

class father(family):
    def father_info(self):
        print("ka")

class mother(family):
    def mother_info(self):
        print("niyam")

class son(father, mother):
    def son_info(self):
        print("hai")

s = son()
s.family_info()
s.father_info()
s.mother_info()
s.son_info()'''
'''
# 1. Multilevel Inheritance (vehicle -> car -> Sportscar)
class vehicle:
    def vehicle_info(self):
        print("Inside vehicle class")

class car(vehicle):
    def car_info(self):
        print("Inside car class")

class Sportscar(car):
    def sportscar_info(self):
        print("Inside sportscar class")

s_car = Sportscar()
s_car.vehicle_info()
s_car.car_info()
s_car.sportscar_info()


#  Multiple Inheritance (family -> father, mother -> son)
class family:
    def family_info(self):
        print("Sansaar")

class father(family):
    def father_info(self):
        print("ka")

class mother(family):
    def mother_info(self):
        print("niyam")

class son(father, mother):
    def son_info(self):
        print("hai")

s = son()
s.family_info()
s.father_info()
s.mother_info()
s.son_info()

'''

class person:
    def person_info(self, name, age):
        print("Inside person class")
        print("name:", name)
        print("age:", age)

class Company:
    def company_info(self, company_name, location):
        print("Inside company class")
        print("Name:", company_name)
        print("location:", location)

class employee(person, Company):
    def employee_info(self, name, salary, skills):
        print("Inside employee class")
        print("name:", name)
        print("salary:", salary)
        print("skills:", skills)

emp = employee()
emp.person_info("Aryan", 20)
emp.company_info("Google", "Mumbai")
emp.employee_info("Aryan", "1L", "Python")