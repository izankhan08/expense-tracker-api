from typing import Optional

from fastapi import FastAPI, HTTPException

from src.models import Expense
from src.storage import load_expenses, save_expenses

app = FastAPI(
    title="Smart Expense Tracker API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Smart Expense Tracker API!"
    }


# Add Expense
@app.post("/expenses")
def add_expense(expense: Expense):
    expenses = load_expenses()

    # Check duplicate ID
    for item in expenses:
        if item["id"] == expense.id:
            raise HTTPException(
                status_code=400,
                detail="Expense ID already exists."
            )

    expenses.append(expense.model_dump(mode="json"))
    save_expenses(expenses)

    return {
        "message": "Expense added successfully!",
        "expense": expense
    }


# View Expenses
@app.get("/expenses")
def get_expenses(category: Optional[str] = None):
    expenses = load_expenses()

    if category:
        expenses = [
            expense
            for expense in expenses
            if expense["category"].lower() == category.lower()
        ]

    return expenses


# Summary
@app.get("/expenses/summary")
def get_summary():
    expenses = load_expenses()

    total_expenses = 0
    category_totals = {}

    for expense in expenses:
        total_expenses += expense["amount"]

        category = expense["category"]

        if category not in category_totals:
            category_totals[category] = 0

        category_totals[category] += expense["amount"]

    return {
        "total_expenses": total_expenses,
        "category_totals": category_totals
    }


# Delete Expense
@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    expenses = load_expenses()

    updated_expenses = [
        expense
        for expense in expenses
        if expense["id"] != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    save_expenses(updated_expenses)

    return {
        "message": "Expense deleted successfully!"
    }