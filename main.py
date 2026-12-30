
import argparse
import sys
from datetime import datetime

from tracker import Expense, ExpenseTracker


def main():

    tracker = ExpenseTracker()

    parser = argparse.ArgumentParser(
        description="PyAnalytics Expense Tracker"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # Import command
    import_parser = subparsers.add_parser(
        "import",
        help="Import expenses from a CSV file"
    )

    import_parser.add_argument("path")

    # Summary command
    summary_parser = subparsers.add_parser(
        "summary",
        help="Display expense summary"
    )

    summary_parser.add_argument(
        "--month",
        help="Filter expenses by month (YYYY-MM)"
    )

    # Add command
    add_parser = subparsers.add_parser(
        "add",
        help="Add a new expense"
    )

    add_parser.add_argument("--date", default=datetime.today().strftime("%Y-%m-%d"))
    add_parser.add_argument("--category", required=True)
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)

    args = parser.parse_args()

    try:

        if args.command == "import":

            imported, skipped = tracker.import_csv(args.path)

            print(f"Successfully imported: {imported}")
            print(f"Skipped rows: {skipped}")

        elif args.command == "summary":

            if args.month:
                try:
                    datetime.strptime(args.month, "%Y-%m")
                except ValueError:
                    raise ValueError(
                        "Month must be in YYYY-MM format."
                    )

            totals = tracker.get_category_totals(args.month)

            if not totals:
                print("No expenses found.")
                return

            print("\nExpense Summary")
            print("-" * 40)

            grand_total = 0

            for category, total in totals:
                print(f"{category}: Rs.{total:.2f}")
                grand_total += total

            print("-" * 40)
            print(f"Total Expenses: Rs.{grand_total:.2f}")

            biggest = tracker.get_biggest_expense()

            if biggest:
                print(
                    f"\nBiggest Expense: {biggest.description} "
                    f"(Rs.{biggest.amount:.2f})"
                )

        elif args.command == "add":

            if args.amount <= 0:
                raise ValueError("Amount must be greater than zero.")

            expense = Expense(
                args.date,
                args.category,
                args.description,
                args.amount
            )

            if tracker.add_expense(expense):
                print("Expense added successfully!")
            else:
                print("This expense already exists.")

    except FileNotFoundError as error:
        print(f"Error: {error}")

    except (ValueError, TypeError) as error:
        print(f"Error: {error}")

    except Exception as error:
        print(f"Unexpected error: {error}")


if __name__ == "__main__":
    main()
