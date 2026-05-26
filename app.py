from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# ================= LOAD DATA =================

df = pd.read_csv('cleaned_cafe_data.csv')

# ================= DATE CONVERSION =================

df['Transaction Date'] = pd.to_datetime(
    df['Transaction Date']
)

# ================= MONTH COLUMN =================

df['Month'] = df['Transaction Date'].dt.month_name()

# ================= DEMO HOURS =================
# Remove if you already have time column

import numpy as np

df['Hour'] = np.random.randint(
    8,
    22,
    size=len(df)
)

# ================= DASHBOARD ROUTE =================

@app.route('/')

def dashboard():

    # ================= KPI VALUES =================

    total_revenue = round(
        df['Total Spent'].sum(),
        2
    )

    avg_order = round(
        df['Total Spent'].mean(),
        2
    )

    most_sold_item = (
        df['Item']
        .value_counts()
        .idxmax()
    )

    peak_month = (
        df.groupby('Month')['Total Spent']
        .sum()
        .idxmax()
    )

    peak_hour = (
        df.groupby('Hour')['Total Spent']
        .sum()
        .idxmax()
    )

    # ================= ITEM SALES =================

    item_sales = (
        df['Item']
        .value_counts()
    )

    item_labels = (
        item_sales.index
        .tolist()
    )

    item_values = (
        item_sales.values
        .tolist()
    )

    # ================= TOP 5 ITEMS =================

    top_items = (
        df['Item']
        .value_counts()
        .head(5)
    )

    top_labels = (
        top_items.index
        .tolist()
    )

    top_values = (
        top_items.values
        .tolist()
    )

    # ================= MONTH SALES =================

    month_sales = (
        df.groupby('Month')['Total Spent']
        .sum()
    )

    month_labels = (
        month_sales.index
        .tolist()
    )

    month_values = (
        month_sales.values
        .tolist()
    )

    # ================= HOUR SALES =================

    hour_sales = (
        df.groupby('Hour')['Total Spent']
        .sum()
    )

    hour_labels = (
        hour_sales.index
        .tolist()
    )

    hour_values = (
        hour_sales.values
        .tolist()
    )

    # ================= PAYMENT METHOD =================

    payment_sales = (
        df['Payment Method']
        .value_counts()
    )

    payment_labels = (
        payment_sales.index
        .tolist()
    )

    payment_values = (
        payment_sales.values
        .tolist()
    )

    # ================= DAILY REVENUE =================

    daily_sales = (
        df.groupby('Transaction Date')['Total Spent']
        .sum()
    )

    daily_labels = [
        str(date.date())
        for date in daily_sales.index
    ]

    daily_values = (
        daily_sales.values
        .tolist()
    )

    # ================= BUSINESS INSIGHT =================

    insight = (
        f"{most_sold_item} is the most sold item. "
        f"Peak sales occur during {peak_hour}:00 hours. "
        f"{peak_month} generated the highest revenue."
    )

    # ================= SEND TO HTML =================

    return render_template(

        'index.html',

        total_revenue=total_revenue,

        avg_order=avg_order,

        most_sold_item=most_sold_item,

        peak_month=peak_month,

        peak_hour=peak_hour,

        insight=insight,

        item_labels=item_labels,
        item_values=item_values,

        top_labels=top_labels,
        top_values=top_values,

        month_labels=month_labels,
        month_values=month_values,

        hour_labels=hour_labels,
        hour_values=hour_values,

        payment_labels=payment_labels,
        payment_values=payment_values,

        daily_labels=daily_labels,
        daily_values=daily_values
    )

# ================= RUN APP =================

if __name__ == '__main__':

    app.run(debug=True)