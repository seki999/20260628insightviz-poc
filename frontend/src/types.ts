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

export interface Filters {
  region: string;
  department: string;
  category: string;
}

export interface KpiSummary {
  totalSales: number;
  totalProfit: number;
  customers: number;
  orders: number;
  averageOrderValue: number;
  profitMargin: number;
}
