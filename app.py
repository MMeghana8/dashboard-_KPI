import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales KPI Dashboard",
    layout="wide"
)

st.title("📊 Sales KPI Dashboard")

df = pd.read_csv("sales_data.csv")

total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Orders"].sum()
avg_sales = df["Sales"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", total_orders)
col4.metric("Average Sales", f"₹{avg_sales:,.0f}")

st.divider()

sales_chart = px.line(
    df,
    x="Date",
    y="Sales",
    markers=True,
    title="Sales Trend"
)

profit_chart = px.bar(
    df,
    x="Date",
    y="Profit",
    title="Profit Trend"
)

orders_chart = px.pie(
    df,
    values="Orders",
    names="Date",
    title="Orders Distribution"
)

st.plotly_chart(sales_chart, use_container_width=True)
st.plotly_chart(profit_chart, use_container_width=True)
st.plotly_chart(orders_chart, use_container_width=True)