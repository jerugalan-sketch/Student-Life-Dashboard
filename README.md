# Student Life Dashboard

A beginner-friendly Python project that tracks my expenses and turns them into summaries, charts, a web dashboard, weekly reports and a simple spending prediction. I built it step by step to learn how programming works.

## What it can do

| File | What it does |
|---|---|
| `Main.py` | Command-line expense tracker: add, list, summarize, chart and delete expenses |
| `app.py` | Web dashboard (Streamlit) with totals, charts, a table and a delete button |
| `report.py` | Writes a weekly spending report to a text file in the `reports` folder |
| `predict.py` | Predicts weekly spending from past weeks with scikit-learn |
| `make_sample.py` | Creates practice data in `sample_expenses.csv` for trying out the prediction |

All of the programs share one data file, `expenses.csv`, so an expense added in one place shows up in the others.

## Requirements

- Python 3.11 or newer
- The packages in `requirements.txt`: pandas, matplotlib, streamlit and scikit-learn

## Setup

1. Download or clone this repository and open the folder in VS Code or PyCharm.
2. Create and activate a virtual environment:

   **Windows (PowerShell)**
   ```
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **Mac or Linux**
   ```
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the packages:
   ```
   python -m pip install -r requirements.txt
   ```

## How to use it

### Command-line tracker

```
python Main.py
```

Menu options:

1. Add an expense (item name and amount; today's date is saved automatically)
2. List all expenses
3. Show a summary (total, average, biggest expense, spending by item and by week)
4. Show charts (also saved as `charts.png`)
5. Delete an expense by its number
6. Quit

### Web dashboard

```
python -m streamlit run app.py
```

Your browser opens the dashboard. Stop it with Ctrl+C in the terminal.

### Weekly report

```
python report.py
python report.py --last-week
```

The report is saved in the `reports` folder, for example `reports/week-2026-11-30.txt`. Weeks run from Monday to Sunday.

### Spending prediction

The prediction needs at least four finished weeks of expenses. To try it with practice data first:

```
python make_sample.py
python predict.py --file sample_expenses.csv
```

When your own `expenses.csv` has enough weeks, run:

```
python predict.py
```

The prediction is a straight line fitted through past weekly totals. It is a rough estimate and can't know about one-off events like exams or birthdays.

## Data format

Expenses are stored in `expenses.csv`:

```
date,item,amount
2026-12-01,Food,50.00
2026-12-02,Fare,13.50
```

Older files without a `date` column still work. Their rows are treated as today's date.

`expenses.csv`, `sample_expenses.csv`, `charts.png` and the `reports` folder are listed in `.gitignore`, so personal data and generated files are not uploaded to GitHub.

## What I learned

- Variables, lists, dictionaries, loops and functions
- Handling bad input with `try` and `except`
- Reading and writing CSV files
- Summaries and grouping with pandas
- Charts with matplotlib
- A web app with Streamlit
- Dates and file paths with `datetime` and `pathlib`
- A basic machine learning model with scikit-learn

## Ideas for next steps

- Combine the report and prediction into the main menu
- Add automated tests with pytest
- Store the data in SQLite instead of a CSV file
- Add expense categories and a monthly budget
