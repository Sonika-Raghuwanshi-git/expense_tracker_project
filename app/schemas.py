from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import date

class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class ShowUser(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        orm_mode = True

class ExpenseCreate(BaseModel):
    amount: float
    category: str
    date: date
    description: Optional[str] = None

class ShowExpense(ExpenseCreate):
    id: int

    class Config:
        orm_mode = True
