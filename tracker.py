class Expense:
    def __init__(self, category, description, amount, date):
        self.date = date
        self.category = category
        self.description = description
        self.amount = amount

    def __str__(self):
        return f"Expense(date='{self.date}', category='{self.category}', description='{self.description}', amount={self.amount})"
expense1 = Expense("Food", "Lunch", 150, "2026-12-23")
print(expense1)
class ExpenseTracker:
    def __init__(self):
        self.expenses = []
    def add_expense(self, expense):
        self.expenses.append(expense)
    def get_total(self):
        return sum(expense.amount for expense in self.expenses)
    def get_category_totals(self):
        category_totals = {}

        for expense in self.expenses:
            category = expense.category
            category_totals[category] = category_totals.get(category, 0) + expense.amount

        return category_totals
    def get_biggest_expense(self):
        if not self.expenses:
            return None
        return max(self.expenses, key=lambda expense: expense.amount)
    def search_expenses(self, keyword):
        results = []

        for expense in self.expenses:
            if keyword.lower() in expense.description.lower():
                results.append(expense)

        return results
    