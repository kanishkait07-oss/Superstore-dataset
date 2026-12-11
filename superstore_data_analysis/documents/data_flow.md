# Data Flow and System Architecture

## Data flow diagram

```text
dataset/SampleSuperstore.csv
            |
            v
data/raw/SampleSuperstore.csv
            |
            v
Data Loading
            |
            v
Data Validation
            |
            v
Data Cleaning
            |
            v
Feature Engineering
            |
            v
data/processed/superstore_clean.csv
            |
            v
EDA / Business Analysis / KPI Modules
            |
            v
Flask REST API
            |
            v
JSON Dashboard Payload
            |
            v
JavaScript Fetch
            |
            v
Plotly Dashboard
            |
            v
Business Insights
```

## System architecture

```text
Browser
  |
  | HTTP GET /
  v
Flask Application
  | serves frontend assets
  | serves /api/* JSON
  v
Data and Analysis Modules
  - data_loader.py
  - data_cleaning.py
  - feature_engineering.py
  - kpi_calculations.py
  - business_analysis.py
  - visualization_data.py
  |
  v
Processed CSV
```

## Responsibility boundaries

- Pandas owns cleaning, aggregation, KPIs, and validation.
- Flask owns HTTP routing, filtering, JSON serialization, and error responses.
- JavaScript owns fetch requests, loading/error states, filter events, and chart refresh.
- Plotly owns browser-side rendering.
