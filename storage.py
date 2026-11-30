import json
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"
DATA_DIR.mkdir(exist_ok=True)

TRANSACTION_FILE = DATA_DIR / "transactions.json"
BUDGET_FILE = DATA_DIR / "budgets.json"


def load_json(file_path):
    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)


def load_transactions():
    return load_json(TRANSACTION_FILE)


def save_transactions(transactions):
    save_json(TRANSACTION_FILE, transactions)


def load_budgets():
    return load_json(BUDGET_FILE)


def save_budgets(budgets):
    save_json(BUDGET_FILE, budgets)
