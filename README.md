# PyAnalytics - Python Expense Tracker

## About the Project
PyAnalytics is a Python project that reads expense records from a CSV file and summarizes spending information.

## Features
- Read expense records from a CSV file.
- Display all expenses.
- Calculate total expenses.
- Calculate category-wise expenses.
- Find the biggest expense.
- Interactive menu with five options.

## Technologies Used
- Python
- CSV Module
- Dictionaries
- Functions
- Loops

## Project Structure
PyAnalytics/
├── data/
│   └── expenses.csv
├── main.py
└── README.md

## How to Run
1. Install Python.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Run the following command:

py main.py

## Author
Janani Jothimariappan

## Internship Project
SkillMe - Python Engineer Internship, Week 1


## Week 2 – PyAnalytics: Local Automation & Data Processing Hub

### Features Implemented

- Refactored the project using Object-Oriented Programming (OOP).
- Created Expense and ExpenseTracker classes.
- Separated code into main.py, tracker.py and storage.py.
- Added CSV data cleaning to skip invalid rows.
- Added new expense functionality.
- Implemented expense searching by description.
- Added JSON export functionality.
- Implemented expense calculations:
  - Total expenses
  - Category-wise expenses
  - Biggest expense

### Technologies Used
- Python
- CSV
- JSON
- Object-Oriented Programming (OOP)

## Week 3 – Save to SQLite and Handle Errors

### Features Added

- Replaced CSV storage with an SQLite database.
- Created an expenses table using Python's sqlite3 module.
- Added expense insertion and retrieval using SQL queries.
- Implemented category-wise expense totals using GROUP BY.
- Added CSV import functionality with duplicate handling.
- Implemented command-line arguments using argparse.
- Added import, summary and add subcommands.
- Implemented monthly expense filtering using --month.
- Added error handling for missing files, invalid inputs and incorrect data.
- Used parameterized SQL queries to prevent SQL injection.

### Commands

**Import CSV data:**
```bash
py main.py import data/expenses.csv
```

**View expense summary:**
```bash
py main.py summary
```

**Add an expense:**
```bash
py main.py add --date 2026-12-30 --category Food --description Lunch --amount 150
```

**View monthly summary:**
```bash
py main.py summary --month 2026-12
```

**View available commands:**
```bash
py main.py --help
```

### Technologies Used

- Python
- SQLite
- sqlite3
- argparse
- CSV


