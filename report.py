import pandas as pd
import plotly.express as px
import plotly.io as pio
from jinja2 import Template
from datetime import datetime
import os

def load_data():
    df = pd.read_csv("sales_data.csv", parse_dates=["order_date"])
    df = df[df["status"] == "completed"]
    df["month"] = df["order_date"].dt.to_period("M").astype(str)
    return df

def mom_revenue(df):
    monthly = df.groupby("month")["amount"].sum().reset_index()
    monthly.columns = ["month", "revenue"]
    monthly["prev"] = monthly["revenue"].shift(1)
    monthly["mom_pct"] = ((monthly["revenue"] - monthly["prev"]) / monthly["prev"] * 100).round(2)
    return monthly

def revenue_by_product(df):
    by_product = df.groupby("product")["amount"].sum().reset_index()
    by_product.columns = ["product", "revenue"]
    return by_product

def chart_to_html(fig):
    return pio.to_html(fig, full_html=False, include_plotlyjs="cdn")

def generate_report(output_path="report.html"):
    df = load_data()
    monthly = mom_revenue(df)
    by_product = revenue_by_product(df)

    total_revenue = df["amount"].sum()
    total_orders = len(df)
    avg_order = round(df["amount"].mean(), 2)

    fig1 = px.bar(monthly, x="month", y="revenue", text="mom_pct",
                  title="Monthly Revenue with MoM Change %",
                  labels={"revenue": "Revenue ($)", "month": "Month"})
    fig1.update_traces(texttemplate="%{text}%", textposition="outside")

    fig2 = px.pie(by_product, names="product", values="revenue",
                  title="Revenue Share by Product")

    chart1 = chart_to_html(fig1)
    chart2 = chart_to_html(fig2)

    template_str = """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Sales Report</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; color: #333; }
            h1 { color: #2c3e50; }
            h2 { color: #34495e; margin-top: 40px; }
            .kpi-row { display: flex; gap: 30px; margin: 30px 0; }
            .kpi { background: #f4f6f8; padding: 20px 30px; border-radius: 8px; min-width: 150px; }
            .kpi .value { font-size: 2em; font-weight: bold; color: #2980b9; }
            .kpi .label { font-size: 0.9em; color: #888; margin-top: 5px; }
            .footer { margin-top: 60px; font-size: 0.8em; color: #aaa; }
        </style>
    </head>
    <body>
        <h1>Sales Analytics Report</h1>
        <p>Generated on {{ date }}</p>

        <h2>Key Metrics</h2>
        <div class="kpi-row">
            <div class="kpi">
                <div class="value">${{ total_revenue }}</div>
                <div class="label">Total Revenue</div>
            </div>
            <div class="kpi">
                <div class="value">{{ total_orders }}</div>
                <div class="label">Total Orders</div>
            </div>
            <div class="kpi">
                <div class="value">${{ avg_order }}</div>
                <div class="label">Avg Order Value</div>
            </div>
        </div>

        <h2>Monthly Revenue</h2>
        {{ chart1 }}

        <h2>Revenue by Product</h2>
        {{ chart2 }}

        <div class="footer">This report was automatically generated.</div>
    </body>
    </html>
    """

    template = Template(template_str)
    html = template.render(
        date=datetime.today().strftime("%B %d, %Y"),
        total_revenue=f"{total_revenue:,.2f}",
        total_orders=total_orders,
        avg_order=avg_order,
        chart1=chart1,
        chart2=chart2
    )

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"Report saved: {output_path}")

if __name__ == "__main__":
    generate_report()