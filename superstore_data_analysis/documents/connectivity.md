# Backend and Frontend Connectivity

## Approach

The dashboard uses Flask for both API JSON and frontend hosting.

- Frontend entry: `http://127.0.0.1:5000/`
- API base: same origin
- Data format: JSON
- Chart library: Plotly.js
- CORS: enabled for development, but same-origin requests are preferred

## Data flow

```text
Superstore CSV
  -> Raw data copy
  -> Data cleaning
  -> Feature engineering
  -> Processed CSV
  -> Flask data loader
  -> Dataset validation
  -> Query filters
  -> KPI and aggregate functions
  -> /api/dashboard JSON
  -> JavaScript fetch
  -> API response validation
  -> Plotly chart rendering
  -> Dashboard insights
```

## Request flow

1. The browser requests `/`.
2. Flask serves `frontend/index.html`.
3. The browser loads CSS and JavaScript modules.
4. `dashboard.js` fetches `/api/dashboard`.
5. Flask loads `data/processed/superstore_clean.csv`.
6. Flask validates the dataset.
7. Flask applies optional Region, Segment, and Category query parameters.
8. Python functions calculate KPIs and visualization aggregates.
9. Flask serializes the result as JSON.
10. JavaScript validates `payload.kpis`.
11. `charts.js` renders Plotly charts.

## Filter requests

```text
/api/dashboard?region=West
/api/dashboard?region=West&segment=Consumer
/api/dashboard?region=West&segment=Consumer&category=Technology
```

Missing or `All` filter values are not applied. Unknown values produce an empty filtered DataFrame and valid zero-aware aggregates rather than server failure.

## Error handling

- Loading state: shown while a fetch is in progress.
- HTTP failure: displayed in the dashboard error state.
- Invalid payload: rejected if `payload.kpis` is missing.
- API exceptions: returned as JSON with HTTP 503.
- Unknown endpoint: returned as JSON with HTTP 404.
