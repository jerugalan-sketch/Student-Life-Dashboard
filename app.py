from pathlib import Path

import pandas as pd
import streamlit as st

DATA_FILE = Path(__file__).parent / "expenses.csv"
COLUMNS = ["date", "item", "amount"]


def load_table():
    if not DATA_FILE.exists():
        return pd.DataFrame(columns=COLUMNS)
    table = pd.read_csv(DATA_FILE)
    if "date" not in table.columns:
        table["date"] = pd.Timestamp.today().strftime("%Y-%m-%d")
    table["date"] = pd.to_datetime(table["date"])
    table["amount"] = pd.to_numeric(table["amount"])
    return table[COLUMNS]


def save_table(table):
    to_save = table.copy()
    to_save["date"] = pd.to_datetime(to_save["date"]).dt.strftime("%Y-%m-%d")
    to_save.to_csv(DATA_FILE, index=False)


st.set_page_config(page_title="Student Life Dashboard", page_icon="💸")
st.title("Student Life Dashboard")

table = load_table()

# ---- Add an expense ----
with st.form("add_expense", clear_on_submit=True):
    item = st.text_input("What did you buy?")
    amount = st.number_input("How much?", min_value=0.0, step=1.0, format="%.2f")
    submitted = st.form_submit_button("Add expense")

if submitted:
    if not item.strip():
        st.error("Item name can't be empty.")
    elif amount <= 0:
        st.error("Amount must be greater than 0.")
    else:
        new_row = pd.DataFrame(
            [{"date": pd.Timestamp.today().normalize(), "item": item.strip(), "amount": round(amount, 2)}]
        )
        table = new_row if table.empty else pd.concat([table, new_row], ignore_index=True)
        save_table(table)
        st.success(f"Added {item.strip()}: {amount:.2f}")

if table.empty:
    st.info("No expenses yet. Add your first one above.")
    st.stop()

# ---- Summary numbers ----
st.subheader("Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Total spent", f"{table['amount'].sum():.2f}")
col2.metric("Average expense", f"{table['amount'].mean():.2f}")
col3.metric("Biggest expense", f"{table['amount'].max():.2f}")

# ---- Charts ----
st.subheader("Spending by item")
by_item = (
    table.assign(item=table["item"].str.lower())
    .groupby("item")["amount"]
    .sum()
    .sort_values(ascending=False)
)
st.bar_chart(by_item)

st.subheader("Spending per day")
by_day = table.groupby(table["date"].dt.date)["amount"].sum()
st.line_chart(by_day)

# ---- All expenses and delete ----
st.subheader("All expenses")
shown = table.copy()
shown["date"] = shown["date"].dt.strftime("%Y-%m-%d")
shown.index = range(1, len(shown) + 1)
st.dataframe(shown)

number = st.number_input("Number to delete", min_value=1, max_value=len(table), step=1)
if st.button("Delete expense"):
    table = table.drop(table.index[int(number) - 1])
    save_table(table)
    st.rerun()