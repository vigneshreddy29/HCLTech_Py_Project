# Project 4: Smart Expense Tracker and Monthly Report
import math
import sqlite3
from pathlib import Path
from datetime import datetime
import pandas as pd
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUTPUT = BASE / "outputs"

CATEGORIES = {
    "income": ["salary", "pocket money", "other"],
    "expense": ["food", "travel", "rent", "books", "shopping", "bills", "other"],
}


class Transaction:
    def __init__(self, date, type, category, amount, description=""):
        type = str(type).strip().lower()
        category = str(category).strip().lower()

        try:
            d = datetime.strptime(str(date).strip(), "%Y-%m-%d")
        except ValueError:
            raise ValueError("Invalid date, use YYYY-MM-DD")
        if type not in CATEGORIES:
            raise ValueError("Type must be income or expense")
        if category not in CATEGORIES[type]:
            raise ValueError("Unknown category. Choose from: "
                             + ", ".join(CATEGORIES[type]))
        try:
            amount = float(amount)
        except (ValueError, TypeError):
            raise ValueError("Amount must be a number")
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be greater than zero")

        self.date = d.strftime("%Y-%m-%d")
        self.type = type
        self.category = category
        self.amount = amount
        self.description = str(description).strip()

    def values(self):
        return [self.date, self.type, self.category, self.amount, self.description]


def connect(db_name=DATA / "expenses.db"):
    conn = sqlite3.connect(db_name)
    conn.execute("""CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, type TEXT,
        category TEXT, amount REAL, description TEXT)""")
    return conn


def add_transaction(conn, t):
    conn.execute("""INSERT INTO transactions
        (date, type, category, amount, description) VALUES (?,?,?,?,?)""", t.values())
    conn.commit()


def edit_transaction(conn, tid, t):
    cur = conn.execute("""UPDATE transactions SET date=?, type=?, category=?,
        amount=?, description=? WHERE id=?""", t.values() + [tid])
    conn.commit()
    if cur.rowcount == 0:
        raise ValueError("Transaction not found")


def delete_transaction(conn, tid):
    cur = conn.execute("DELETE FROM transactions WHERE id=?", [tid])
    conn.commit()
    if cur.rowcount == 0:
        raise ValueError("Transaction not found")


def get_data(conn):
    return pd.read_sql("SELECT * FROM transactions ORDER BY date, id", conn)


def import_csv(conn, file_name):
    try:
        data = pd.read_csv(file_name, dtype=str, keep_default_na=False)
    except (OSError, ValueError) as e:
        print("Cannot read CSV:", e)
        return 0

    needed = ["date", "type", "category", "amount", "description"]
    if not set(needed).issubset(data.columns):
        print("The file must have these columns:", ", ".join(needed))
        return 0

    count = 0
    for i, row in data.iterrows():
        try:
            t = Transaction(*[row[col] for col in needed])
        except ValueError as e:
            print("Line", i + 2, "skipped:", e)
            continue
        found = conn.execute("""SELECT id FROM transactions WHERE date=? AND type=?
            AND category=? AND amount=? AND description=?""", t.values()).fetchone()
        if found:
            print("Line", i + 2, "skipped: already saved")
        else:
            add_transaction(conn, t)
            count += 1
    return count


def month_data(df, month):
    return df[df["date"].str.startswith(month + "-")]


def monthly_summary(df, month):
    data = month_data(df, month)
    income = data[data["type"] == "income"]["amount"].sum()
    expenses = data[data["type"] == "expense"]["amount"]
    by_category = data[data["type"] == "expense"].groupby("category")["amount"].sum()
    return income, expenses.sum(), income - expenses.sum(), by_category


def make_report(df, month):
    if month_data(df, month).empty:
        return "No transactions found for " + month
    income, expense, balance, by_category = monthly_summary(df, month)
    lines = [f"MONTHLY REPORT - {month}", "-" * 30,
             f"Income  : {income:10.2f}",
             f"Expenses: {expense:10.2f}",
             f"Balance : {balance:10.2f}",
             "\nCategory-wise spending"]
    for category, amount in by_category.sort_values(ascending=False).items():
        lines.append(f"{category:<10}{amount:10.2f}")
    return "\n".join(lines)


def show_chart(totals, title, filename, trend=False):
    if totals.empty:
        print("No expenses found")
        return
    plt.figure(figsize=(7, 4))
    if trend:
        plt.plot(totals.index, totals.values, marker="o")
    else:
        plt.bar(totals.index, totals.values)
    plt.title(title)
    plt.ylabel("Amount")
    plt.ylim(bottom=0)
    plt.tight_layout()
    plt.savefig(OUTPUT / filename)
    plt.show()
    plt.close()


def category_chart(df, month):
    show_chart(monthly_summary(df, month)[3],
               "Category-wise Spending - " + month, "category_chart.png")


def trend_chart(df):
    expenses = df[df["type"] == "expense"]
    totals = expenses.groupby(expenses["date"].str[:7])["amount"].sum()
    show_chart(totals, "Monthly Spending Trend", "trend_chart.png", trend=True)


def input_transaction():
    date = input("Date (YYYY-MM-DD): ")
    type = input("Type (income/expense): ").strip().lower()
    if type in CATEGORIES:
        print("Categories:", ", ".join(CATEGORIES[type]))
    category = input("Category: ")
    amount = input("Amount: ")
    description = input("Description: ")
    return Transaction(date, type, category, amount, description)


def input_id():
    value = input("Transaction ID: ").strip()
    if not value.isdecimal():
        raise ValueError("ID must be a number")
    return int(value)


def input_month():
    value = input("Month (YYYY-MM): ").strip()
    try:
        return datetime.strptime(value, "%Y-%m").strftime("%Y-%m")
    except ValueError:
        raise ValueError("Invalid month, use YYYY-MM")


def main():
    DATA.mkdir(exist_ok=True)
    OUTPUT.mkdir(exist_ok=True)
    conn = connect()
    while True:
        print("""
===== Expense Tracker =====
1. Add transaction
2. View transactions
3. Edit transaction
4. Delete transaction
5. Import from CSV
6. Export to CSV
7. Monthly report
8. Category chart
9. Spending trend chart
0. Exit""")
        choice = input("Enter choice: ").strip()

        try:
            if choice == "1":
                add_transaction(conn, input_transaction())
                print("Transaction added")
            elif choice == "2":
                df = get_data(conn)
                print("No transactions found" if df.empty else df.to_string(index=False))
            elif choice == "3":
                tid = input_id()
                if not conn.execute("SELECT id FROM transactions WHERE id=?", [tid]).fetchone():
                    print("Transaction not found")
                else:
                    edit_transaction(conn, tid, input_transaction())
                    print("Transaction updated")
            elif choice == "4":
                delete_transaction(conn, input_id())
                print("Transaction deleted")
            elif choice == "5":
                file_name = input("CSV file name (Enter for sample): ").strip() or DATA / "transactions.csv"
                print(import_csv(conn, file_name), "transactions imported")
            elif choice == "6":
                get_data(conn).drop(columns="id").to_csv(OUTPUT / "export.csv", index=False)
                print("Saved to outputs/export.csv")
            elif choice == "7":
                month = input_month()
                report = make_report(get_data(conn), month)
                print(report)
                (OUTPUT / "monthly_report.txt").write_text(report + "\n", encoding="utf-8")
            elif choice == "8":
                category_chart(get_data(conn), input_month())
            elif choice == "9":
                trend_chart(get_data(conn))
            elif choice == "0":
                break
            else:
                print("Invalid choice")
        except (ValueError, OSError, sqlite3.Error) as e:
            print("Error:", e)
    conn.close()


if __name__ == "__main__":
    main()
