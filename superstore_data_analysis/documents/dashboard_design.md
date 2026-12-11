# Dashboard Design

## Layout

- Fixed left navigation on desktop.
- Top-level title and available-filter controls.
- Four KPI cards.
- Two-column chart grid for desktop.
- Single-column layout on mobile.

## Color system

- Blue: positive emphasis and sales.
- Green: profit and positive margin.
- Red: loss and negative profit.
- Amber: discount or caution.
- Gray: supporting labels and borders.

## Components

1. KPI cards.
2. Region sales chart.
3. Category sales donut.
4. Segment sales bars.
5. Sub-category profit bars.
6. High-sales/low-profit risk chart.
7. Shipping margin chart.
8. State loss chart.
9. City loss chart.
10. Discount margin chart.

## Interaction

- Region, Segment, and Category dropdown filters.
- Filter changes trigger an API request.
- Loading state appears during fetch.
- Error state appears for API failure or invalid payload.
- Plotly charts resize responsively.

## Accessibility

- Semantic HTML sections.
- Descriptive labels for filters.
- Keyboard-operable controls.
- Text alternatives and chart titles.
