import csv
from datetime import date
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

DATA_FILE = Path(__file__).parent / "expenses.csv"


def load_expenses():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return [
            {
                "date": row.get("date") or date.today().isoformat(),
                "item": row["item"],
                "amount": float(row["amount"]),
            }
            for row in reader
        ]


def save_expenses(records):
    with open(DATA_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["date", "item", "amount"])
        writer.writeheader()
        writer.writerows(records)


def list_expenses(records):
    if not records:
        print("No expenses yet.")
        return
    for position, e in enumerate(records, start=1):
        print(f"{position}. {e['date']}  {e['item']}: {e['amount']:.2f}")


def show_summary(records):
    if not records:
        print("No expenses yet.")
        return

    table = pd.DataFrame(records)
    table["date"] = pd.to_datetime(table["date"])
    table["item"] = table["item"].str.lower()

    print(f"\nNumber of expenses: {len(table)}")
    print(f"Total spent: {table['amount'].sum():.2f}")
    print(f"Average expense: {table['amount'].mean():.2f}")
    print(f"Biggest expense: {table['amount'].max():.2f}")

    by_item = table.groupby("item")["amount"].sum().sort_values(ascending=False)
    print("\nSpending by item:")
    print(by_item.to_string(float_format="{:.2f}".format))

    by_week = table.groupby(table["date"].dt.to_period("W"))["amount"].sum()
    print("\nSpending by week:")
    print(by_week.to_string(float_format="{:.2f}".format))


def show_charts(records):
    if not records:
        print("No expenses yet.")
        return

    table = pd.DataFrame(records)
    table["date"] = pd.to_datetime(table["date"])
    table["item"] = table["item"].str.lower()

    by_item = table.groupby("item")["amount"].sum().sort_values(ascending=False)
    by_day = table.groupby(table["date"].dt.strftime("%b %d"), sort=False)["amount"].sum()

    fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4.5))

    left.bar(by_item.index, by_item.values, color="#4C78A8")
    left.set_title("Spending by item")
    left.set_ylabel("Amount")
    left.tick_params(axis="x", rotation=45)

    right.plot(by_day.index, by_day.values, marker="o", color="#F58518")
    right.set_title("Spending per day")
    right.set_ylabel("Amount")
    right.tick_params(axis="x", rotation=45)

    fig.tight_layout()
    fig.savefig(Path(__file__).parent / "charts.png", dpi=150)
    print("Saved charts.png in your project folder.")
    plt.show()


expenses = load_expenses()

while True:
    choice = input("\n1) Add expense  2) List expenses  3) Summary  4) Charts  5) Delete  6) Quit: ")

    if choice == "1":
        item = input("What did you buy? ").strip()
        if not item:
            print("Item name can't be empty.")
            continue

        try:
            amount = round(float(input("How much? ")), 2)
        except ValueError:
            print("Please enter a number, like 50 or 49.75.")
            continue

        if amount <= 0:
            print("Amount must be greater than 0.")
            continue

        expenses.append({"date": date.today().isoformat(), "item": item, "amount": amount})
        save_expenses(expenses)
        print(f"Added {item}: {amount:.2f}")

    elif choice == "2":
        list_expenses(expenses)

    elif choice == "3":
        show_summary(expenses)

    elif choice == "4":
        show_charts(expenses)

    elif choice == "5":
        list_expenses(expenses)
        if not expenses:
            continue

        try:
            number = int(input("Number to delete: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if not 1 <= number <= len(expenses):
            print("There's no expense with that number.")
            continue

        removed = expenses.pop(number - 1)
        save_expenses(expenses)
        print(f"Deleted {removed['item']}.")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Please choose 1, 2, 3, 4, 5, or 6.")