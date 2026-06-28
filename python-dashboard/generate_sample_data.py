from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
FRONTEND_DATA_DIR = ROOT / "frontend" / "src" / "data"


def generate_sales_data(seed: int = 42) -> pd.DataFrame:
    """分析デモで使いやすい、業務データ風の売上レコードを生成する。"""
    rng = np.random.default_rng(seed)

    # ダッシュボードで期間フィルターや月次推移を確認できるよう、2年分の日次データを用意する。
    dates = pd.date_range("2024-01-01", "2025-12-31", freq="D")
    regions = ["North America", "Europe", "Japan", "APAC", "Latin America"]
    departments = ["Sales", "Marketing", "Customer Success", "Operations", "Product"]
    categories = ["Software", "Services", "Training", "Support", "Hardware"]
    segments = ["Enterprise", "Mid-Market", "SMB", "Strategic"]

    rows: list[dict[str, object]] = []
    customer_count = 360

    for order_id in range(1, 1801):
        # 地域・カテゴリ・顧客セグメントに偏りを持たせ、集計チャートで差が見えるデータにする。
        date = rng.choice(dates)
        region = rng.choice(regions, p=[0.30, 0.22, 0.16, 0.22, 0.10])
        department = rng.choice(departments)
        category = rng.choice(categories, p=[0.38, 0.24, 0.13, 0.18, 0.07])
        segment = rng.choice(segments, p=[0.20, 0.34, 0.34, 0.12])

        # カテゴリ、地域、顧客規模、四半期末効果を掛け合わせて、現実味のある売上分布を作る。
        base_sales = {
            "Software": 4200,
            "Services": 2800,
            "Training": 900,
            "Support": 1300,
            "Hardware": 2400,
        }[category]
        region_multiplier = {
            "North America": 1.22,
            "Europe": 1.10,
            "Japan": 1.05,
            "APAC": 0.96,
            "Latin America": 0.82,
        }[region]
        segment_multiplier = {
            "Enterprise": 1.85,
            "Mid-Market": 1.15,
            "SMB": 0.62,
            "Strategic": 2.25,
        }[segment]
        month_factor = 1 + ((pd.Timestamp(date).month in [3, 6, 9, 12]) * 0.16)

        # 利益や配送日数も同時に生成し、売上以外の業務指標を可視化できるようにする。
        sales = max(180, rng.normal(base_sales * region_multiplier * segment_multiplier * month_factor, 650))
        quantity = max(1, int(rng.normal(sales / 900, 2.5)))
        discount = float(np.clip(rng.normal(0.08, 0.045), 0, 0.24))
        cost = sales * float(np.clip(rng.normal(0.58, 0.08), 0.38, 0.82))
        profit = sales * (1 - discount) - cost

        rows.append(
            {
                "order_id": f"ORD-{order_id:05d}",
                "date": pd.Timestamp(date).strftime("%Y-%m-%d"),
                "region": region,
                "department": department,
                "category": category,
                "customer_id": f"CUST-{rng.integers(1, customer_count + 1):04d}",
                "customer_segment": segment,
                "sales": round(float(sales), 2),
                "quantity": quantity,
                "discount": round(discount, 3),
                "profit": round(float(profit), 2),
                "satisfaction_score": round(float(np.clip(rng.normal(82, 9), 45, 100)), 1),
                "delivery_days": int(np.clip(rng.normal(5.2, 2.1), 1, 16)),
            }
        )

    df = pd.DataFrame(rows).sort_values("date")

    # データクレンジング処理を見せるため、少量の欠損値を意図的に混ぜる。
    missing_idx = rng.choice(df.index, size=18, replace=False)
    df.loc[missing_idx[:9], "satisfaction_score"] = np.nan
    df.loc[missing_idx[9:], "discount"] = np.nan
    return df


def generate_kpi_data(sales_df: pd.DataFrame) -> list[dict[str, object]]:
    """月次 KPI の JSON サンプルを作成する。"""
    # 月単位に丸めて、売上・利益・顧客数などをダッシュボード向けに集計する。
    monthly = (
        sales_df.assign(month=lambda frame: pd.to_datetime(frame["date"]).dt.to_period("M").astype(str))
        .groupby("month", as_index=False)
        .agg(
            revenue=("sales", "sum"),
            profit=("profit", "sum"),
            orders=("order_id", "count"),
            customers=("customer_id", "nunique"),
            avg_satisfaction=("satisfaction_score", "mean"),
            avg_delivery_days=("delivery_days", "mean"),
        )
    )
    # 売上順位に応じた疑似コンバージョン率を追加し、KPI JSON に分析余地を持たせる。
    monthly["conversion_rate"] = np.clip(0.19 + monthly["revenue"].rank(pct=True) * 0.09, 0.16, 0.32)
    return monthly.round(3).to_dict(orient="records")


def generate_customer_segments(sales_df: pd.DataFrame) -> list[dict[str, object]]:
    """顧客セグメント別の集計 JSON サンプルを作成する。"""
    segment_summary = (
        sales_df.groupby("customer_segment", as_index=False)
        .agg(
            revenue=("sales", "sum"),
            profit=("profit", "sum"),
            customers=("customer_id", "nunique"),
            orders=("order_id", "count"),
            satisfaction=("satisfaction_score", "mean"),
        )
        .sort_values("revenue", ascending=False)
    )
    # セグメントの比較説明に使えるよう、保持率の疑似指標を付与する。
    segment_summary["retention_rate"] = [0.91, 0.86, 0.79, 0.83]
    return segment_summary.round(3).to_dict(orient="records")


def main() -> None:
    # Python ダッシュボード用と React フロントエンド用の両方にデータを書き出す。
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    FRONTEND_DATA_DIR.mkdir(parents=True, exist_ok=True)
    sales = generate_sales_data()
    sales.to_csv(DATA_DIR / "sales_data.csv", index=False)

    # JSON は NaN を扱えないため、React 用データでは欠損値を null に変換する。
    frontend_sales = sales.astype(object).where(pd.notna(sales), None)
    (FRONTEND_DATA_DIR / "sales_data.json").write_text(
        json.dumps(frontend_sales.to_dict(orient="records"), indent=2),
        encoding="utf-8",
    )
    (DATA_DIR / "kpi_data.json").write_text(json.dumps(generate_kpi_data(sales), indent=2), encoding="utf-8")
    (DATA_DIR / "customer_segments.json").write_text(
        json.dumps(generate_customer_segments(sales), indent=2), encoding="utf-8"
    )
    print(f"Generated {len(sales):,} sales rows in {DATA_DIR}")


if __name__ == "__main__":
    main()
