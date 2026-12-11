# Business Requirements Document (BRD)

## 1. Business overview

The organization sells furniture, office supplies, and technology products to consumer, corporate, and home-office customers across US regions. Management needs a consistent view of sales, profit, discounts, products, shipping modes, and geographic performance.

## 2. Business objectives

- Identify revenue and profit drivers.
- Detect loss-making categories, products, states, and cities.
- Quantify the relationship between discount and profitability.
- Compare customer segments and shipping modes.
- Provide an accessible executive dashboard.
- Document recommended actions supported by measured evidence.

## 3. Project scope

### In scope

- Data validation and cleaning.
- Exploratory and descriptive analysis.
- KPI calculation.
- Sales, profit, segment, product, regional, discount, and shipping analysis.
- Static and interactive dashboard outputs.
- Business interpretation and strategy recommendations.

### Out of scope

- Live database integration.
- Forecasting when date fields are unavailable.
- Individual-customer lifetime value when customer identifiers are unavailable.
- Causal claims about shipping or discount decisions.

## 4. Stakeholders

| Stakeholder | Responsibility |
|---|---|
| Executive leadership | Decide strategy and investment priorities |
| Sales leadership | Improve regional and segment performance |
| Category managers | Optimize assortment and pricing |
| Finance team | Validate margins and profitability |
| Operations team | Evaluate shipping and fulfillment choices |
| Analytics team | Maintain and enhance the analysis |

## 5. Business requirements

- Present total sales, profit, quantity, margin, and discount KPIs.
- Rank categories and sub-categories by sales and profit.
- Identify loss-making states and cities.
- Explain discount impact using aggregated and transaction-level views.
- Compare regions, segments, and shipping modes.
- Link every recommendation to dataset evidence.
- Export repeatable, machine-readable results.

## 6. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | Load and validate `dataset/SampleSuperstore.csv` |
| FR-02 | Remove fully duplicated records and calculate margin and profit-per-unit fields |
| FR-03 | Generate KPIs and aggregate tables |
| FR-04 | Display at least four KPI cards and eight interactive charts |
| FR-05 | Provide filters for region, segment, and category |
| FR-06 | Export analysis data as CSV and JSON |

## 7. Non-functional requirements

- Results must be deterministic and reproducible.
- Dashboard must be usable on desktop and mobile.
- Data transformation should require no manual spreadsheet editing.
- Source, methodology, and known limitations must be visible.
- Project setup should run through documented commands.

## 8. Expected business outcomes

- Faster identification of profitable and loss-making areas.
- Better discount-policy decisions.
- Improved category and regional action plans.
- A reusable analytics foundation for an enriched future dataset.
