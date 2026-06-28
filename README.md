# 業務パフォーマンス データ可視化 PoC

業務データの分析・可視化 UI を検証するための PoC プロジェクトです。売上、部門、地域、顧客セグメント、月次 KPI、オペレーション指標などのサンプルデータを使い、Python ダッシュボードと React / TypeScript フロントエンドの両方でインタラクティブな可視化 UI を実装しています。

## プロジェクト概要

このプロジェクトには、次の 2 つの実行可能なアプリケーションが含まれています。

- Python / Streamlit による分析ダッシュボード
- Vite + React + TypeScript によるフロントエンド可視化プロトタイプ

Streamlit 側では pandas による CSV / JSON 処理、欠損値補完、集計、フィルタリング、KPI 表示、Plotly と Altair によるチャート表示を行います。React 側では TypeScript の型定義、再利用可能なチャートコンポーネント、Vega-Lite、D3.js、Plotly.js を使ったインタラクティブなダッシュボード UI を実装しています。

## 作成目的

このプロジェクトは、CSV / JSON データ処理、KPI 集計、チャート設計、インタラクティブ UI 実装を一つの小さなデモとして確認できるように作成しています。構成はシンプルにしつつ、実装内容は空のサンプルではなく実際に動く PoC としてまとめています。

## 使用技術

- Python
- pandas
- Streamlit
- Altair
- Plotly
- JavaScript ES6+
- TypeScript
- React
- Vite
- Vega / Vega-Lite
- D3.js
- CSV / JSON データ処理
- Observable 風の D3 プロトタイピング

## ディレクトリ構成

```text
data/
  sales_data.csv
  kpi_data.json
  customer_segments.json
python-dashboard/
  generate_sample_data.py
  data_processing.py
  streamlit_app.py
frontend/
  package.json
  src/
    components/
    data/
    utils/
observable/
  observable_d3_example.md
docs/
  architecture.md
  implementation_notes_ja.md
  technology_summary_ja.md
```

詳しい構成は `docs/architecture.md` にまとめています。

## サンプルデータ生成

```powershell
python python-dashboard/generate_sample_data.py
```

このコマンドで `data/` 配下の CSV / JSON と、React アプリ用の `frontend/src/data/sales_data.json` が生成されます。

## Streamlit アプリの実行方法

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m streamlit run python-dashboard/streamlit_app.py
```

ブラウザで Streamlit が表示するローカル URL を開きます。

## React / TypeScript アプリの実行方法

```powershell
cd frontend
npm install
npm run dev
```

Vite が表示するローカル URL をブラウザで開きます。

## 可視化ライブラリの使い分け

### Streamlit

Python だけでインタラクティブな分析画面を素早く作れるため、PoC や社内向けダッシュボードに向いています。このプロジェクトではサイドバーのフィルター、KPI カード、チャート、データテーブルを実装しています。

### Altair / Vega-Lite

Altair は Python から Vega-Lite の宣言的なチャート仕様を作成するために使っています。どのデータ項目を x 軸、y 軸、色、サイズ、ツールチップに割り当てるかを明確に記述できるため、説明しやすい可視化に向いています。

### Vega / Vega-Lite

React アプリでは `react-vega` を使い、Vega-Lite 仕様から売上推移チャートを描画しています。宣言的にチャートを定義できるため、UI コンポーネントとして再利用しやすい構成になります。

### D3.js

D3.js は、標準チャートでは表現しにくいカスタム SVG チャートを作るために使っています。このプロジェクトではカテゴリ別売上チャートに hover tooltip と click selection を入れ、インタラクション設計を見せられるようにしています。

### Plotly

Plotly はズーム、ホバー、凡例操作などのインタラクションが標準で強いため、探索的なデータ分析に向いています。Streamlit と React の両方で使用しています。

### Observable 風プロトタイピング

`observable/observable_d3_example.md` では、React コンポーネントにする前に D3 可視化を Observable Notebook 風に試作する考え方を説明しています。

## スクリーンショット

以下はブラウザで実行した画面例です。フィルター、KPI、複数チャートの連動を確認できます。

### React / TypeScript ダッシュボード

![React / TypeScript ダッシュボード](docs/screenshots/react-dashboard-overview.png)

### React / TypeScript フィルター適用後

![React / TypeScript フィルター適用後](docs/screenshots/react-dashboard-filtered.png)

### Streamlit ダッシュボード

![Streamlit ダッシュボード](docs/screenshots/streamlit-dashboard-overview.png)

## 実装内容の要点

- Python でサンプル業務データを生成し、CSV / JSON として扱っています。
- pandas で欠損値処理、型変換、月次集計、カテゴリ集計を実装しています。
- Streamlit で分析者向けのインタラクティブダッシュボードを作っています。
- React / TypeScript でプロダクト UI に近いフロントエンド可視化プロトタイプを作っています。
- Altair、Vega-Lite、D3.js、Plotly を目的別に使い分けています。
- Observable 風の D3 プロトタイピング説明も含め、可視化検証の流れを確認できます。

## 技術説明のポイント

- Streamlit 版は分析用途、React 版はプロダクト UI 用途として役割を分けています。
- Plotly は探索的分析、Vega-Lite / Altair は宣言的な可視化、D3.js はカスタム表現に使っています。
- TypeScript でデータ型を定義し、チャートをコンポーネントとして分割しています。
- PoC として過度に複雑にせず、データ処理と UI 実装の関係が追いやすい構成にしています。

## 今後の改善案

- API からデータを取得する構成に変更する
- チャートコンポーネントのテストを追加する
- Storybook で UI コンポーネントの一覧を作る
- スクリーンショットや短いデモ動画を追加する
- フィルター条件の保存や共有 URL を実装する
