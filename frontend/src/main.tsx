import React from "react";
import ReactDOM from "react-dom/client";
import App from "./App";
import "./styles.css";

// React アプリの入口。Vite が読み込む root 要素へダッシュボード全体を描画する。
ReactDOM.createRoot(document.getElementById("root") as HTMLElement).render(
  <React.StrictMode>
    <App />
  </React.StrictMode>,
);
