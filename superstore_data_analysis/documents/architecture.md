# System Architecture

## Logical layers

1. Data layer
   - Raw CSV copy
   - Processed CSV
   - Markdown and JSON reports

2. Python processing layer
   - Loading
   - Cleaning
   - Feature engineering
   - EDA
   - KPIs
   - Business analysis

3. Flask API layer
   - Data loading
   - Validation
   - Query filtering
   - JSON serialization
   - Static frontend serving

4. Frontend layer
   - HTML structure
   - CSS responsive layout
   - JavaScript fetch/filter modules
   - Plotly charts

## Module relationships

```text
app.py
  -> data_loader.py
  -> kpi_calculations.py
  -> business_analysis.py
  -> visualization_data.py

preprocess.py
  -> data_cleaning.py
  -> feature_engineering.py

eda.py
  -> processed CSV

visualizations.py
  -> processed CSV
```

## Security and reliability boundaries

- No credentials are stored in source code.
- The backend reads a local validated CSV.
- API payloads contain aggregates, not original personal identifiers.
- No unsupported time/customer analysis is exposed.
- Flask debug mode is appropriate for local development only.
