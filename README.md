
# Personal Budget Planner

A Python-based application for managing monthly income, expenses, budgets, and savings.

## Features

- Add income records.
- Add expense records.
- Manage expense categories.
- Set monthly spending limits.
- Track category-wise expenses.
- Calculate remaining budget.
- Generate monthly financial reports.
- Generate yearly financial reports.
- Search transactions.
- Delete transactions.
- Calculate total savings.
- Store financial data using JSON.

## Technologies Used

- Python
- JSON
- File Handling
- Object-Oriented Programming
- Date and Time Module

## Project Structure

```text
Personal_Budget_Planner/
│
├── main.py
├── budget_manager.py
├── storage.py
├── reports.py
├── data/
│   ├── transactions.json
│   └── budgets.json
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Personal_Budget_Planner.git
```

### 2. Open the project folder

```bash
cd Personal_Budget_Planner
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 4. Run the application

```bash
python main.py
```

No external packages are required.

## Available Expense Categories

- Food
- Transport
- Shopping
- Education
- Bills
- Health
- Entertainment
- Other

## How to Use

1. Add your monthly income.
2. Add your daily expenses.
3. Select an expense category.
4. Set monthly budgets for different categories.
5. View monthly budget status.
6. Generate monthly financial reports.
7. Generate yearly financial reports.
8. Search or delete transactions.

## Sample Data

```text
Income:
Salary = Rs. 14,000

Expenses:
Food = Rs. 2,000
Transport = Rs. 1,000
Shopping = Rs. 1,500
Bills = Rs. 500

Total Expenses = Rs. 5,000
Remaining Savings = Rs. 9,000
```

## Learning Objectives

- Understand Python OOP concepts.
- Implement CRUD operations.
- Work with JSON files.
- Perform financial calculations.
- Use Python dictionaries and lists.
- Generate monthly and yearly reports.
- Organize a multi-file Python project.

## Future Improvements

- Add a graphical interface using Tkinter.
- Generate PDF financial reports.
- Export transactions to Excel.
- Add interactive charts.
- Add recurring transactions.
- Add monthly expense reminders.
- Develop a Django web version.

## Privacy

Financial records are stored locally. The JSON data files are excluded from Git using `.gitignore`.

## Author

Python Developer

## License

Created for educational and learning purposes.
