# Profitability Analysis Report

## Executive summary

The cleaned dataset contains 9,977 records with total Sales of $2,296,195.59 and total Profit of $286,241.42. The weighted profit margin is 12.47%, and 18.73% of records have negative profit.

## Category profitability

| Category | Sales | Profit | Margin |
|---|---:|---:|---:|
| Technology | $836,154.03 | $145,454.95 | 17.40% |
| Furniture | $741,306.31 | $18,421.81 | 2.49% |
| Office Supplies | $718,735.24 | $122,364.66 | 17.02% |

Furniture is the lowest-profit category despite substantial sales.

## Product profitability

Tables has the lowest sub-category profit at $-17,725.48, followed by Furniture's associated loss-making products. Copiers has the highest sub-category profit.

High-sales/low-profit sub-categories include Tables, Machines, and Bookcases. Machines and Bookcases warrant product and pricing review despite high relative sales.

## Discount profitability

| Discount band | Margin |
|---|---:|
| 0% | 29.51% |
| 1-20% | 11.90% |
| 21-30% | -10.06% |
| 31-40% | -19.44% |
| 41-50% | -35.71% |
| Above 50% | -119.19% |

Margins become negative at discounts between 21% and 30% or higher in the aggregate. This is a pricing-policy signal, not proof that discount alone caused every loss.

## Geographic profitability

Texas is the lowest-profit state at $-25,750.98. Philadelphia is the lowest-profit city at $-13,843.21.

Additional low-profit locations include Ohio, Pennsylvania, Illinois, Houston, San Antonio, Lancaster, Chicago, and Dallas.

## Regional profitability

| Region | Sales | Profit | Margin |
|---|---:|---:|---:|
| West | $725,255.64 | $108,329.81 | 14.94% |
| East | $678,435.20 | $91,506.31 | 13.49% |
| South | $391,721.91 | $46,749.43 | 11.93% |
| Central | $500,782.85 | $39,655.88 | 7.92% |

## Recommendations

1. Restrict and approve discounts above 20% through a margin-guardrail process.
2. Review Tables, Bookcases, and Supplies for cost, freight, and discount exposure.
3. Investigate Texas, Ohio, Pennsylvania, Illinois, and other low-profit states.
4. Protect Technology and Office Supplies while improving Furniture economics.
5. Require local recovery plans for Philadelphia and Houston.
6. Add cost and freight fields before defining product-level contribution margin.
