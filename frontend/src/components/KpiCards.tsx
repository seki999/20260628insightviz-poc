import { KpiSummary } from "../types";

interface KpiCardsProps {
  summary: KpiSummary;
}

const currency = new Intl.NumberFormat("en-US", { style: "currency", currency: "USD", maximumFractionDigits: 0 });
const percent = new Intl.NumberFormat("en-US", { style: "percent", maximumFractionDigits: 1 });

export function KpiCards({ summary }: KpiCardsProps) {
  // 表示項目を配列化し、カード UI の追加・削除をしやすくする。
  const cards = [
    { label: "Total sales", value: currency.format(summary.totalSales) },
    { label: "Profit", value: currency.format(summary.totalProfit) },
    { label: "Customers", value: summary.customers.toLocaleString() },
    { label: "Avg order value", value: currency.format(summary.averageOrderValue) },
    { label: "Profit margin", value: percent.format(summary.profitMargin) },
  ];

  return (
    <section className="kpi-grid" aria-label="Key performance indicators">
      {cards.map((card) => (
        <article className="kpi-card" key={card.label}>
          <span>{card.label}</span>
          <strong>{card.value}</strong>
        </article>
      ))}
    </section>
  );
}
