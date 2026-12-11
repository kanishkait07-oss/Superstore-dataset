const chartColors = {
  blue: "#2367d1",
  cyan: "#38bdf8",
  green: "#22a06b",
  red: "#d95d63",
  amber: "#f0aa43",
};

const chartLayout = {
  margin: { l: 55, r: 20, t: 18, b: 45 },
  paper_bgcolor: "rgba(0,0,0,0)",
  plot_bgcolor: "rgba(0,0,0,0)",
  font: { family: "DM Sans, Arial", color: "#17243d", size: 12 },
  showlegend: false,
};

function formatMoney(value) {
  if (Math.abs(value) >= 1000000) return `$${(value / 1000000).toFixed(2)}M`;
  if (Math.abs(value) >= 1000) return `$${(value / 1000).toFixed(1)}K`;
  return `$${value.toFixed(0)}`;
}

function plotChart(id, traces, layout = {}) {
  Plotly.react(id, traces, {
    ...chartLayout,
    ...layout,
  }, { responsive: true, displayModeBar: false });
}

function renderKpis(kpis) {
  const cards = [
    ["Total sales", formatMoney(kpis.total_sales), "Across filtered records"],
    ["Net profit", formatMoney(kpis.total_profit), `${kpis.profit_margin_pct.toFixed(1)}% profit margin`],
    ["Units sold", kpis.total_quantity.toLocaleString(), `${kpis.record_count.toLocaleString()} transactions`],
    ["Loss-making records", `${kpis.loss_transaction_rate_pct.toFixed(1)}%`, "Negative-profit records"],
  ];
  document.getElementById("kpiGrid").innerHTML = cards.map(([label, value, meta]) =>
    `<article class="kpi-card"><p class="kpi-label">${label}</p><p class="kpi-value">${value}</p><p class="kpi-meta">${meta}</p></article>`
  ).join("");
}
