import csv

def load_expenses(path):
    expenses = []

    with open(path, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)

    return expenses
data = load_expenses("data/expenses.csv")


def total_spent(expenses):
    total = 0

    for expense in expenses:
        total += expense["amount"]

    return total

def totals_by_category(expenses):
    category_totals = {}

    for expense in expenses:
        category = expense["category"]
        amount = expense["amount"]

        if category in category_totals:
            category_totals[category] += amount
        else:
            category_totals[category] = amount

    return category_totals


def biggest_expense(expenses):
    biggest = expenses[0]

    for expense in expenses:
        if expense["amount"] > biggest["amount"]:
            biggest = expense

    return biggest

def show_menu():
    print("\n===== EXPENSE TRACKER =====")
    print("1. Show all expenses")
    print("2. Show total expenses")
    print("3. Show category-wise expenses")
    print("4. Show biggest expense")
    print("5. Exit")


while True:
    show_menu()

    choice = input("\nEnter your choice (1-5): ")

    
    if choice == "1":
        print("\n{:<12} {:<15} {:>10}".format(
            "CATEGORY", "DESCRIPTION", "AMOUNT"
        ))

        for expense in data:
            print(f"{expense['category']:<12} {expense['description']:<15} {expense['amount']:>10.2f}")
    elif choice == "2":
        print("Total expenses:", total_spent(data))

    elif choice == "3":
        category_data = totals_by_category(data)

        for category, amount in category_data.items():
            print(category, ":", amount)

    elif choice == "4":
        biggest = biggest_expense(data)

        print("Category:", biggest["category"])
        print("Description:", biggest["description"])
        print("Amount:", biggest["amount"])

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 5.")
