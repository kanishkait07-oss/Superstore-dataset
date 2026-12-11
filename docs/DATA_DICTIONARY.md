# Data Dictionary

| Column | Type | Business meaning |
|---|---|---|
| Ship Mode | Text | Fulfillment method |
| Segment | Text | Customer segment |
| Country | Text | Customer country |
| City | Text | Customer city |
| State | Text | Customer state |
| Postal Code | Numeric | US ZIP code |
| Region | Text | US sales region |
| Category | Text | Broad product category |
| Sub-Category | Text | Detailed product type |
| Sales | Numeric | Revenue for the record |
| Quantity | Numeric | Units sold |
| Discount | Numeric | Discount rate from 0 to 1 |
| Profit | Numeric | Profit contribution |

## Derived fields

- `Profit_Margin_Pct = Profit / Sales * 100`
- `Profit_Per_Unit = Profit / Quantity`
- `Discount_Band = 0%, 1-20%, 21-30%, 31-40%, 41-50%, Above 50%`
