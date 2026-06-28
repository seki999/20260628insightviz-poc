import createPlotlyComponent from "react-plotly.js/factory";
import Plotly from "plotly.js-dist-min";
import { SalesRecord } from "../types";

const Plot = createPlotlyComponent(Plotly);

export function PlotlyChart({ data }: { data: SalesRecord[] }) {
  return (
    <article className="chart-panel">
      <div className="panel-heading">
        <h2>Plotly order exploration</h2>
        <span>Interactive scatter</span>
      </div>
      <Plot
        data={[
          {
            x: data.map((record) => record.sales),
            y: data.map((record) => record.profit),
            text: data.map((record) => `${record.order_id}<br>${record.region}<br>${record.category}`),
            mode: "markers",
            type: "scatter",
            marker: {
              size: data.map((record) => Math.max(7, Math.sqrt(record.quantity) * 5)),
              color: data.map((record) => record.satisfaction_score),
              colorscale: "Viridis",
              showscale: true,
            },
            hovertemplate: "%{text}<br>Sales: $%{x:,.0f}<br>Profit: $%{y:,.0f}<extra></extra>",
          },
        ]}
        layout={{
          autosize: true,
          height: 360,
          margin: { t: 12, r: 12, b: 48, l: 64 },
          xaxis: { title: { text: "Sales" } },
          yaxis: { title: { text: "Profit" } },
          paper_bgcolor: "rgba(0,0,0,0)",
          plot_bgcolor: "rgba(0,0,0,0)",
        }}
        config={{ displayModeBar: true, responsive: true }}
        style={{ width: "100%" }}
      />
    </article>
  );
}
