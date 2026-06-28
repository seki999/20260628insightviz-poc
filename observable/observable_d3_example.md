# Observable 風 D3 プロトタイプ例

このドキュメントでは、React コンポーネントとして実装している D3.js のカテゴリ別売上チャートを、Observable Notebook 風に試作する場合の考え方を示します。

Observable はセル単位で値が再計算されるため、D3.js のスケール、軸、フィルター、インタラクションを素早く試すのに向いています。完成したアイデアを React コンポーネントへ移すことで、プロトタイプから実装へ自然につなげられます。

## 1. CSV データの読み込み

```js
sales = FileAttachment("sales_data.csv").csv({ typed: true })
```

## 2. カテゴリ別に集計

```js
categorySummary = d3.rollups(
  sales,
  rows => ({
    sales: d3.sum(rows, d => d.sales),
    profit: d3.sum(rows, d => d.profit),
    orders: rows.length
  }),
  d => d.category
).map(([category, metrics]) => ({ category, ...metrics }))
```

## 3. 選択 UI を作る

```js
viewof selectedCategory = Inputs.select(
  ["すべて", ...categorySummary.map(d => d.category)],
  { label: "カテゴリ" }
)
```

## 4. D3.js で SVG チャートを描画

```js
chart = {
  const width = 760;
  const height = 360;
  const margin = { top: 20, right: 30, bottom: 50, left: 70 };
  const data = selectedCategory === "すべて"
    ? categorySummary
    : categorySummary.filter(d => d.category === selectedCategory);

  const x = d3.scaleBand()
    .domain(data.map(d => d.category))
    .range([margin.left, width - margin.right])
    .padding(0.22);

  const y = d3.scaleLinear()
    .domain([0, d3.max(data, d => d.sales)])
    .nice()
    .range([height - margin.bottom, margin.top]);

  const svg = d3.create("svg").attr("viewBox", [0, 0, width, height]);

  svg.append("g")
    .attr("transform", `translate(0,${height - margin.bottom})`)
    .call(d3.axisBottom(x));

  svg.append("g")
    .attr("transform", `translate(${margin.left},0)`)
    .call(d3.axisLeft(y).tickFormat(d3.format("$.2s")));

  svg.append("g")
    .selectAll("rect")
    .data(data)
    .join("rect")
      .attr("x", d => x(d.category))
      .attr("y", d => y(d.sales))
      .attr("width", x.bandwidth())
      .attr("height", d => height - margin.bottom - y(d.sales))
      .attr("fill", "#2563eb")
    .append("title")
      .text(d => `${d.category}\n売上: ${d3.format("$,.0f")(d.sales)}\n注文件数: ${d.orders}`);

  return svg.node();
}
```

## React 実装との関係

Observable では、`selectedCategory` を変更すると、それに依存する `chart` セルが自動的に再計算されます。React では同じ考え方を `useState` と `useEffect` に置き換え、選択状態に応じて D3 の描画を更新しています。

この流れを説明できると、可視化のアイデア検証からプロダクト UI 実装までの進め方を自然に伝えられます。
