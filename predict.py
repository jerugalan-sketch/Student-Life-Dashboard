import sys
from datetime import date, timedelta
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression

BASE_DIR = Path(__file__).parent
MIN_WEEKS = 4


def get_data_file():
    if "--file" in sys.argv:
        return BASE_DIR / sys.argv[sys.argv.index("--file") + 1]
    return BASE_DIR / "expenses.csv"


def load_table(data_file):
    table = pd.read_csv(data_file)
    if "date" not in table.columns:
        table["date"] = date.today().isoformat()
    table["date"] = pd.to_datetime(table["date"]).dt.normalize()
    table["amount"] = pd.to_numeric(table["amount"])
    return table


def weekly_totals(table):
    """Total spending for each completed Monday-to-Sunday week (empty weeks count as 0)."""
    today = pd.Timestamp.today().normalize()
    this_monday = today - pd.Timedelta(days=today.weekday())

    table = table.copy()
    table["week"] = table["date"] - pd.to_timedelta(table["date"].dt.weekday, unit="D")
    table = table[table["week"] < this_monday]  # leave out the unfinished current week
    if table.empty:
        return pd.Series(dtype=float)

    totals = table.groupby("week")["amount"].sum()
    all_weeks = pd.date_range(totals.index.min(), totals.index.max(), freq="7D")
    return totals.reindex(all_weeks, fill_value=0.0)


def main():
    data_file = get_data_file()
    if not data_file.exists():
        print(f"Couldn't find {data_file.name}.")
        return

    totals = weekly_totals(load_table(data_file))
    if len(totals) < MIN_WEEKS:
        print(f"I need at least {MIN_WEEKS} finished weeks of expenses, and you have {len(totals)}.")
        print("Keep logging, or try the practice data: python make_sample.py, then")
        print("python predict.py --file sample_expenses.csv")
        return

    weeks = totals.index
    X = [[i] for i in range(len(totals))]  # 0, 1, 2, ... one number per week
    y = totals.values

    model = LinearRegression()
    model.fit(X, y)

    next_week_start = weeks[-1] + pd.Timedelta(days=7)
    prediction = max(0.0, float(model.predict([[len(totals)]])[0]))

    today = pd.Timestamp.today().normalize()
    this_monday = today - pd.Timedelta(days=today.weekday())
    if next_week_start == this_monday:
        which = "this week"
    elif next_week_start > this_monday:
        which = "next week"
    else:
        which = "an older week"
    trend = float(model.coef_[0])
    recent_average = float(totals.tail(3).mean())

    print("WEEKLY TOTALS")
    for start, amount in totals.items():
        print(f"  week of {start:%b %d}   {amount:>9.2f}")

    print()
    print(f"Prediction for {which} (week of {next_week_start:%b %d}): {prediction:.2f}")
    print(f"Average of the last 3 weeks: {recent_average:.2f}")
    direction = "up" if trend >= 0 else "down"
    print(f"Trend: spending is going {direction} by about {abs(trend):.2f} per week")
    print()
    print("This is a rough guess from a straight line through your past weeks.")
    print("It can't know about exams, birthdays, or a new phone.")


if __name__ == "__main__":
    main()
