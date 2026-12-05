from pydantic import BaseModel, Field, EmailStr

class StudentRegistration(BaseModel):
    name: str = Field(min_length=3, max_length=30)
    email: EmailStr
    age: int = Field(gt=18)

name = input("Enter your name:")
email = input("Enter Valid email:")
age = int(input("Enter your age:"))

student = StudentRegistration(name=name, email=email, age=age)

print(student)