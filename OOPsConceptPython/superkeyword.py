class Company:
    def get_company_name(self):
        print("I am parent class company")
        return "Google"

class Employee(Company):
    def info(self):
        #calling super class method using superkey function
        c_name = super().get_company_name()
        print("xyz works at", c_name)

#creating object of child class
emp = Employee()
emp.info()
#emp.get_company_name()  
    

