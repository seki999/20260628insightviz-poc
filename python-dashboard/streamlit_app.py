from __future__ import annotations

import sys
from pathlib import Path

import altair as alt
import pandas as pd
import plotly.express as px
import streamlit as st

sys.path.append(str(Path(__file__).resolve().parent))

from data_processing import calculate_kpis, category_region_summary, filter_sales, load_sales_data, monthly_revenue


st.set_page_config(page_title="Business Performance Data Visualization PoC", layout="wide")


@st.cache_data
def get_data() -> pd.DataFrame:
    return load_sales_data()


def format_currency(value: float) -> str:
    return f"${value:,.0f}"


sales_df = get_data()

st.title("Business Performance Data Visualization PoC")
st.caption("Streamlit dashboard using pandas, Plotly, Altair, CSV, and JSON-style business metrics.")

with st.sidebar:
    st.header("Filters")
    min_date = sales_df["date"].min().date()
    max_date = sales_df["date"].max().date()
    selected_dates = st.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
    regions = st.multiselect("Region", sorted(sales_df["region"].unique()), default=sorted(sales_df["region"].unique()))
    departments = st.multiselect(
        "Department", sorted(sales_df["department"].unique()), default=sorted(sales_df["department"].unique())
    )
    categories = st.multiselect("Category", sorted(sales_df["category"].unique()), default=sorted(sales_df["category"].unique()))

if len(selected_dates) != 2:
    st.warning("Please select a start and end date.")
    st.stop()

filtered = filter_sales(
    sales_df,
    (pd.Timestamp(selected_dates[0]), pd.Timestamp(selected_dates[1])),
    regions or sorted(sales_df["region"].unique()),
    departments or sorted(sales_df["department"].unique()),
    categories or sorted(sales_df["category"].unique()),
)

kpis = calculate_kpis(filtered)

metric_cols = st.columns(5)
metric_cols[0].metric("Total Sales", format_currency(kpis["total_sales"]), f"{kpis['growth_rate']:.1%} MoM")
metric_cols[1].metric("Profit", format_currency(kpis["total_profit"]), f"{kpis['profit_margin']:.1%} margin")
metric_cols[2].metric("Avg Order Value", format_currency(kpis["average_order_value"]))
metric_cols[3].metric("Customers", f"{kpis['customers']:,}")
metric_cols[4].metric("Orders", f"{kpis['orders']:,}")

monthly = monthly_revenue(filtered)
summary = category_region_summary(filtered)

left, right = st.columns((1.35, 1))

with left:
    st.subheader("Revenue and Profit Trend")
    trend_fig = px.line(
        monthly,
        x="month",
        y=["sales", "profit"],
        markers=True,
        labels={"value": "USD", "month": "Month", "variable": "Metric"},
    )
    trend_fig.update_layout(hovermode="x unified", legend_title_text="")
    st.plotly_chart(trend_fig, use_container_width=True)

with right:
    st.subheader("Revenue by Region and Category")
    bar_fig = px.bar(
        summary,
        x="sales",
        y="region",
        color="category",
        orientation="h",
        labels={"sales": "Revenue", "region": "Region", "category": "Category"},
    )
    bar_fig.update_layout(yaxis={"categoryorder": "total ascending"}, legend_title_text="")
    st.plotly_chart(bar_fig, use_container_width=True)

st.subheader("Altair Vega-Lite View: Category Profitability")
altair_chart = (
    alt.Chart(summary)
    .mark_circle(opacity=0.82)
    .encode(
        x=alt.X("sales:Q", title="Revenue"),
        y=alt.Y("profit:Q", title="Profit"),
        size=alt.Size("avg_satisfaction:Q", title="Satisfaction"),
        color=alt.Color("category:N", title="Category"),
        tooltip=["region", "category", alt.Tooltip("sales:Q", format="$,.0f"), alt.Tooltip("profit:Q", format="$,.0f")],
    )
    .properties(height=360)
    .interactive()
)
st.altair_chart(altair_chart, use_container_width=True)

st.subheader("Order-Level Exploration")
scatter = px.scatter(
    filtered,
    x="sales",
    y="profit",
    color="customer_segment",
    size="quantity",
    hover_data=["order_id", "region", "department", "category", "satisfaction_score"],
    labels={"sales": "Sales", "profit": "Profit", "customer_segment": "Customer Segment"},
)
st.plotly_chart(scatter, use_container_width=True)

st.subheader("Filtered Data")
st.dataframe(
    filtered.sort_values("date", ascending=False).head(300),
    use_container_width=True,
    hide_index=True,
)
