# Business Requirements Document

## 1. Business overview

The Superstore is a US retail/e-commerce business selling Furniture, Office Supplies, and Technology products through multiple customer segments and shipping modes. Management needs a reproducible analytics platform to understand sales, profitability, discount effects, products, customers, regions, and operational performance.

## 2. Business objectives

- Improve visibility of sales and profit performance.
- Identify profitable and loss-making categories and sub-categories.
- Detect discount policies associated with poor profitability.
- Compare customer-segment and regional performance.
- Identify low-performing states and cities.
- Translate analytical evidence into operational recommendations.
- Provide an interactive, responsive management dashboard.

## 3. Project scope

### In scope

- Source validation and cleaning.
- EDA and business analysis.
- Category, segment, region, product, state, city, ship-mode, and discount analysis.
- Flask REST APIs.
- Plotly.js dashboard with filters.
- Reports and technical documentation.
- Testing and validation.

### Out of scope

- Live order-system integration.
- Monthly or yearly trends until an order date is available.
- Repeat-customer analysis until customer identifiers are available.
- Forecasting from a dataset without time and customer identifiers.
- Causal claims where observational data cannot prove causation.

## 4. Stakeholders

| Stakeholder | Interest |
|---|---|
| Executive leadership | Enterprise profit and growth decisions |
| Sales leadership | Regional, segment, and customer strategy |
| Category managers | Pricing, assortment, and product decisions |
| Finance | Profit margin and discount governance |
| Operations | Shipping and fulfillment performance |
| Analytics team | Reusable processing and reporting |

## 5. Functional requirements

| ID | Requirement |
|---|---|
| BR-F01 | Load the Superstore CSV into Pandas |
| BR-F02 | Detect and clean data-quality issues |
| BR-F03 | Remove duplicate records and preserve a raw copy |
| BR-F04 | Calculate sales, profit, quantity, margin, and discount KPIs |
| BR-F05 | Produce category, segment, region, product, and geographic aggregates |
| BR-F06 | Expose aggregates through Flask REST endpoints |
| BR-F07 | Render KPI cards and interactive Plotly charts |
| BR-F08 | Support available region, segment, and category filters |
| BR-F09 | Cross-check dashboard metrics against backend calculations |
| BR-F10 | Generate markdown reports with actual analysis evidence |

## 6. Non-functional requirements

- Beginner-friendly, modular Python code.
- Relative paths and documented setup commands.
- Responsive frontend layout.
- Deterministic data transformations.
- JSON and CSV export support.
- Clear API and error handling.
- Explicit handling of unavailable source fields.

## 7. Expected business outcomes

- Faster management review.
- Evidence-based discount control.
- Identification of products and locations requiring intervention.
- A reusable foundation for future enriched datasets.
