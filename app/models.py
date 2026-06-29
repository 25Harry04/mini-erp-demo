from pydantic import BaseModel


class Employee(BaseModel):
    name: str
    department: str
    task_status: str


class EmployeeUpdate(BaseModel):
    name: str
    department: str
    task_status: str


class Stock(BaseModel):
    item_name: str
    opening_stock: int
    received: int
    used: int


class StockUpdate(BaseModel):
    item_name: str
    opening_stock: int
    received: int
    used: int