/// <reference types="vite/client" />

// react-plotly.js の factory 入口は型定義が不足しているため、PoC 内で最小限の型を補う。
declare module "react-plotly.js/factory" {
  import type { ComponentType } from "react";
  import type { PlotParams } from "react-plotly.js";

  export default function createPlotlyComponent(plotly: unknown): ComponentType<PlotParams>;
}

// plotly.js-dist-min は軽量に読み込むための配布版。factory に渡す用途なので unknown として扱う。
declare module "plotly.js-dist-min" {
  const Plotly: unknown;
  export default Plotly;
}
