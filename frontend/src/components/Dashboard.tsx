import salesData from "../data/sales_data.json";
import { Filters, SalesRecord } from "../types";
import { aggregateByCategory, aggregateByMonth, calculateKpis, filterSales } from "../utils/dataTransform";
import { D3CustomChart } from "./D3CustomChart";
import { FilterPanel } from "./FilterPanel";
import { KpiCards } from "./KpiCards";
import { PlotlyChart } from "./PlotlyChart";
import { VegaLiteChart } from "./VegaLiteChart";
import { useMemo, useState } from "react";

const records = salesData as SalesRecord[];

export function Dashboard() {
  const [filters, setFilters] = useState<Filters>({ region: "All", department: "All", category: "All" });
  const [selectedCategory, setSelectedCategory] = useState<string | null>(null);

  const filteredRecords = useMemo(() => filterSales(records, filters), [filters]);
  const monthly = useMemo(() => aggregateByMonth(filteredRecords), [filteredRecords]);
  const categories = useMemo(() => aggregateByCategory(filteredRecords), [filteredRecords]);
  const visibleRecords = selectedCategory
    ? filteredRecords.filter((record) => record.category === selectedCategory)
    : filteredRecords;
  const kpis = calculateKpis(visibleRecords);

  return (
    <main className="app-shell">
      <section className="page-header">
        <div>
          <p className="eyebrow">Business Performance Data Visualization PoC</p>
          <h1>Interactive dashboard prototype for revenue, operations, and customer metrics</h1>
        </div>
        <FilterPanel records={records} filters={filters} onChange={setFilters} />
      </section>

      <KpiCards summary={kpis} />

      <section className="dashboard-grid">
        <VegaLiteChart data={monthly} />
        <PlotlyChart data={visibleRecords} />
        <D3CustomChart data={categories} selectedCategory={selectedCategory} onSelectCategory={setSelectedCategory} />
      </section>
    </main>
  );
}
