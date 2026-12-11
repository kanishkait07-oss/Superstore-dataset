# Superstore Business Data Analytics and Dashboard

An end-to-end retail analytics project using the provided Superstore dataset.

## Project structure

```text
business/       Business requirements, problems, and project milestones
dataset/        Source CSV data
docs/           Data dictionary and analysis methodology
src/            Python data preprocessing and analytics pipeline
dashboard/      Responsive interactive dashboard
reports/        Generated clean data, KPI summaries, and JSON dashboard data
```

## Dataset limitation

The source file has **9,994 rows and 13 columns**. It contains no order date, customer identifier, or order identifier. Therefore, this project does not generate fake monthly trends or customer repeat-purchase metrics. Time-series and customer-level questions are documented as blocked until the source dataset is enriched.

## Setup

```powershell
python -m pip install -r requirements.txt
python src/analysis.py
python -m http.server 8000
```

Open `http://localhost:8000/dashboard/`.

## Key outputs

- Cleaned dataset: `reports/superstore_clean.csv`
- KPI and aggregate JSON: `reports/dashboard_data.json`
- Insight summary: `reports/insights.md`
- Interactive visualizations: `dashboard/`
