import json
from pathlib import Path

# JSON file ka path
DATA_FILE = Path(__file__).parent / "expenses.json"


def load_expenses():
    """JSON file se expenses load karega."""
    if not DATA_FILE.exists():
        return []

    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_expenses(expenses):
    """Expenses ko JSON file me save karega."""
    with open(DATA_FILE, "w") as file:
        json.dump(expenses, file, indent=4)