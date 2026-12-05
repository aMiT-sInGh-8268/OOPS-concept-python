from pydantic import BaseModel

class Address(BaseModel):
    city : str
    zip_code : str
    
class Customer(BaseModel):
    name : str
    address : Address
    
data = {
    "name": "Amit Singh",
    "address": {
        "city": "New Delhi",
        "zip_code": "110001"
    }
}
customer = Customer(**data)
print(customer.address.city) 