# Final Project Report

## 1. Project overview

The Superstore Business Data Analytics and Dashboard project now covers business understanding, data understanding, preprocessing, EDA, business analytics, Python visualization, Flask backend development, Plotly frontend development, connectivity, documentation, testing, and reporting.

## 2. Dataset

- Source: `data/raw/SampleSuperstore.csv`
- Raw rows: 9,994
- Clean rows: 9,977
- Removed complete duplicates: 17
- Source columns: 13
- Missing values: no source missing values
- Invalid discounts: none

## 3. Verified KPIs

| KPI | Value |
|---|---:|
| Total Sales | $2,296,195.59 |
| Total Profit | $286,241.42 |
| Total Quantity | 37,820 |
| Profit Margin | 12.47% |
| Average Discount | 15.63% |
| Loss-Making Records | 18.73% |

## 4. Key findings

- West is the highest-sales region.
- Consumer is the highest-sales segment.
- Technology has the highest category profit.
- Furniture has the lowest category profit.
- Tables has the lowest sub-category profit.
- Texas is the lowest-profit state.
- Philadelphia is the lowest-profit city.
- Aggregate margins become negative from the 21-30% discount band upward.
- Profit and Discount have a negative Pearson correlation of approximately -0.220.

## 5. Delivered components

- Business requirements and question mapping.
- Raw and processed data areas.
- Reusable cleaning and feature-engineering modules.
- EDA and business-analysis modules.
- Nine static Python charts.
- Flask REST API.
- Responsive Plotly dashboard.
- API filtering and same-origin frontend serving.
- Technical, API, testing, architecture, and deployment documentation.
- Automated test suite with 15 passing tests.

## 6. Business recommendations

1. Set discount guardrails around 20%.
2. Review low-profit sub-categories and improve pricing or cost controls.
3. Target Texas, Ohio, Pennsylvania, Illinois, Philadelphia, and Houston for local intervention.
4. Protect Technology and Office Supplies margins.
5. Investigate Furniture as the weakest category by margin.
6. Enrich the dataset with Order Date, Order ID, Customer ID, cost, and freight fields.

## 7. Limitations

The source has no order date, customer ID, order ID, or cost field. Therefore, the project does not claim order counts, average order value, trends, customer retention, or causal cost relationships.

## 8. Future enhancements

- Add order and customer identifiers.
- Add Order Date and cost/freight measures.
- Create monthly and yearly trend dashboards.
- Add customer cohort and repeat-purchase analysis.
- Add forecasting and scenario modeling.
- Move to a database-backed ingestion layer.
- Add authentication and role-based access.
- Add an automated data refresh and CI/CD pipeline.
- Add more dashboard export options.

## 9. Final status

All twelve milestones have completed project deliverables in the interactive execution workflow.
