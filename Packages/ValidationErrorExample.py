from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id:int
    name:str
    is_active:bool=True

try:
    user = User(id="123",name="Amit")
    print(user)
    
    user = User(id="123", name="Amit")
    print(user.id)
    print(user.is_active)

except ValidationError as e:
    print(e)