# API Documentation

## Base URL

```text
http://127.0.0.1:5000
```

Run:

```powershell
python backend/app.py
```

## Health

`GET /api/health`

Success:

```json
{
  "status": "ok",
  "validation": {
    "is_valid": true,
    "row_count": 9977
  }
}
```

## KPIs

`GET /api/kpis`

Returns total sales, profit, quantity, margin, average discount, loss-record rate, and record count.

## Dashboard

`GET /api/dashboard`

Optional query parameters:

- `region`
- `segment`
- `category`

Example:

```text
/api/dashboard?region=West&segment=Consumer&category=Technology
```

Payload fields:

- `kpis`
- `category`
- `segment`
- `region`
- `subcategory`
- `shipping`
- `state`
- `city`
- `discount`
- `high_sales_low_profit`
- `limitations`

## Aggregate endpoints

| Endpoint | Data |
|---|---|
| `/api/category` | Category Sales and Profit |
| `/api/segment` | Segment Sales and Profit |
| `/api/region` | Region Sales and Profit |
| `/api/subcategory` | Sub-category Sales and Profit |
| `/api/discount` | Discount-band Sales and Profit |

## Error responses

| Status | Meaning |
|---|---|
| 404 | Unknown route |
| 500 | Dataset or server failure |
| 503 | Dataset unavailable or unreadable |

JSON format:

```json
{
  "error": "Endpoint not found"
}
```
