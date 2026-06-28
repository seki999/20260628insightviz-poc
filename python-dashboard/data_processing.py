from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


def load_sales_data(path: Path | None = None) -> pd.DataFrame:
    """Load, type, and clean CSV sales data for dashboard use."""
    csv_path = path or DATA_DIR / "sales_data.csv"
    df = pd.read_csv(csv_path, parse_dates=["date"])

    # Numeric coercion protects the app from accidental CSV edits.
    numeric_columns = ["sales", "quantity", "discount", "profit", "satisfaction_score", "delivery_days"]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df["discount"] = df["discount"].fillna(df["discount"].median())
    df["satisfaction_score"] = df["satisfaction_score"].fillna(df["satisfaction_score"].median())
    df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()
    df["profit_margin"] = (df["profit"] / df["sales"]).fillna(0)
    return df


def load_json_data(filename: str) -> list[dict]:
    with (DATA_DIR / filename).open(encoding="utf-8") as file:
        return json.load(file)


def filter_sales(
    df: pd.DataFrame,
    date_range: tuple[pd.Timestamp, pd.Timestamp],
    regions: list[str],
    departments: list[str],
    categories: list[str],
) -> pd.DataFrame:
    start, end = date_range
    mask = (
        df["date"].between(start, end)
        & df["region"].isin(regions)
        & df["department"].isin(departments)
        & df["category"].isin(categories)
    )
    return df.loc[mask].copy()


def calculate_kpis(df: pd.DataFrame) -> dict[str, float]:
    """Return headline KPIs used by both cards and interview talking points."""
    total_sales = float(df["sales"].sum())
    total_profit = float(df["profit"].sum())
    orders = int(df["order_id"].nunique())
    customers = int(df["customer_id"].nunique())
    average_order_value = total_sales / orders if orders else 0

    monthly = df.groupby("month")["sales"].sum().sort_index()
    if len(monthly) >= 2 and monthly.iloc[-2] != 0:
        growth_rate = (monthly.iloc[-1] - monthly.iloc[-2]) / monthly.iloc[-2]
    else:
        growth_rate = 0

    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "orders": orders,
        "customers": customers,
        "average_order_value": average_order_value,
        "growth_rate": float(growth_rate),
        "profit_margin": total_profit / total_sales if total_sales else 0,
    }


def monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby("month", as_index=False)
        .agg(sales=("sales", "sum"), profit=("profit", "sum"), orders=("order_id", "count"))
        .sort_values("month")
    )


def category_region_summary(df: pd.DataFrame) -> pd.DataFrame:
    return (
        df.groupby(["region", "category"], as_index=False)
        .agg(sales=("sales", "sum"), profit=("profit", "sum"), avg_satisfaction=("satisfaction_score", "mean"))
        .sort_values("sales", ascending=False)
    )
