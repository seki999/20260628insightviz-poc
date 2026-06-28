from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"


def load_sales_data(path: Path | None = None) -> pd.DataFrame:
    """ダッシュボードで使う売上 CSV を読み込み、型変換と欠損値処理を行う。"""
    csv_path = path or DATA_DIR / "sales_data.csv"
    df = pd.read_csv(csv_path, parse_dates=["date"])

    # CSV を手で編集した場合にも壊れにくいよう、数値列は明示的に変換する。
    numeric_columns = ["sales", "quantity", "discount", "profit", "satisfaction_score", "delivery_days"]
    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # ダッシュボード表示を止めないため、代表値で補完できる欠損値は中央値で埋める。
    df["discount"] = df["discount"].fillna(df["discount"].median())
    df["satisfaction_score"] = df["satisfaction_score"].fillna(df["satisfaction_score"].median())

    # 月次トレンドと利益率 KPI をすぐに計算できるよう、派生列を追加する。
    df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()
    df["profit_margin"] = (df["profit"] / df["sales"]).fillna(0)
    return df


def load_json_data(filename: str) -> list[dict]:
    """data ディレクトリ内の JSON サンプルを読み込む。"""
    with (DATA_DIR / filename).open(encoding="utf-8") as file:
        return json.load(file)


def filter_sales(
    df: pd.DataFrame,
    date_range: tuple[pd.Timestamp, pd.Timestamp],
    regions: list[str],
    departments: list[str],
    categories: list[str],
) -> pd.DataFrame:
    """サイドバーで選択された条件を pandas の条件式に変換して絞り込む。"""
    start, end = date_range
    mask = (
        df["date"].between(start, end)
        & df["region"].isin(regions)
        & df["department"].isin(departments)
        & df["category"].isin(categories)
    )
    return df.loc[mask].copy()


def calculate_kpis(df: pd.DataFrame) -> dict[str, float]:
    """KPI カードに表示する主要指標を計算する。"""
    total_sales = float(df["sales"].sum())
    total_profit = float(df["profit"].sum())
    orders = int(df["order_id"].nunique())
    customers = int(df["customer_id"].nunique())
    average_order_value = total_sales / orders if orders else 0

    # 最新月と前月を比較し、フィルター後データの月次成長率として表示する。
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
    """月次の売上・利益・注文件数をチャート用に集計する。"""
    return (
        df.groupby("month", as_index=False)
        .agg(sales=("sales", "sum"), profit=("profit", "sum"), orders=("order_id", "count"))
        .sort_values("month")
    )


def category_region_summary(df: pd.DataFrame) -> pd.DataFrame:
    """地域とカテゴリの組み合わせ別に、売上・利益・満足度を集計する。"""
    return (
        df.groupby(["region", "category"], as_index=False)
        .agg(sales=("sales", "sum"), profit=("profit", "sum"), avg_satisfaction=("satisfaction_score", "mean"))
        .sort_values("sales", ascending=False)
    )
