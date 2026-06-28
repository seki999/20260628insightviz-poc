import { Filters, KpiSummary, SalesRecord } from "../types";

export function filterSales(records: SalesRecord[], filters: Filters): SalesRecord[] {
  // 各フィルターが All の場合は、その軸では絞り込まない。
  return records.filter((record) => {
    const regionMatch = filters.region === "All" || record.region === filters.region;
    const departmentMatch = filters.department === "All" || record.department === filters.department;
    const categoryMatch = filters.category === "All" || record.category === filters.category;
    return regionMatch && departmentMatch && categoryMatch;
  });
}

export function calculateKpis(records: SalesRecord[]): KpiSummary {
  // ダッシュボード上部のカードに表示する主要 KPI をクライアント側で再計算する。
  const totalSales = sum(records, "sales");
  const totalProfit = sum(records, "profit");
  const orders = records.length;
  const customers = new Set(records.map((record) => record.customer_id)).size;

  return {
    totalSales,
    totalProfit,
    customers,
    orders,
    averageOrderValue: orders ? totalSales / orders : 0,
    profitMargin: totalSales ? totalProfit / totalSales : 0,
  };
}

export function aggregateByMonth(records: SalesRecord[]) {
  // Vega-Lite の時系列チャートで扱いやすいよう、YYYY-MM-01 単位に集約する。
  const monthly = new Map<string, { month: string; sales: number; profit: number; orders: number }>();

  records.forEach((record) => {
    const month = record.date.slice(0, 7) + "-01";
    const current = monthly.get(month) ?? { month, sales: 0, profit: 0, orders: 0 };
    current.sales += record.sales;
    current.profit += record.profit;
    current.orders += 1;
    monthly.set(month, current);
  });

  return Array.from(monthly.values()).sort((a, b) => a.month.localeCompare(b.month));
}

export function aggregateByCategory(records: SalesRecord[]) {
  // D3 のカテゴリ別棒グラフ向けに、売上・利益・注文件数をカテゴリ単位で集計する。
  const categories = new Map<string, { category: string; sales: number; profit: number; orders: number }>();

  records.forEach((record) => {
    const current = categories.get(record.category) ?? { category: record.category, sales: 0, profit: 0, orders: 0 };
    current.sales += record.sales;
    current.profit += record.profit;
    current.orders += 1;
    categories.set(record.category, current);
  });

  return Array.from(categories.values());
}

function sum(records: SalesRecord[], key: "sales" | "profit") {
  // KPI 計算で繰り返し使う単純合計を小さな関数に分ける。
  return records.reduce((total, record) => total + record[key], 0);
}
