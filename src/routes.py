from fastapi import APIRouter, HTTPException
from .models import ExpenseCreate, Expense
from .storage import load_expenses, save_expenses

router = APIRouter()


# Create Expense
@router.post("/expenses", response_model=Expense)
def add_expense(expense: ExpenseCreate):
    expenses = load_expenses()

    new_id = 1
    if expenses:
        new_id = max(item["id"] for item in expenses) + 1

    new_expense = {
        "id": new_id,
        "title": expense.title,
        "amount": expense.amount,
        "category": expense.category,
        "date": str(expense.date)
    }

    expenses.append(new_expense)
    save_expenses(expenses)

    return new_expense


# Get All Expenses
@router.get("/expenses", response_model=list[Expense])
def get_expenses():
    return load_expenses()


# Get Expense by ID
@router.get("/expenses/{expense_id}", response_model=Expense)
def get_expense(expense_id: int):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            return expense

    raise HTTPException(status_code=404, detail="Expense not found")


# Update Expense
@router.put("/expenses/{expense_id}", response_model=Expense)
def update_expense(expense_id: int, updated_expense: ExpenseCreate):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expense["title"] = updated_expense.title
            expense["amount"] = updated_expense.amount
            expense["category"] = updated_expense.category
            expense["date"] = str(updated_expense.date)

            save_expenses(expenses)
            return expense

    raise HTTPException(status_code=404, detail="Expense not found")

# Delete Expense
@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()

    for expense in expenses:
        if expense["id"] == expense_id:
            expenses.remove(expense)
            save_expenses(expenses)
            return {"message": "Expense deleted successfully"}

    raise HTTPException(status_code=404, detail="Expense not found")

@router.get("/expenses/filter/")
def filter_expenses(category: str = None, date: str = None):
    expenses = load_expenses()

    result = expenses

    if category:
        result = [
            expense for expense in result
            if expense["category"].lower() == category.lower()
        ]

    if date:
        result = [
            expense for expense in result
            if expense["date"] == date
        ]

    return result

@router.get("/expenses/summary")
def expense_summary():
    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    category_summary = {}

    for expense in expenses:
        category = expense["category"]
        category_summary[category] = (
            category_summary.get(category, 0)
            + expense["amount"]
        )

    return {
        "total_expenses": total,
        "category_wise_total": category_summary
    }