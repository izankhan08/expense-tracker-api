# Smart Expense Tracker API

A REST API built using FastAPI to manage personal expenses.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate category-wise totals
- Delete an expense

## Technologies

- Python
- FastAPI
- Uvicorn
- Pytest
- JSON Storage

## Installation

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

Open:

```
http://127.0.0.1:8000/docs
```

## Run Tests

```bash
python -m pytest
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Welcome |
| POST | /expenses | Add Expense |
| GET | /expenses | Get Expenses |
| GET | /expenses?category=Food | Filter Expenses |
| GET | /expenses/summary | Expense Summary |
| DELETE | /expenses/{expense_id} | Delete Expense |