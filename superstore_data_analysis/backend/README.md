# Flask Backend

## Setup

```powershell
cd superstore_data_analysis
python -m pip install -r backend/requirements.txt
python backend/app.py
```

The API runs at `http://127.0.0.1:5000`.

## Endpoints

| Endpoint | Purpose |
|---|---|
| `GET /api/health` | Dataset and validation status |
| `GET /api/kpis` | Core KPI values |
| `GET /api/dashboard` | Complete dashboard payload |
| `GET /api/category` | Category aggregates |
| `GET /api/segment` | Segment aggregates |
| `GET /api/region` | Region aggregates |
| `GET /api/subcategory` | Sub-category aggregates |
| `GET /api/discount` | Discount-band aggregates |
