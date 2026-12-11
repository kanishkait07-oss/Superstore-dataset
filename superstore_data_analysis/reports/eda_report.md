# Milestone 4: Exploratory Data Analysis Report

## 1. Business question

What patterns in sales, profit, discounts, segments, regions, and products are supported by the cleaned dataset?

## 2. Analytical approach

- Univariate: numerical distributions and categorical frequencies.
- Bivariate: sales/profit by category, segment, region, and discount.
- Multivariate: correlation matrix and combined sales-profit-margin comparisons.
- Negative-profit and IQR outlier checks.

## 3. Dataset scale

- Processed rows: 9,977
- Loss-making records: 1,869
- Loss-making record rate: 18.73%

## 4. Numerical summary

| Measure | Count | Mean | Std. Dev. | Minimum | Median | Maximum |
|---|---:|---:|---:|---:|---:|---:|
| sales | 9977 | 230.15 | 623.72 | 0.44 | 54.82 | 22638.48 |
| quantity | 9977 | 3.79 | 2.23 | 1.00 | 3.00 | 14.00 |
| discount | 9977 | 0.16 | 0.21 | 0.00 | 0.20 | 0.80 |
| profit | 9977 | 28.69 | 234.46 | -6599.98 | 8.67 | 8399.98 |
| profit_margin_pct | 9977 | 12.01 | 46.66 | -275.00 | 27.00 | 50.00 |
| profit_per_unit | 9977 | 7.81 | 56.12 | -1320.00 | 2.77 | 1680.00 |

## 5. Categorical analysis

| Column | Unique | Missing | Top value | Frequency |
|---|---:|---:|---|---:|
| ship_mode | 4 | 0 | Standard Class | 5955 |
| segment | 3 | 0 | Consumer | 5183 |
| region | 4 | 0 | West | 3193 |
| category | 3 | 0 | Office Supplies | 6012 |
| sub_category | 17 | 0 | Binders | 1522 |
| state | 49 | 0 | California | 1996 |
| city | 531 | 0 | New York City | 914 |

## 6. Category performance

| Category | Sales | Profit | Quantity | Margin |
|---|---:|---:|---:|---:|
| Technology | $836,154.03 | $145,454.95 | 6,939 | 17.40% |
| Furniture | $741,306.31 | $18,421.81 | 8,020 | 2.49% |
| Office Supplies | $718,735.24 | $122,364.66 | 22,861 | 17.02% |

## 7. Segment performance

| Segment | Sales | Profit | Quantity | Margin |
|---|---:|---:|---:|---:|
| Consumer | $1,160,832.77 | $134,007.44 | 19,497 | 11.54% |
| Corporate | $706,070.13 | $91,954.98 | 11,591 | 13.02% |
| Home Office | $429,292.68 | $60,279.00 | 6,732 | 14.04% |

## 8. Regional performance

| Region | Sales | Profit | Quantity | Margin |
|---|---:|---:|---:|---:|
| West | $725,255.64 | $108,329.81 | 12,234 | 14.94% |
| East | $678,435.20 | $91,506.31 | 10,609 | 13.49% |
| Central | $500,782.85 | $39,655.88 | 8,768 | 7.92% |
| South | $391,721.91 | $46,749.43 | 6,209 | 11.93% |

## 9. Product performance

| Sub-Category | Sales | Profit | Quantity | Margin |
|---|---:|---:|---:|---:|
| Tables | $206,965.53 | $-17,725.48 | 1,241 | -8.56% |
| Bookcases | $114,880.00 | $-3,472.56 | 868 | -3.02% |
| Supplies | $46,673.54 | $-1,189.10 | 647 | -2.55% |
| Fasteners | $3,024.28 | $949.52 | 914 | 31.40% |
| Machines | $189,238.63 | $3,384.76 | 440 | 1.79% |
| Labels | $12,444.91 | $5,526.38 | 1,396 | 44.41% |
| Art | $27,107.03 | $6,524.61 | 2,996 | 24.07% |
| Envelopes | $16,476.40 | $6,964.18 | 906 | 42.27% |
| Furnishings | $91,683.02 | $13,052.72 | 3,560 | 14.24% |
| Appliances | $107,532.16 | $18,138.01 | 1,729 | 16.87% |

## 10. Lowest-profit states

| State | Sales | Profit | Margin |
|---|---:|---:|---:|
| Texas | $170,124.54 | $-25,750.98 | -15.14% |
| Ohio | $77,976.76 | $-16,959.32 | -21.75% |
| Pennsylvania | $116,496.36 | $-15,565.40 | -13.36% |
| Illinois | $80,162.54 | $-12,601.65 | -15.72% |
| North Carolina | $55,603.16 | $-7,490.91 | -13.47% |
| Colorado | $32,108.12 | $-6,527.86 | -20.33% |
| Tennessee | $30,661.87 | $-5,341.69 | -17.42% |
| Arizona | $35,282.00 | $-3,427.92 | -9.72% |
| Florida | $89,473.71 | $-3,399.30 | -3.80% |
| Oregon | $17,420.78 | $-1,194.10 | -6.85% |

## 11. Lowest-profit cities

| City | Sales | Profit | Margin |
|---|---:|---:|---:|
| Philadelphia | $109,061.46 | $-13,843.21 | -12.69% |
| Houston | $64,441.26 | $-10,175.18 | -15.79% |
| San Antonio | $21,843.53 | $-7,299.05 | -33.42% |
| Lancaster | $9,891.46 | $-7,239.07 | -73.19% |
| Chicago | $48,535.98 | $-6,648.33 | -13.70% |
| Burlington | $21,668.08 | $-3,622.88 | -16.72% |
| Dallas | $20,131.93 | $-2,846.53 | -14.14% |
| Phoenix | $11,000.26 | $-2,790.88 | -25.37% |
| Aurora | $11,656.48 | $-2,691.74 | -23.09% |
| Jacksonville | $44,713.18 | $-2,323.84 | -5.20% |

## 12. Correlation findings

- Sales and Profit Pearson correlation: 0.479
- Sales and Discount Pearson correlation: -0.028
- Profit and Discount Pearson correlation: -0.220

## 13. Outlier findings

- Sales IQR upper fence: $498.98; 1,167 outliers.
- Profit IQR fences: $-39.74 to $70.84; 1,881 outliers.

## 14. Measured conclusions

- Technology has the highest category profit.
- Furniture has the lowest category profit.
- Consumer is the highest-sales segment.
- West is the highest-sales region.
- Copiers has the highest sub-category profit.
- Tables has the lowest sub-category profit.

## 15. Limitations

- Trend analysis is blocked because Order Date is unavailable.
- Customer analysis is blocked because Customer ID is unavailable.
- Order-level AOV and order count are blocked because Order ID is unavailable.
- Correlation and aggregate patterns are descriptive, not causal.