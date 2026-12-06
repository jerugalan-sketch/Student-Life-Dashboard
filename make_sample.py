import csv
import random
from datetime import date, timedelta
from pathlib import Path

random.seed(42)  # same practice data every time
OUTPUT = Path(__file__).parent / "sample_expenses.csv"
ITEMS = {"food": (3, 12), "fare": (1, 4), "snacks": (1, 6), "books": (10, 40), "load": (2, 8)}

today = date.today()
this_monday = today - timedelta(days=today.weekday())

rows = []
for weeks_ago in range(10, 0, -1):  # ten finished weeks
    monday = this_monday - timedelta(days=7 * weeks_ago)
    for day in range(7):
        for _ in range(random.randint(1, 3)):
            item = random.choice(list(ITEMS))
            low, high = ITEMS[item]
            # spending creeps up a little each week so there is a trend to find
            amount = round(random.uniform(low, high) * (1 + 0.04 * (10 - weeks_ago)), 2)
            rows.append({"date": (monday + timedelta(days=day)).isoformat(), "item": item, "amount": amount})

with open(OUTPUT, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["date", "item", "amount"])
    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} practice expenses to {OUTPUT.name}. Your real expenses.csv was not touched.")
