from datetime import datetime
from storage import (
    load_transactions,
    save_transactions,
    load_budgets,
    save_budgets
)


class BudgetManager:

    CATEGORIES = [
        "Food",
        "Transport",
        "Shopping",
        "Education",
        "Bills",
        "Health",
        "Entertainment",
        "Other"
    ]

    def __init__(self):
        self.transactions = load_transactions()
        self.budgets = load_budgets()

    def generate_id(self):
        if not self.transactions:
            return 1

        return max(item["id"] for item in self.transactions) + 1

    def add_income(self, description, amount, date):
        self.add_transaction(
            description, amount, "Income", "Income", date
        )

    def add_expense(self, description, amount, category, date):
        if category not in self.CATEGORIES:
            print("Invalid category.")
            return

        self.add_transaction(
            description, amount, "Expense", category, date
        )

    def add_transaction(self, description, amount, kind, category, date):
        transaction = {
            "id": self.generate_id(),
            "description": description,
            "amount": round(amount, 2),
            "type": kind,
            "category": category,
            "date": date
        }

        self.transactions.append(transaction)
        save_transactions(self.transactions)

        print("\nTransaction added successfully!")

    def set_budget(self, category, amount, month):
        if category not in self.CATEGORIES:
            print("Invalid category.")
            return

        for budget in self.budgets:
            if (
                budget["category"] == category
                and budget["month"] == month
            ):
                budget["amount"] = round(amount, 2)
                save_budgets(self.budgets)
                print("\nBudget updated successfully!")
                return

        self.budgets.append({
            "category": category,
            "amount": round(amount, 2),
            "month": month
        })

        save_budgets(self.budgets)
        print("\nBudget created successfully!")

    def get_month_transactions(self, month):
        return [
            item for item in self.transactions
            if item["date"].startswith(month)
        ]

    def calculate_summary(self, month):
        records = self.get_month_transactions(month)

        income = sum(
            item["amount"] for item in records
            if item["type"] == "Income"
        )

        expenses = sum(
            item["amount"] for item in records
            if item["type"] == "Expense"
        )

        return {
            "income": income,
            "expenses": expenses,
            "savings": income - expenses
        }

    def category_expenses(self, month):
        records = self.get_month_transactions(month)

        result = {}

        for category in self.CATEGORIES:
            total = sum(
                item["amount"] for item in records
                if (
                    item["type"] == "Expense"
                    and item["category"] == category
                )
            )

            result[category] = total

        return result

    def show_budgets(self, month):
        expenses = self.category_expenses(month)

        budgets = [
            item for item in self.budgets
            if item["month"] == month
        ]

        if not budgets:
            print("\nNo budgets configured for this month.")
            return

        print("\n========== MONTHLY BUDGET STATUS ==========")

        for budget in budgets:
            spent = expenses.get(budget["category"], 0)
            limit = budget["amount"]
            remaining = limit - spent

            print(f"\nCategory : {budget['category']}")
            print(f"Budget   : ₹{limit:.2f}")
            print(f"Spent    : ₹{spent:.2f}")
            print(f"Remaining: ₹{remaining:.2f}")

            if spent > limit:
                print("Status   : Budget Exceeded")
            elif spent == limit:
                print("Status   : Budget Fully Used")
            else:
                print("Status   : Within Budget")

    def view_transactions(self, month=None):
        records = self.transactions

        if month:
            records = self.get_month_transactions(month)

        if not records:
            print("\nNo transactions found.")
            return

        for item in records:
            print("\n" + "-" * 40)
            print(f"ID          : {item['id']}")
            print(f"Description : {item['description']}")
            print(f"Amount      : ₹{item['amount']:.2f}")
            print(f"Type        : {item['type']}")
            print(f"Category    : {item['category']}")
            print(f"Date        : {item['date']}")

    def search_transactions(self, keyword):
        keyword = keyword.lower()

        results = [
            item for item in self.transactions
            if keyword in item["description"].lower()
            or keyword in item["category"].lower()
        ]

        if not results:
            print("\nNo matching transactions found.")
            return

        for item in results:
            print(
                f"\nID: {item['id']} | "
                f"{item['description']} | "
                f"₹{item['amount']:.2f} | "
                f"{item['category']}"
            )

    def delete_transaction(self, transaction_id):
        transaction = next(
            (
                item for item in self.transactions
                if item["id"] == transaction_id
            ),
            None
        )

        if not transaction:
            print("\nTransaction not found.")
            return

        self.transactions.remove(transaction)
        save_transactions(self.transactions)

        print("\nTransaction deleted successfully!")
