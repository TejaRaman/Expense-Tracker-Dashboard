# Budget & Expense Tracker Dashboard

An interactive web application built with Python, Streamlit, Pandas, and Plotly for analyzing departmental budgets, tracking actual spending, calculating variances, and logging new expenses in real time.

## Overview

This application transforms an Excel-based financial dataset (`Budget_Spending_Data.xlsx`) into a dynamic, browser-based analytics dashboard. Users can filter records across months and departments, monitor key financial metrics, inspect spending trends, and append new expense entries directly from the interface.

## Features

- **Interactive Filtering:** Filter records dynamically by Month and Department using sidebar multiselect controls.
- **Live KPI Metrics:** Automatically computes and displays Total Budgeted Amount, Total Actual Spending, and Total Variance based on active filters.
- **Interactive Visualizations:**
  - **Actual Spending by Month:** Chronological vertical bar chart (Jan–Dec) built with Plotly Express.
  - **Actual Spending by Department:** Sorted horizontal bar chart comparing departmental expenditure.
- **Real-Time Expense Logging:** Built-in sidebar form to submit new entries, automatically compute variance, persist updates to `Budget_Spending_Data.xlsx`, and refresh the dashboard immediately.
- **Performance Optimization & Theming:** Implements `@st.cache_data` for efficient data loading and a custom dark theme configured via `.streamlit/config.toml`.

## Tech Stack

- **Language:** Python 3
- **Web Framework:** Streamlit
- **Data Processing:** Pandas, OpenPyXL
- **Data Visualization:** Plotly Express

## Project Structure

```text
Expense-Tracker-Dashboard/
├── .streamlit/
│   └── config.toml
├── app.py
├── Budget_Spending_Data.xlsx
├── requirements.txt
└── README.md
