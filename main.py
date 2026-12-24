from storage import load_expenses, save_expense, export_to_json
from tracker import Expense, ExpenseTracker

FILE_PATH = "data/expenses.csv"
JSON_FILE_PATH = "data/expenses.json"

# Load expenses
data, skipped_rows = load_expenses(FILE_PATH)

# Create tracker
tracker = ExpenseTracker()

for row in data:
    expense = Expense(
        row["category"],
        row["description"],
        row["amount"],
        row["date"]
    )
    tracker.add_expense(expense)

print("Skipped invalid rows:", skipped_rows)


def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Show all expenses")
    print("2. Show total expenses")
    print("3. Show category-wise expenses")
    print("4. Show biggest expense")
    print("5. Add new expense")
    print("6. Search expenses")
    print("7. Export expenses to JSON")
    print("8. Exit")


while True:
    show_menu()

    choice = input("\nEnter your choice (1-8): ")

    if choice == "1":
        print("\n{:<12} {:<15} {:>10}".format(
            "CATEGORY", "DESCRIPTION", "AMOUNT"
        ))

        for expense in tracker.expenses:
            print(
                f"{expense.category:<12} "
                f"{expense.description:<15} "
                f"{expense.amount:>10.2f}"
            )

    elif choice == "2":
        print("Total expenses:", tracker.get_total())

    elif choice == "3":
        category_data = tracker.get_category_totals()

        for category, amount in category_data.items():
            print(category, ":", amount)

    elif choice == "4":
        biggest = tracker.get_biggest_expense()

        if biggest:
            print("Category:", biggest.category)
            print("Description:", biggest.description)
            print("Amount:", biggest.amount)
        else:
            print("No expenses available.")

    elif choice == "5":
        date = input("Enter date: ")
        category = input("Enter category: ")
        description = input("Enter description: ")

        try:
            amount = float(input("Enter amount: "))

            expense = Expense(category, description, amount, date)

            tracker.add_expense(expense)
            save_expense(FILE_PATH, expense)

            print("Expense added successfully!")

        except ValueError:
            print("Invalid amount. Please enter a number.")

    elif choice == "6":
        keyword = input("Enter description to search: ")

        results = tracker.search_expenses(keyword)

        if results:
            print("\nSearch Results:")

            for expense in results:
                print(
                    expense.category,
                    "|", expense.description,
                    "|", expense.amount
                )
        else:
            print("No matching expenses found.")

    elif choice == "7":
        export_to_json(
            JSON_FILE_PATH,
            [expense.__dict__ for expense in tracker.expenses]
        )
        print("Expenses exported to JSON successfully.")

    elif choice == "8":
        print("Exiting the program.")
        break

    else:
        print("Invalid choice. Please enter a number between 1 and 8.")
