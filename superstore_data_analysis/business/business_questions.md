# Business Questions

## Sales analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| SA-01 | Which regions have the highest sales? | Region, Sales | Sum and rank | Horizontal bar | Prioritize regional resources |
| SA-02 | Which categories generate the most sales? | Category, Sales | Sum and rank | Donut or bar | Optimize category mix |
| SA-03 | Which sub-categories generate the most sales? | Sub-Category, Sales | Sum and rank | Top/bottom bar | Support assortment decisions |

## Profit analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| PA-01 | Which sub-categories are loss-making? | Sub-Category, Profit | Group and rank | Diverging bar | Margin recovery plan |
| PA-02 | Which states lose the most profit? | State, Profit | Group and rank | Horizontal bar | Geographic intervention |
| PA-03 | Which categories have the lowest margin? | Category, Sales, Profit | Margin calculation | Bar | Category pricing review |

## Customer and segment analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| CA-01 | Which customer segments contribute most sales? | Segment, Sales | Sum and rank | Grouped bar | Segment strategy |
| CA-02 | Which customer segments contribute most profit? | Segment, Profit | Sum and rank | Grouped bar | Retention prioritization |

## Product analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| PR-01 | Which sub-categories combine high sales with low profit? | Sub-Category, Sales, Profit | Aggregate and scatter | Scatter plot | Investigate pricing and cost |
| PR-02 | Which sub-categories have the highest and lowest profit? | Sub-Category, Profit | Rank | Two bar charts | Protect winners, fix losers |

## Regional analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| RA-01 | How do regions compare in sales and profit? | Region, Sales, Profit | Aggregate | Grouped bar | Allocate sales resources |
| RA-02 | Which states and cities perform poorly? | State, City, Sales, Profit | Aggregate and rank | Top-loss charts | Local remediation |

## Discount analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| DA-01 | How does discount relate to profit? | Discount, Profit | Group, correlation, scatter | Box/scatter plot | Discount guardrails |
| DA-02 | Which discount bands have negative average margin? | Discount, Sales, Profit | Band and margin calculation | Bar | Policy thresholds |

## Shipping analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| SH-01 | Which ship modes have the strongest margin? | Ship Mode, Sales, Profit | Aggregate and calculate margin | Bar | Fulfillment strategy |

## Time-series analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| TS-01 | What are monthly sales and profit trends? | Order Date, Sales, Profit | Blocked: field unavailable | Line chart | Requires enriched source |
| TS-02 | What are yearly trends? | Order Date, Sales, Profit | Blocked: field unavailable | Line chart | Requires enriched source |

## Order and customer analysis

| ID | Question | Required columns | Method | Visualization | Expected outcome |
|---|---|---|---|---|---|
| OA-01 | What is total order count and average order value? | Order ID, Sales | Blocked: valid ID unavailable | KPI cards | Requires enriched source |
| CU-01 | Which customers contribute most revenue? | Customer ID, Sales | Blocked: field unavailable | Ranked bar | Requires enriched source |
