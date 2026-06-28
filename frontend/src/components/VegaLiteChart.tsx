import { VegaEmbed } from "react-vega";
import { useEffect, useRef, useState } from "react";
import type { VisualizationSpec } from "vega-embed";

interface MonthlyPoint {
  month: string;
  sales: number;
  profit: number;
  orders: number;
}

export function VegaLiteChart({ data }: { data: MonthlyPoint[] }) {
  const panelRef = useRef<HTMLElement | null>(null);
  const [chartWidth, setChartWidth] = useState(640);

  useEffect(() => {
    if (!panelRef.current) {
      return;
    }

    const updateWidth = () => {
      const width = panelRef.current?.getBoundingClientRect().width ?? 0;
      setChartWidth(Math.max(320, Math.floor(width - 36)));
    };

    updateWidth();
    const observer = new ResizeObserver(updateWidth);
    observer.observe(panelRef.current);
    return () => observer.disconnect();
  }, []);

  const spec: VisualizationSpec = {
    width: chartWidth,
    height: 320,
    data: { values: data },
    mark: { type: "line", point: true, tooltip: true },
    encoding: {
      x: { field: "month", type: "temporal", title: "Month" },
      y: { field: "sales", type: "quantitative", title: "Revenue" },
      color: { value: "#2563eb" },
      tooltip: [
        { field: "month", type: "temporal", title: "Month" },
        { field: "sales", type: "quantitative", title: "Revenue", format: "$,.0f" },
        { field: "profit", type: "quantitative", title: "Profit", format: "$,.0f" },
        { field: "orders", type: "quantitative", title: "Orders" },
      ],
    },
  };

  return (
    <article className="chart-panel wide" ref={panelRef}>
      <div className="panel-heading">
        <h2>Vega-Lite revenue trend</h2>
        <span>Declarative chart</span>
      </div>
      <VegaEmbed spec={spec} options={{ actions: false }} />
    </article>
  );
}
