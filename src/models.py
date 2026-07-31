from pydantic import BaseModel, Field
from datetime import date


# Model used when creating a new expense
class ExpenseCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=100)
    amount: float = Field(..., gt=0)
    category: str = Field(..., min_length=1, max_length=50)
    date: date


# Model used when returning an expense
class Expense(ExpenseCreate):
    id: int