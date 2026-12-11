const colors = {
  blue: "#2367d1",
  cyan: "#38bdf8",
  green: "#22a06b",
  red: "#d95d63",
  amber: "#f0aa43",
  slate: "#7b8798",
};

let data;
let baseData;
const layoutBase = {
  margin: { l: 55, r: 20, t: 18, b: 45 },
  paper_bgcolor: "rgba(0,0,0,0)",
  plot_bgcolor: "rgba(0,0,0,0)",
  font: { family: "DM Sans, Arial", color: "#17243d", size: 12 },
  showlegend: false,
};

function money(value) {
  if (Math.abs(value) >= 1000000) return `$${(value / 1000000).toFixed(2)}M`;
  if (Math.abs(value) >= 1000) return `$${(value / 1000).toFixed(1)}K`;
  return `$${value.toFixed(0)}`;
}

function pct(value) { return `${value.toFixed(1)}%`; }

function aggregateRecords(records, key) {
  const groups = new Map();
  records.forEach(record => {
    const name = key === "Ship Mode" ? record["Ship Mode"] : record[key];
    if (!groups.has(name)) {
      groups.set(name, { [key]: name, Sales: 0, Profit: 0, Quantity: 0, Records: 0, Discount: 0 });
    }
    const item = groups.get(name);
    item.Sales += Number(record.Sales) || 0;
    item.Profit += Number(record.Profit) || 0;
    item.Quantity += Number(record.Quantity) || 0;
    item.Records += 1;
    item.Discount += (Number(record.Discount) || 0) * (Number(record.Quantity) || 0);
  });
  return [...groups.values()].map(item => ({
    ...item,
    Profit_Margin_Pct: item.Sales ? item.Profit / item.Sales * 100 : 0,
  })).sort((a, b) => b.Sales - a.Sales);
}

function applyFilters() {
  const region = document.getElementById("regionFilter").value;
  const segment = document.getElementById("segmentFilter").value;
  const category = document.getElementById("categoryFilter").value;
  let records = baseData.records.filter(record =>
    (region === "All" || record.Region === region) &&
    (segment === "All" || record.Segment === segment) &&
    (category === "All" || record.Category === category)
  );

  const sales = records.reduce((sum, record) => sum + (Number(record.Sales) || 0), 0);
  const profit = records.reduce((sum, record) => sum + (Number(record.Profit) || 0), 0);
  const quantity = records.reduce((sum, record) => sum + (Number(record.Quantity) || 0), 0);
  const discount = records.length ? records.reduce((sum, record) => sum + (Number(record.Discount) || 0), 0) / records.length : 0;
  const losses = records.length ? records.filter(record => Number(record.Profit) < 0).length / records.length * 100 : 0;

  data = {
    kpis: {
      Total_Sales: sales,
      Total_Profit: profit,
      Total_Quantity: quantity,
      Profit_Margin_Pct: sales ? profit / sales * 100 : 0,
      Average_Discount_Pct: discount * 100,
      Loss_Transaction_Rate_Pct: losses,
      Record_Count: records.length,
    },
    region: aggregateRecords(records, "Region"),
    category: aggregateRecords(records, "Category"),
    segment: aggregateRecords(records, "Segment"),
    subcategory: aggregateRecords(records, "Sub-Category"),
    shipMode: aggregateRecords(records, "Ship Mode"),
    discount: aggregateRecords(records, "Discount_Band"),
    topLossStates: aggregateRecords(records, "State").sort((a, b) => a.Profit - b.Profit),
    topLossCities: aggregateRecords(records, "City").sort((a, b) => a.Profit - b.Profit),
  };

  const subcategories = data.subcategory;
  data.highSalesLowProfit = subcategories.filter(item =>
    item.Sales >= subcategories.reduce((sum, row) => sum + row.Sales, 0) / subcategories.length &&
    item.Profit <= subcategories.reduce((sum, row) => sum + row.Profit, 0) / subcategories.length
  );

  setKpis(data.kpis);
  renderCharts();
}

function setKpis(kpis) {
  const cards = [
    ["Total sales", money(kpis.Total_Sales), "Across all source records"],
    ["Net profit", money(kpis.Total_Profit), `${pct(kpis.Profit_Margin_Pct)} profit margin`],
    ["Units sold", kpis.Total_Quantity.toLocaleString(), `${kpis.Record_Count.toLocaleString()} transactions`],
    ["Loss-making records", pct(kpis.Loss_Transaction_Rate_Pct), "Records with negative profit"],
  ];
  document.getElementById("kpiGrid").innerHTML = cards.map(([label, value, meta]) =>
    `<article class="kpi-card"><p class="kpi-label">${label}</p><p class="kpi-value">${value}</p><p class="kpi-meta">${meta}</p></article>`
  ).join("");
}

function plot(id, trace, layout) {
  Plotly.react(id, Array.isArray(trace) ? trace : [trace], {
    ...layoutBase,
    ...layout,
  }, { responsive: true, displayModeBar: false });
}

function renderCharts() {
  const region = data.region.sort((a, b) => b.Sales - a.Sales);
  plot("regionChart", [
    { x: region.map(x => x.Region), y: region.map(x => x.Sales), type: "bar", name: "Sales", marker: { color: colors.blue } },
    { x: region.map(x => x.Region), y: region.map(x => x.Profit), type: "scatter", mode: "lines+markers", name: "Profit", yaxis: "y2", marker: { color: colors.green }, line: { color: colors.green, width: 3 } },
  ], { barmode: "group", yaxis: { title: "Sales", tickformat: "$,.0f", gridcolor: "#edf0f4" }, yaxis2: { title: "Profit", overlaying: "y", side: "right", tickformat: "$,.0f", showgrid: false }, showlegend: true, legend: { orientation: "h", y: 1.12 } });

  const category = data.category;
  plot("categoryChart", { labels: category.map(x => x.Category), values: category.map(x => x.Sales), type: "pie", hole: 0.68, textinfo: "label+percent", textposition: "outside", marker: { colors: [colors.blue, colors.cyan, colors.amber] } }, { margin: { l: 20, r: 20, t: 20, b: 20 } });

  const segment = data.segment;
  plot("segmentChart", [
    { x: segment.map(x => x.Segment), y: segment.map(x => x.Sales), type: "bar", name: "Sales", marker: { color: colors.blue } },
  ], { yaxis: { title: "Sales", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  const subcategory = [...data.subcategory].sort((a, b) => a.Profit - b.Profit).slice(-15).sort((a, b) => a.Profit - b.Profit);
  plot("subcategoryChart", { y: subcategory.map(x => x["Sub-Category"]), x: subcategory.map(x => x.Profit), type: "bar", orientation: "h", marker: { color: subcategory.map(x => x.Profit < 0 ? colors.red : colors.green) } }, { yaxis: { automargin: true }, xaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  const risk = data.highSalesLowProfit;
  plot("riskChart", { x: risk.map(x => x.Sales), y: risk.map(x => x.Profit), text: risk.map(x => x["Sub-Category"]), mode: "markers+text", textposition: "top center", type: "scatter", marker: { size: risk.map(x => Math.max(12, Math.sqrt(x.Quantity) * 3)), color: risk.map(x => x.Profit), colorscale: [[0, "#d95d63"], [0.5, "#f0aa43"], [1, "#22a06b"]], showscale: true } }, { xaxis: { title: "Sales", tickformat: "$,.0f", gridcolor: "#edf0f4" }, yaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" }, showlegend: false });

  const ship = data.shipMode;
  plot("shipChart", { x: ship.map(x => x["Ship Mode"]), y: ship.map(x => x.Profit_Margin_Pct), type: "bar", marker: { color: [colors.blue, colors.cyan, colors.amber, colors.green] } }, { yaxis: { title: "Profit margin (%)", ticksuffix: "%", gridcolor: "#edf0f4" } });

  const state = data.topLossStates.slice(0, 10);
  plot("stateChart", { y: state.map(x => x.State).reverse(), x: state.map(x => x.Profit).reverse(), type: "bar", orientation: "h", marker: { color: colors.red } }, { xaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  const city = data.topLossCities.slice(0, 10);
  plot("cityChart", { y: city.map(x => x.City).reverse(), x: city.map(x => x.Profit).reverse(), type: "bar", orientation: "h", marker: { color: colors.amber } }, { xaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  const discount = data.discount;
  plot("discountChart", { x: discount.map(x => x.Discount_Band), y: discount.map(x => x.Profit_Margin_Pct), type: "bar", marker: { color: colors.blue }, text: discount.map(x => pct(x.Profit_Margin_Pct)), textposition: "outside" }, { yaxis: { title: "Profit margin (%)", ticksuffix: "%", gridcolor: "#edf0f4" } });

  document.getElementById("dataNote").innerHTML =
    `<strong>Available:</strong> Ship Mode, Segment, Region, Category, Sub-Category, State, City, Sales, Quantity, Discount, and Profit.<br><br>` +
    `<strong>Not available:</strong> Order Date, Customer ID, and Order ID. Date trends and repeat-customer analysis are therefore excluded rather than estimated.`;
}

async function initialize() {
  const response = await fetch("../reports/dashboard_data.json");
  if (!response.ok) throw new Error("Run `python src/analysis.py` before opening the dashboard.");
  data = await response.json();
  baseData = data;

  ["region", "segment", "category"].forEach((name) => {
    const values = name === "region" ? baseData.region : name === "segment" ? baseData.segment : baseData.category;
    const key = name === "region" ? "Region" : name === "segment" ? "Segment" : "Category";
    const select = document.getElementById(`${name}Filter`);
    [...new Set(values.map(x => x[key]))].sort().forEach(value => select.add(new Option(value, value)));
    select.addEventListener("change", applyFilters);
  });

  applyFilters();
}

initialize().catch(error => {
  document.querySelector("main").insertAdjacentHTML("afterbegin", `<div class="kpi-card" style="margin-bottom:16px;color:#d95d63">${error.message}</div>`);
});
