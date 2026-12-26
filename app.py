import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Configure the Streamlit page
st.set_page_config(
    page_title="Budget & Spending Dashboard",
    page_icon=":bar_chart:",
    layout="wide"
)

# 2. Load the Excel data into a Pandas DataFrame
@st.cache_data
def get_data_from_excel():
    df = pd.read_excel(
        io="Budget_Spending_Data.xlsx",
        engine="openpyxl",
        sheet_name="Budget_Spending_Data",
        usecols="A:E",
    )
    return df

df = get_data_from_excel()


# --- SIDEBAR ---
st.sidebar.header("Please Filter Here:")

month = st.sidebar.multiselect(
    "Select the Month:",
    options=df["Month"].unique(),
    default=df["Month"].unique()
)

department = st.sidebar.multiselect(
    "Select the Department:",
    options=df["Department"].unique(),
    default=df["Department"].unique()
)

# Filter the DataFrame based on user selection
df_selection = df.query(
    "Month == @month & Department == @department"
)

# --- MAINPAGE ---
st.title(":bar_chart: Budget & Spending Dashboard")
st.markdown("##")

# TOP KPIs
total_budget = int(df_selection["Budgeted Amount"].sum())
total_spending = int(df_selection["Actual Spending"].sum())
total_variance = int(df_selection["Variance"].sum())

left_column, middle_column, right_column = st.columns(3)

with left_column:
    st.subheader("Total Budgeted:")
    st.subheader(f"₹ {total_budget:,}")

with middle_column:
    st.subheader("Total Actual Spending:")
    st.subheader(f"₹ {total_spending:,}")

with right_column:
    st.subheader("Total Variance:")
    st.subheader(f"₹ {total_variance:,}")

st.markdown("---")

# --- CHART 1: SPENDING BY DEPARTMENT (BAR CHART) ---
spending_by_department = (
    df_selection.groupby(by=["Department"])[["Actual Spending"]].sum().sort_values(by="Actual Spending")
)

fig_department_spending = px.bar(
    spending_by_department,
    x="Actual Spending",
    y=spending_by_department.index,
    orientation="h",
    title="<b>Actual Spending by Department</b>",
    color_discrete_sequence=["#FF2929"] * len(spending_by_department),
    template="plotly_white",
)
fig_department_spending.update_layout(
    plot_bgcolor="rgba(0,0,0,0)",
    xaxis=(dict(showgrid=False))
)

# --- CHART 2: SPENDING BY MONTH (BAR CHART) ---
month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
spending_by_month = (
    df_selection.groupby(by=["Month"])[["Actual Spending"]].sum().reindex(month_order).dropna()
)

fig_month_spending = px.bar(
    spending_by_month,
    x=spending_by_month.index,
    y="Actual Spending",
    title="<b>Actual Spending by Month</b>",
    color_discrete_sequence=["#0083B8"] * len(spending_by_month),
    template="plotly_white",
)
fig_month_spending.update_layout(
    xaxis=dict(tickmode="linear"),
    plot_bgcolor="rgba(0,0,0,0)",
    yaxis=(dict(showgrid=False)),
)

# --- DISPLAY CHARTS SIDE BY SIDE ---
left_column, right_column = st.columns(2)
left_column.plotly_chart(fig_month_spending, use_container_width=True)
right_column.plotly_chart(fig_department_spending, use_container_width=True)

# --- HIDE STREAMLIT STYLE ---
# hide_st_style = """
#             <style>
#             #MainMenu {visibility: hidden;}
#             footer {visibility: hidden;}
#             header {visibility: hidden;}
#             </style>
#             """
# st.markdown(hide_st_style, unsafe_allow_html=True)
# --- SIDEBAR: ADD NEW EXPENSE FORM (v2) ---
st.sidebar.markdown("---")
with st.sidebar.expander("Add New Expense"):
    with st.form("add_expense_form", clear_on_submit=True):
        new_month = st.selectbox(
            "Month:",
            options=["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        )
        new_department = st.selectbox(
            "Department:",
            options=df["Department"].unique()
        )
        new_budget = st.number_input("Budgeted Amount:", min_value=0, step=100)
        new_spending = st.number_input("Actual Spending:", min_value=0, step=100)

        submitted = st.form_submit_button("Save Entry")

        if submitted:
            new_variance = new_spending - new_budget
            new_row = pd.DataFrame([{
                "Month": new_month,
                "Department": new_department,
                "Budgeted Amount": int(new_budget),
                "Actual Spending": int(new_spending),
                "Variance": int(new_variance),
            }])

            updated_df = pd.concat([df, new_row], ignore_index=True)
            updated_df.to_excel(
                "Budget_Spending_Data.xlsx",
                sheet_name="Budget_Spending_Data",
                index=False
            )

            st.cache_data.clear()
            st.success("Expense added!")
            st.rerun()


# Display the filtered DataFrame
st.dataframe(df_selection)
