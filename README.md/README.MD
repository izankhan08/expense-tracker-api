# Smart Expense Tracker API

A REST API built using **FastAPI** to manage personal expenses.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate category-wise expense totals
- Delete an expense
- Interactive Swagger API documentation

## Project Structure

```
expense-tracker-api/
│
├── src/
│   ├── main.py
│   ├── models.py
│   ├── storage.py
│   └── expenses.json
│
├── tests/
│   └── test_api.py
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
```

## Installation

Clone the repository:

```bash
git clone <your-github-repository-url>
cd expense-tracker-api
```

Create a virtual environment:

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
uvicorn src.main:app --reload
```

Server will run at:

```
http://127.0.0.1:8000
```

Swagger Documentation:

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
| GET | / | Welcome endpoint |
| POST | /expenses | Add expense |
| GET | /expenses | View all expenses |
| GET | /expenses?category=Food | Filter by category |
| GET | /expenses/summary | Expense summary |
| DELETE | /expenses/{expense_id} | Delete expense |

## Technologies Used

- Python
- FastAPI
- Uvicorn
- Pytest
- JSON Storage