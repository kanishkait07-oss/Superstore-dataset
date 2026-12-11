const API_BASE = "";

let dashboardPayload = null;

async function fetchDashboard(query = "") {
  const loading = document.getElementById("loadingState");
  const error = document.getElementById("errorState");
  loading.hidden = false;
  error.hidden = true;

  try {
    const response = await fetch(`${API_BASE}/api/dashboard${query}`);
    if (!response.ok) {
      throw new Error(`API request failed with status ${response.status}`);
    }
    const payload = await response.json();
    if (!payload || !payload.kpis) {
      throw new Error("API returned an invalid dashboard payload");
    }
    dashboardPayload = payload;
    if (document.getElementById("regionFilter").options.length === 1) {
      populateFilters(payload);
    }
    renderDashboard(payload);
  } catch (caughtError) {
    error.textContent = `${caughtError.message}. Start the Flask API and refresh.`;
    error.hidden = false;
  } finally {
    loading.hidden = true;
  }
}

function renderDashboard(payload) {
  renderKpis(payload.kpis);

  const region = [...payload.region].sort((a, b) => b.sales - a.sales);
  plotChart("regionChart", [
    { x: region.map(item => item.region), y: region.map(item => item.sales), type: "bar", name: "Sales", marker: { color: chartColors.blue } },
  ], { yaxis: { title: "Sales", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  plotChart("categoryChart", [{
    labels: payload.category.map(item => item.category),
    values: payload.category.map(item => item.sales),
    type: "pie",
    hole: 0.68,
    textinfo: "label+percent",
    marker: { colors: [chartColors.blue, chartColors.cyan, chartColors.amber] },
  }], { margin: { l: 20, r: 20, t: 20, b: 20 } });

  plotChart("segmentChart", [{
    x: payload.segment.map(item => item.segment),
    y: payload.segment.map(item => item.sales),
    type: "bar",
    marker: { color: chartColors.blue },
  }], { yaxis: { title: "Sales", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  const subcategory = [...payload.subcategory].sort((a, b) => a.profit - b.profit).slice(-15);
  plotChart("subcategoryChart", [{
    y: subcategory.map(item => item.sub_category),
    x: subcategory.map(item => item.profit),
    type: "bar",
    orientation: "h",
    marker: { color: subcategory.map(item => item.profit < 0 ? chartColors.red : chartColors.green) },
  }], { yaxis: { automargin: true }, xaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  const risk = payload.high_sales_low_profit;
  plotChart("riskChart", [{
    x: risk.map(item => item.sales),
    y: risk.map(item => item.profit),
    text: risk.map(item => item.sub_category),
    mode: "markers+text",
    textposition: "top center",
    type: "scatter",
    marker: {
      size: risk.map(item => Math.max(12, Math.sqrt(item.quantity) * 3)),
      color: chartColors.amber,
    },
  }], { xaxis: { title: "Sales", tickformat: "$,.0f", gridcolor: "#edf0f4" }, yaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  plotChart("shipChart", [{
    x: payload.shipping.map(item => item.ship_mode),
    y: payload.shipping.map(item => item.profit_margin_pct),
    type: "bar",
    marker: { color: [chartColors.blue, chartColors.cyan, chartColors.amber, chartColors.green] },
  }], { yaxis: { title: "Profit margin (%)", ticksuffix: "%", gridcolor: "#edf0f4" } });

  const states = payload.state.slice(0, 10);
  plotChart("stateChart", [{
    y: states.map(item => item.state).reverse(),
    x: states.map(item => item.profit).reverse(),
    type: "bar",
    orientation: "h",
    marker: { color: chartColors.red },
  }], { xaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  const cities = payload.city.slice(0, 10);
  plotChart("cityChart", [{
    y: cities.map(item => item.city).reverse(),
    x: cities.map(item => item.profit).reverse(),
    type: "bar",
    orientation: "h",
    marker: { color: chartColors.amber },
  }], { xaxis: { title: "Profit", tickformat: "$,.0f", gridcolor: "#edf0f4" } });

  plotChart("discountChart", [{
    x: payload.discount.map(item => item.discount_band),
    y: payload.discount.map(item => item.profit_margin_pct),
    type: "bar",
    marker: { color: chartColors.blue },
  }], { yaxis: { title: "Profit margin (%)", ticksuffix: "%", gridcolor: "#edf0f4" } });

  document.getElementById("dataNote").innerHTML =
    "<strong>Available:</strong> Ship Mode, Segment, Region, Category, Sub-Category, State, City, Sales, Quantity, Discount, and Profit.<br><br>" +
    "<strong>Not available:</strong> Order Date, Customer ID, and Order ID. Date trends and repeat-customer analysis are excluded.";
}

connectFilters(() => {
  const parameters = new URLSearchParams();
  ["regionFilter", "segmentFilter", "categoryFilter"].forEach(id => {
    const select = document.getElementById(id);
    if (select.value !== "All") {
      const key = id.replace("Filter", "");
      parameters.set(key, select.value);
    }
  });
  const query = parameters.toString() ? `?${parameters.toString()}` : "";
  fetchDashboard(query);
});

fetchDashboard();
