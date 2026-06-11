import streamlit as st
import pandas as pd
from report import generate_report
import os

st.set_page_config(page_title="Sales Report Generator", layout="wide")
st.title("Sales Report Generator")

st.markdown("Click the button below to generate a full HTML sales report.")

if st.button("Generate Report"):
    generate_report("report.html")
    with open("report.html", "r", encoding="utf-8") as f:
        html_content = f.read()

    st.success("Report generated successfully.")
    st.download_button(
        label="Download Report",
        data=html_content,
        file_name="sales_report.html",
        mime="text/html"
    )