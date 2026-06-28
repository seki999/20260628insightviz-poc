# 技術まとめ

## Python

データ生成、CSV/JSON処理、pandasによる集計、Streamlitダッシュボードに使っています。

## Streamlit

Pythonだけでインタラクティブな分析UIを作れるため、PoCや社内ダッシュボードに向いています。

## Altair / Vega-Lite

AltairはPythonからVega-Lite仕様を生成するライブラリです。Vega-Liteは「どのデータを、どの視覚表現に割り当てるか」を宣言的に書けるため、再利用性と説明性が高いです。

## D3.js

SVGやスケール、軸、イベントを細かく制御できるため、標準チャートでは表現しにくい独自の可視化UIに向いています。

## Plotly

ズーム、ホバー、凡例操作などが標準で強く、探索的なデータ分析に向いています。

## React / TypeScript

ReactはUIをコンポーネントとして整理しやすく、TypeScriptはデータ構造を型で明確にできます。可視化をプロダクトUIとして作る場合に相性が良いです。

## Observable 風プロトタイピング

Observable Notebookではセルごとに値が再計算されるため、D3.jsのアイデア検証やインタラクション設計を素早く試せます。
