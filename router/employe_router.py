from fastapi import APIRouter
from service.employee_service import (
    employee,
    get_employee,
    remove_employee,
    get_single_employee,
    update_emloyee,
)
from schema.employe_schema import Employee

router = APIRouter()


@router.get("/")
def home():
    return {"Server": "Server is runing on 8000 port"}


# insert employee data


@router.post("/employee")
def create_employe(data: Employee):
    return employee(data)


@router.get("/employee")
def get_employe():
    return get_employee()


@router.get("/employee-find")
def get_employee_single(name: str):
    return get_single_employee(name)


@router.delete("/employee/{id}")
def remove_employe_by_id(id: int):
    return remove_employee(id)


@router.put("/employee/{id}")
def update_employe_by_id(id: int, data: Employee):
    return update_emloyee(id, data)
