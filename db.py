
import sqlite3
import csv
import os


DB_NAME = "expenses.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn


def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT NOT NULL,
            amount REAL NOT NULL,
            UNIQUE(date, category, description, amount)
        )
    """)

    conn.commit()
    conn.close()


def add_expense(date, category, description, amount):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT OR IGNORE INTO expenses
            (date, category, description, amount)
            VALUES (?, ?, ?, ?)
        """, (date, category, description, amount))

        conn.commit()
        return cursor.rowcount == 1

    finally:
        conn.close()


def get_all():
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            SELECT id, date, category, description, amount
            FROM expenses
            ORDER BY id
        """)

        return cursor.fetchall()

    finally:
        conn.close()


def totals_by_category(month=None):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        if month:
            cursor.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY category
            """, (month + "%",))
        else:
            cursor.execute("""
                SELECT category, SUM(amount)
                FROM expenses
                GROUP BY category
                ORDER BY category
            """)

        return cursor.fetchall()

    finally:
        conn.close()


def import_csv(path):
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File not found: {path}")

    imported = 0
    skipped = 0

    required_columns = {
        "date", "category", "description", "amount"
    }

    with open(path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not required_columns.issubset(
            set(reader.fieldnames)
        ):
            raise ValueError(
                "CSV must contain date, category, description and amount columns."
            )

        for row in reader:
            try:
                date = row["date"].strip()
                category = row["category"].strip()
                description = row["description"].strip()
                amount = float(row["amount"])

                if not date or not category or not description:
                    skipped += 1
                    continue

                if amount <= 0:
                    skipped += 1
                    continue

                if add_expense(date, category, description, amount):
                    imported += 1
                else:
                    skipped += 1

            except (ValueError, TypeError, AttributeError):
                skipped += 1

    return imported, skipped
