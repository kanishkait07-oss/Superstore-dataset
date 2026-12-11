# Testing and Validation Documentation

## Current validation coverage

- Automated test suite: 15 tests passed.

### Data quality

- Raw shape: 9,994 rows and 13 columns.
- Missing critical values: zero.
- Invalid discounts: zero.
- Duplicate source rows: 17.
- Clean shape: 9,977 rows and 18 columns.
- Clean duplicate rows: zero.

### Preprocessing

- Raw and project copy are byte-identical.
- Derived columns are present.
- Negative-profit records are retained and flagged.
- Zero or invalid numeric edge handling is explicit.

### KPI cross-check

- Total Sales equals cleaned Sales sum.
- Total Profit equals cleaned Profit sum.
- Record count equals cleaned row count.
- Dashboard values come from the same backend calculations.

### API

- `/api/health`: HTTP 200 and valid state.
- `/api/kpis`: HTTP 200.
- `/api/dashboard`: HTTP 200.
- Region filter: HTTP 200 with 3,193 West records.
- Combined West/Consumer/Technology filter: HTTP 200.
- Unknown filter: HTTP 200 with zero-state payload.
- Frontend route and assets: HTTP 200.

## Planned automated tests

- `tests/test_data_cleaning.py`
- `tests/test_kpis.py`
- `tests/test_api.py`

Test approach:

1. Assertions for shape and columns.
2. Assertions for duplicate removal.
3. Assertions for discount and numeric ranges.
4. Assertions for KPI totals.
5. Flask test-client requests.
6. Unknown-route and unknown-filter tests.
7. Frontend asset availability checks.
