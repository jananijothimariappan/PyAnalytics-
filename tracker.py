
import db


class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date
        self.category = category
        self.description = description
        self.amount = float(amount)

    def __str__(self):
        return (
            f"{self.date} | {self.category} | "
            f"{self.description} | Rs.{self.amount:.2f}"
        )


class ExpenseTracker:

    def __init__(self):
        db.create_table()

    def add_expense(self, expense):
        return db.add_expense(
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        )

    def get_all_expenses(self):
        rows = db.get_all()

        return [
            Expense(date, category, description, amount)
            for expense_id, date, category, description, amount in rows
        ]

    def get_category_totals(self, month=None):
        return db.totals_by_category(month)

    def get_biggest_expense(self):
        expenses = self.get_all_expenses()

        if not expenses:
            return None

        return max(expenses, key=lambda expense: expense.amount)

    def import_csv(self, path):
        return db.import_csv(path)
