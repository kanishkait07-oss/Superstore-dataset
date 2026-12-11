# Project Scope

## Included

- Raw and processed data areas.
- Pandas loading, validation, cleaning, feature engineering, and KPI modules.
- Flask API backend.
- Plotly.js frontend.
- EDA and business reports.
- Function and architecture documentation.
- Automated testing and dashboard validation.

## Source-data constraints

The current CSV contains:

- 9,994 source records.
- 13 columns.
- No `Order Date`.
- No `Customer ID`.
- No `Order ID`.
- No explicit cost field.

The project must not invent these fields or fabricate dates and customer behavior. Unsupported analysis will remain clearly documented as blocked.

## Acceptance criteria

- Milestone 1 approvals are explicit and milestone-by-milestone.
- All business requirements trace to source columns or are marked blocked.
- Later milestones do not begin without user approval.
- Final implementation is reproducible through documented commands.

## Assumptions

- The CSV is the authoritative source for all implemented calculations.
- The United States is the country represented by the dataset.
- Discount is stored as a decimal fraction.
- Profit and Sales are numeric transaction values.
- Reproducibility is more important than unsupported estimates.
