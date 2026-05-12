import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# =========================
# DATABASE
# =========================

conn = sqlite3.connect("shop.db", check_same_thread=False)
c = conn.cursor()

# Create table income
c.execute("""
CREATE TABLE IF NOT EXISTS income(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT,
    qty INTEGER,
    price REAL,
    total REAL,
    date TEXT
)
""")

# Create table expense
c.execute("""
CREATE TABLE IF NOT EXISTS expense(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item TEXT,
    amount REAL,
    date TEXT
)
""")

conn.commit()

# =========================
# UI
# =========================

st.set_page_config(page_title="BBQ Shop", layout="wide")

st.title("🍢 ລະບົບລາຍຮັບ-ລາຍຈ່າຍ ຮ້ານປິ້ງຈີນ")

menu = st.sidebar.selectbox(
    "ເມນູ",
    ["Dashboard", "ບັນທຶກລາຍຮັບ", "ບັນທຶກລາຍຈ່າຍ"]
)

# =========================
# DASHBOARD
# =========================

if menu == "Dashboard":

    income_df = pd.read_sql_query("SELECT * FROM income", conn)
    expense_df = pd.read_sql_query("SELECT * FROM expense", conn)

    total_income = income_df["total"].sum() if not income_df.empty else 0
    total_expense = expense_df["amount"].sum() if not expense_df.empty else 0
    profit = total_income - total_expense

    col1, col2, col3 = st.columns(3)

    col1.metric("💰 ລາຍຮັບ", f"{total_income:,.0f} ກີບ")
    col2.metric("💸 ລາຍຈ່າຍ", f"{total_expense:,.0f} ກີບ")
    col3.metric("📈 ກຳໄລ", f"{profit:,.0f} ກີບ")

    st.subheader("📋 ລາຍຮັບ")
    st.dataframe(income_df)

    st.subheader("📋 ລາຍຈ່າຍ")
    st.dataframe(expense_df)

# =========================
# INCOME
# =========================

elif menu == "ບັນທຶກລາຍຮັບ":

    st.subheader("➕ ເພີ່ມລາຍຮັບ")

    item = st.text_input("ຊື່ສິນຄ້າ")
    qty = st.number_input("ຈຳນວນ", min_value=1)
    price = st.number_input("ລາຄາ", min_value=0)

    total = qty * price

    st.info(f"ລວມ = {total:,.0f} ກີບ")

    if st.button("ບັນທຶກລາຍຮັບ"):

        c.execute("""
        INSERT INTO income(item, qty, price, total, date)
        VALUES (?, ?, ?, ?, ?)
        """, (
            item,
            qty,
            price,
            total,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        st.success("✅ ບັນທຶກສຳເລັດ")

# =========================
# EXPENSE
# =========================

elif menu == "ບັນທຶກລາຍຈ່າຍ":

    st.subheader("➖ ເພີ່ມລາຍຈ່າຍ")

    item = st.text_input("ລາຍການ")
    amount = st.number_input("ຈຳນວນເງິນ", min_value=0)

    if st.button("ບັນທຶກລາຍຈ່າຍ"):

        c.execute("""
        INSERT INTO expense(item, amount, date)
        VALUES (?, ?, ?)
        """, (
            item,
            amount,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        conn.commit()

        st.success("✅ ບັນທຶກສຳເລັດ")