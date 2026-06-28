// CSV / JSON から読み込む注文単位のデータ構造。
export interface SalesRecord {
  order_id: string;
  date: string;
  region: string;
  department: string;
  category: string;
  customer_id: string;
  customer_segment: string;
  sales: number;
  quantity: number;
  discount: number;
  profit: number;
  satisfaction_score: number;
  delivery_days: number;
}

// UI のフィルター状態。All は全件表示を表す。
export interface Filters {
  region: string;
  department: string;
  category: string;
}

// KPI カードに表示する集計済み指標。
export interface KpiSummary {
  totalSales: number;
  totalProfit: number;
  customers: number;
  orders: number;
  averageOrderValue: number;
  profitMargin: number;
}
