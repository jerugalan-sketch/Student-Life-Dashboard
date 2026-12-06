import sys
from datetime import date, timedelta
from pathlib import Path

import pandas as pd

BASE_DIR = Path(__file__).parent
DATA_FILE = BASE_DIR / "expenses.csv"
REPORT_DIR = BASE_DIR / "reports"


def load_table():
    if not DATA_FILE.exists():
        return pd.DataFrame(columns=["date", "item", "amount"])
    table = pd.read_csv(DATA_FILE)
    if "date" not in table.columns:
        table["date"] = date.today().isoformat()
    table["date"] = pd.to_datetime(table["date"]).dt.date
    table["amount"] = pd.to_numeric(table["amount"])
    table["item"] = table["item"].str.lower()
    return table


def week_total(table, start):
    end = start + timedelta(days=6)
    in_week = (table["date"] >= start) & (table["date"] <= end)
    return table.loc[in_week, "amount"].sum()


def build_report(table, start):
    end = start + timedelta(days=6)
    in_week = (table["date"] >= start) & (table["date"] <= end)
    week = table[in_week]

    lines = [
        "WEEKLY EXPENSE REPORT",
        f"Week: {start:%b %d, %Y} to {end:%b %d, %Y}",
        f"Generated: {date.today():%b %d, %Y}",
        "=" * 40,
    ]

    if week.empty:
        lines.append("No expenses recorded this week.")
        return "\n".join(lines) + "\n"

    total = week["amount"].sum()
    biggest = week.loc[week["amount"].idxmax()]
    last_week_total = week_total(table, start - timedelta(days=7))

    lines += [
        f"Total spent:      {total:.2f}",
        f"Number of items:  {len(week)}",
        f"Average expense:  {week['amount'].mean():.2f}",
        f"Biggest expense:  {biggest['amount']:.2f} ({biggest['item']}, {biggest['date']:%b %d})",
    ]

    if last_week_total > 0:
        change = (total - last_week_total) / last_week_total * 100
        direction = "more" if change >= 0 else "less"
        lines.append(
            f"Last week:        {last_week_total:.2f} (you spent {abs(change):.0f}% {direction} this week)"
        )
    else:
        lines.append("Last week:        no data")

    lines += ["", "Spending by item:"]
    by_item = week.groupby("item")["amount"].sum().sort_values(ascending=False)
    for name, amount in by_item.items():
        lines.append(f"  {name:<15} {amount:>9.2f}")

    lines += ["", "Spending by day:"]
    by_day = week.groupby("date")["amount"].sum()
    for offset in range(7):
        day = start + timedelta(days=offset)
        lines.append(f"  {day:%a %b %d}   {by_day.get(day, 0.0):>9.2f}")

    return "\n".join(lines) + "\n"


def main():
    today = date.today()
    this_monday = today - timedelta(days=today.weekday())
    start = this_monday - timedelta(days=7) if "--last-week" in sys.argv else this_monday

    report = build_report(load_table(), start)

    REPORT_DIR.mkdir(exist_ok=True)
    report_file = REPORT_DIR / f"week-{start.isoformat()}.txt"
    report_file.write_text(report, encoding="utf-8")

    print(report)
    print(f"Saved to {report_file}")


if __name__ == "__main__":
    main()