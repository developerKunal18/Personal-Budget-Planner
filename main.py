from datetime import datetime

from budget_manager import BudgetManager
from reports import BudgetReports

manager = BudgetManager()
reports = BudgetReports(manager)


def get_amount(prompt, allow_zero=False):
    while True:
        try:
            amount = float(input(prompt))

            if amount < 0 or (amount == 0 and not allow_zero):
                print("Please enter a valid positive amount.")
                continue

            return round(amount, 2)

        except ValueError:
            print("Please enter a valid number.")


def get_date():
    while True:
        date = input("Enter date (YYYY-MM-DD): ").strip()

        try:
            datetime.strptime(date, "%Y-%m-%d")
            return date
        except ValueError:
            print("Invalid date format.")


def get_month():
    while True:
        month = input("Enter month (YYYY-MM): ").strip()

        try:
            datetime.strptime(month, "%Y-%m")
            return month
        except ValueError:
            print("Invalid month. Use YYYY-MM.")


def get_category():
    print("\nAvailable Categories:")

    for index, category in enumerate(manager.CATEGORIES, start=1):
        print(f"{index}. {category}")

    try:
        choice = int(input("Select category: "))

        if 1 <= choice <= len(manager.CATEGORIES):
            return manager.CATEGORIES[choice - 1]

        print("Invalid category selection.")

    except ValueError:
        print("Please enter a valid number.")

    return None


def add_income():
    print("\n========== ADD INCOME ==========")

    description = input("Income description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    amount = get_amount("Income amount: ")
    date = get_date()

    manager.add_income(description, amount, date)


def add_expense():
    print("\n========== ADD EXPENSE ==========")

    description = input("Expense description: ").strip()

    if not description:
        print("Description cannot be empty.")
        return

    amount = get_amount("Expense amount: ")
    category = get_category()

    if category is None:
        return

    date = get_date()

    manager.add_expense(description, amount, category, date)


def set_monthly_budget():
    print("\n========== SET MONTHLY BUDGET ==========")

    category = get_category()

    if category is None:
        return

    amount = get_amount("Enter budget amount: ")
    month = get_month()

    manager.set_budget(category, amount, month)


def search_transactions():
    keyword = input("Enter search keyword: ").strip()

    if keyword:
        manager.search_transactions(keyword)
    else:
        print("Search keyword cannot be empty.")


def delete_transaction():
    try:
        transaction_id = int(input("Enter transaction ID: "))
    except ValueError:
        print("Invalid transaction ID.")
        return

    confirmation = input(
        "Are you sure you want to delete this transaction? (yes/no): "
    ).strip().lower()

    if confirmation == "yes":
        manager.delete_transaction(transaction_id)
    else:
        print("Deletion cancelled.")


def main():
    while True:
        print("\n" + "=" * 45)
        print("          PERSONAL BUDGET PLANNER")
        print("=" * 45)

        print("1. Add Income")
        print("2. Add Expense")
        print("3. View All Transactions")
        print("4. View Monthly Transactions")
        print("5. Set Monthly Budget")
        print("6. View Budget Status")
        print("7. Monthly Financial Report")
        print("8. Yearly Financial Report")
        print("9. Search Transactions")
        print("10. Delete Transaction")
        print("11. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_income()

        elif choice == "2":
            add_expense()

        elif choice == "3":
            manager.view_transactions()

        elif choice == "4":
            month = get_month()
            manager.view_transactions(month)

        elif choice == "5":
            set_monthly_budget()

        elif choice == "6":
            month = get_month()
            manager.show_budgets(month)

        elif choice == "7":
            month = get_month()
            reports.monthly_report(month)

        elif choice == "8":
            year = input("Enter year (YYYY): ").strip()

            if len(year) == 4 and year.isdigit():
                reports.yearly_report(year)
            else:
                print("Please enter a valid four-digit year.")

        elif choice == "9":
            search_transactions()

        elif choice == "10":
            delete_transaction()

        elif choice == "11":
            print("\nThank you for using Personal Budget Planner!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()
