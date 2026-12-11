# Milestone 2: Data Understanding Report

## 1. Business question

What is the structure, quality, and analytical suitability of the raw Superstore dataset before preprocessing or reporting begins?

## 2. Dataset loading

```python
import pandas as pd

raw_path = "data/raw/SampleSuperstore.csv"
df = pd.read_csv(raw_path)
```

The raw source is preserved at `data/raw/SampleSuperstore.csv`.

## 3. Dataset structure

- Rows: 9,994
- Columns: 13
- Missing values: 0
- Fully duplicated rows: 17
- Text columns with leading/trailing whitespace: 0
- Numeric columns with negative values:
  - Sales: 0
  - Quantity: 0
  - Discount: 0
- Negative-profit records: 1,871
- Invalid discounts outside the range 0 through 1: 0

## 4. Data types

| Column group | Columns | Pandas type |
|---|---|---|
| Text/categorical | Ship Mode, Segment, Country, City, State, Region, Category, Sub-Category | String |
| Numeric | Postal Code, Quantity | Integer |
| Numeric | Sales, Discount, Profit | Float |

Pandas also inferred `Postal Code` as integer. It is a geographic identifier and must not be interpreted as a continuous measure.

## 5. Cardinality

| Column | Unique values |
|---|---:|
| Ship Mode | 4 |
| Segment | 3 |
| Country | 1 |
| City | 531 |
| State | 49 |
| Postal Code | 631 |
| Region | 4 |
| Category | 3 |
| Sub-Category | 17 |
| Sales | 5,825 |
| Quantity | 14 |
| Discount | 12 |
| Profit | 7,287 |

## 6. Numerical summary

| Column | Mean | Minimum | Median | Maximum |
|---|---:|---:|---:|---:|
| Postal Code | 55,190.38 | 1,040 | 56,430.50 | 99,301 |
| Sales | 229.86 | 0.444 | 54.49 | 22,638.48 |
| Quantity | 3.79 | 1 | 3 | 14 |
| Discount | 0.1562 | 0.00 | 0.20 | 0.80 |
| Profit | 28.66 | -6,599.978 | 8.6665 | 8,399.976 |

## 7. Categorical profile

| Column | Most frequent value | Frequency |
|---|---|---:|
| Ship Mode | Standard Class | 5,968 |
| Segment | Consumer | 5,191 |
| Country | United States | 9,994 |
| City | New York City | 915 |
| State | California | 2,001 |
| Region | West | 3,203 |
| Category | Office Supplies | 6,026 |
| Sub-Category | Binders | 1,523 |

## 8. Initial data-quality findings

- No missing values were detected.
- Seventeen complete duplicate rows require removal in the preprocessing milestone.
- No invalid discounts or negative sales/quantity values were found.
- The dataset contains 1,871 negative-profit records, which is analytically important rather than a cleaning defect.
- Country contains only one value and provides no comparative value.
- Postal Code is an identifier-like variable, not a performance metric.
- No Order Date, Customer ID, or Order ID exists in the source.
- The source therefore cannot support order counts, average order value, monthly/yearly trends, or repeat-customer analysis.

## 9. Initial analytical suitability

Suitable for the next milestones:

- Category and sub-category performance.
- Segment and region performance.
- State and city performance.
- Discount versus profit analysis.
- Shipping-mode analysis.
- Numerical distributions and correlation analysis.

Blocked until the source is enriched:

- Monthly or yearly trend analysis.
- Order-level metrics.
- Customer-level metrics.
- Time-to-ship or order lead-time analysis.

## 10. Milestone 2 validation

```python
assert df.shape == (9994, 13)
assert df.isna().sum().sum() == 0
assert ((df["Discount"] >= 0) & (df["Discount"] <= 1)).all()
assert (df["Sales"] >= 0).all()
assert (df["Quantity"] >= 0).all()
```
