# アーキテクチャ

## 概要

このプロジェクトは、業務データ可視化 PoC の技術構成を確認しやすいように、シンプルな構成で作っています。一方で、データ生成、CSV / JSON 処理、Python ダッシュボード、React / TypeScript の UI 実装、複数の可視化ライブラリの使い分けを実際に確認できる内容にしています。

## データの流れ

1. `python-dashboard/generate_sample_data.py` が業務データ風のサンプルデータを生成します。
2. 生成された CSV / JSON は `data/` 配下に保存されます。
3. React アプリ用の JSON は `frontend/src/data/sales_data.json` に保存されます。
4. `python-dashboard/data_processing.py` が CSV を読み込み、型変換、欠損値補完、集計、フィルタリングを行います。
5. `python-dashboard/streamlit_app.py` が Streamlit 上で KPI とチャートを表示します。
6. React 側では `frontend/src/utils/dataTransform.ts` がブラウザ上でフィルタリングと集計を行い、各チャートコンポーネントへ渡します。

## Python / Streamlit 側

Streamlit アプリは、分析者向けのダッシュボードとして設計しています。

主な役割:

- CSV データの読み込み
- 数値型への変換
- 欠損値の補完
- 日付、地域、部門、カテゴリによる絞り込み
- KPI の計算
- 月次売上・利益の集計
- Plotly による探索的チャート
- Altair による Vega-Lite ベースのチャート
- フィルター後データのテーブル表示

## React / TypeScript 側

React アプリは、プロダクト UI に近いフロントエンド可視化プロトタイプとして設計しています。

主な役割:

- TypeScript によるデータ型定義
- ダッシュボード全体のレイアウト
- フィルター UI
- KPI カード
- Vega-Lite チャート
- D3.js によるカスタム SVG チャート
- Plotly.js によるインタラクティブ散布図
- フィルターやクリック選択に応じたチャート更新

## コンポーネント構成

- `Dashboard.tsx`: ダッシュボード全体の状態管理とレイアウト
- `FilterPanel.tsx`: 地域、部門、カテゴリのフィルター
- `KpiCards.tsx`: 売上、利益、顧客数などの KPI 表示
- `VegaLiteChart.tsx`: Vega-Lite による月次売上チャート
- `D3CustomChart.tsx`: D3.js によるカテゴリ別売上チャート
- `PlotlyChart.tsx`: Plotly.js による注文レベルの散布図
- `dataTransform.ts`: フィルタリング、KPI 計算、月次集計、カテゴリ集計

## ライブラリの役割

- pandas: データの読み込み、欠損値処理、集計
- Streamlit: Python ダッシュボード UI
- Plotly: 探索的なインタラクティブチャート
- Altair: Python から Vega-Lite 仕様を作る宣言的チャート
- Vega-Lite / react-vega: React 上での宣言的チャート描画
- D3.js: SVG を細かく制御するカスタムチャート
- React / TypeScript: フロントエンド UI の構造化と型安全性

## 設計方針

このプロジェクトでは、過度に複雑なアーキテクチャを避け、PoC として処理の流れを追いやすい構成を優先しています。バックエンド API や認証機能は入れず、可視化 UI とデータ処理の関係を確認しやすい範囲に絞っています。
