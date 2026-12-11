# Dashboard Documentation

## Purpose

The dashboard presents measured sales, profit, segment, category, regional, product, geographic, shipping, and discount performance for management review.

## Access

```text
http://127.0.0.1:5000
```

## Components

- Four KPI cards.
- Region sales and profit presentation.
- Category sales donut.
- Segment sales bars.
- Sub-category profit ranking.
- High-sales/low-profit risk plot.
- Shipping margin chart.
- Lowest-profit state chart.
- Lowest-profit city chart.
- Discount-band margin chart.
- Loading and error states.

## Filter behavior

Region, Segment, and Category filters call the Flask `/api/dashboard` endpoint with query parameters. The backend filters the cleaned Pandas dataset before calculating the response.

## Unsupported features

- No date filter because Order Date is absent.
- No customer filter because Customer ID is absent.
- No order count or average order value because Order ID is absent.

## Run

```powershell
cd superstore_data_analysis
python -m pip install -r backend/requirements.txt
python backend/app.py
```
