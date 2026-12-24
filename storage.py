import csv 
import json
def load_expenses(file_path):
    expenses = []
    skipped_rows = 0

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                row["amount"] = float(row["amount"])

                if not row["date"] or not row["category"] or not row["description"]:
                    skipped_rows += 1
                    continue

                expenses.append(row)

            except (ValueError, TypeError):
                skipped_rows += 1
                continue

    return expenses,skipped_rows
def save_expense(file_path, expense):
    with open(file_path, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            expense.date,
            expense.category,
            expense.description,
            expense.amount
        ])
def export_to_json(file_path, expenses):
    with open(file_path, "w") as file:
        json.dump(expenses, file, indent=4)