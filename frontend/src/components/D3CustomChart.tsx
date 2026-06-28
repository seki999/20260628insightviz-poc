import * as d3 from "d3";
import { useEffect, useMemo, useRef } from "react";

interface CategorySummary {
  category: string;
  sales: number;
  profit: number;
  orders: number;
}

interface D3CustomChartProps {
  data: CategorySummary[];
  selectedCategory: string | null;
  onSelectCategory: (category: string | null) => void;
}

export function D3CustomChart({ data, selectedCategory, onSelectCategory }: D3CustomChartProps) {
  const ref = useRef<SVGSVGElement | null>(null);
  const tooltipRef = useRef<HTMLDivElement | null>(null);

  // 売上が大きいカテゴリから並べることで、棒グラフの比較をしやすくする。
  const sortedData = useMemo(() => [...data].sort((a, b) => b.sales - a.sales), [data]);

  useEffect(() => {
    const svg = d3.select(ref.current);
    const tooltip = d3.select(tooltipRef.current);
    const width = 760;
    const height = 360;
    const margin = { top: 20, right: 32, bottom: 52, left: 72 };

    // React の再描画と D3 の直接 DOM 操作が衝突しないよう、描画前に SVG を初期化する。
    svg.selectAll("*").remove();
    svg.attr("viewBox", `0 0 ${width} ${height}`).attr("role", "img");

    // D3 の scale を使い、データ値を SVG 座標と色に変換する。
    const x = d3
      .scaleBand()
      .domain(sortedData.map((item) => item.category))
      .range([margin.left, width - margin.right])
      .padding(0.22);
    const y = d3
      .scaleLinear()
      .domain([0, d3.max(sortedData, (item) => item.sales) ?? 0])
      .nice()
      .range([height - margin.bottom, margin.top]);
    const color = d3.scaleOrdinal<string>().domain(sortedData.map((item) => item.category)).range(d3.schemeTableau10);

    // 軸は D3 の axis helper で生成し、業務ダッシュボードとして読みやすい目盛りにする。
    svg
      .append("g")
      .attr("transform", `translate(0,${height - margin.bottom})`)
      .call(d3.axisBottom(x))
      .selectAll("text")
      .attr("font-size", 12);
    svg.append("g").attr("transform", `translate(${margin.left},0)`).call(d3.axisLeft(y).ticks(5).tickFormat(d3.format("$.2s")));

    // 棒グラフ本体。クリックされたカテゴリ以外は淡色にし、選択状態を視覚化する。
    svg
      .selectAll("rect")
      .data(sortedData, (item: unknown) => (item as CategorySummary).category)
      .join("rect")
      .attr("x", (item) => x(item.category) ?? 0)
      .attr("y", (item) => y(item.sales))
      .attr("width", x.bandwidth())
      .attr("height", (item) => height - margin.bottom - y(item.sales))
      .attr("rx", 4)
      .attr("fill", (item) => (selectedCategory && item.category !== selectedCategory ? "#cbd5e1" : color(item.category)))
      .attr("tabIndex", 0)
      .style("cursor", "pointer")
      .on("pointermove", (event, item) => {
        // SVG 内ではなく HTML tooltip を使い、hover 情報を読みやすく表示する。
        tooltip
          .style("opacity", "1")
          .style("left", `${event.offsetX + 16}px`)
          .style("top", `${event.offsetY - 8}px`)
          .html(`<strong>${item.category}</strong><br/>Sales: ${d3.format("$,.0f")(item.sales)}<br/>Orders: ${item.orders}`);
      })
      .on("pointerleave", () => tooltip.style("opacity", "0"))
      // 同じカテゴリを再クリックした場合は選択解除し、全体表示に戻す。
      .on("click", (_event, item) => onSelectCategory(selectedCategory === item.category ? null : item.category));
  }, [onSelectCategory, selectedCategory, sortedData]);

  return (
    <article className="chart-panel wide">
      <div className="panel-heading">
        <h2>D3 category performance</h2>
        <span>Hover and click bars</span>
      </div>
      <div className="d3-wrap">
        <svg ref={ref} />
        <div ref={tooltipRef} className="chart-tooltip" />
      </div>
    </article>
  );
}
