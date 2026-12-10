
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud
from database import engine, SessionLocal

app = FastAPI()

models.Base.metadata.create_all(bind=engine)


# Database connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Create Employee
@app.post("/employees/", response_model=schemas.EmployeeResponse)
def create_employee(
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):
    return crud.create_employee(db, employee)


# Get All Employees
@app.get("/employees/", response_model=list[schemas.EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)


# Get Employee by ID
@app.get("/employees/{emp_id}", response_model=schemas.EmployeeResponse)
def get_employee(
    emp_id: int,
    db: Session = Depends(get_db)
):
    employee = crud.get_employee_by_id(db, emp_id)

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


# Update Employee
@app.put("/employees/{emp_id}", response_model=schemas.EmployeeResponse)
def update_employee(
    emp_id: int,
    employee: schemas.EmployeeCreate,
    db: Session = Depends(get_db)
):
    updated_employee = crud.update_employee(
        db,
        emp_id,
        employee
    )

    if not updated_employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return updated_employee

@app.delete("/employee/{emp_id}", response_model=schemas.EmployeeResponse)
def delete_employee(emp_id: int,
                 db: Session = Depends(get_db)):
    employee = crud.delete_employee(db, emp_id)

    if not employee:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

    return employee