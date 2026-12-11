function populateFilters(payload) {
  const filterConfig = [
    ["regionFilter", payload.region, "region"],
    ["segmentFilter", payload.segment, "segment"],
    ["categoryFilter", payload.category, "category"],
  ];

  filterConfig.forEach(([selectId, records, key]) => {
    const select = document.getElementById(selectId);
    [...new Set(records.map(record => record[key]))].sort().forEach(value => {
      select.add(new Option(value, value));
    });
  });
}

function connectFilters(onChange) {
  ["regionFilter", "segmentFilter", "categoryFilter"].forEach(id => {
    document.getElementById(id).addEventListener("change", onChange);
  });
}
