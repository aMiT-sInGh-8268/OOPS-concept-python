
from pydantic import BaseModel, EmailStr, Field

class Teacher(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    salary: float = Field(
        gt=0,
        lt=90000,
        description="Salary must be greater than 0 and less than 90000"
    )
    email: EmailStr

teacher1 = Teacher(
    name="Rahul",
    salary=45000,
    email="rahul@example.com"
)

print(teacher1)
