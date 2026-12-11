# Milestone 3: Data Preprocessing Report

## 1. Business question

How can the raw Superstore dataset be cleaned and enriched while preserving the original source and creating reusable analytical fields?

## 2. Processing approach

The pipeline performs these steps:

1. Load `data/raw/SampleSuperstore.csv`.
2. Preserve the raw CSV without modification.
3. Standardize column names to lowercase snake_case.
4. Trim whitespace in text fields.
5. Convert numeric fields to numeric types.
6. Remove records missing critical Sales, Profit, or Quantity values.
7. Remove fully duplicated rows.
8. Validate discounts, sales, quantity, and profit.
9. Add derived analytical fields.
10. Save `data/processed/superstore_clean.csv`.

## 3. Python code

```python
from backend.data_cleaning import (
    clean_superstore_data,
    load_raw_data,
    validate_data,
)
from backend.feature_engineering import add_analytical_features

raw = load_raw_data("data/raw/SampleSuperstore.csv")
cleaned = clean_superstore_data(raw)
processed = add_analytical_features(cleaned)
validation = validate_data(processed)
processed.to_csv("data/processed/superstore_clean.csv", index=False)
```

## 4. Cleaning decisions

| Issue | Decision | Reason |
|---|---|---|
| Missing values | 0 found | No imputation required |
| Duplicate rows | Remove 17 | Full-row duplicates cannot represent additional transactions |
| Missing critical values | Drop affected rows | Sales, Profit, and Quantity are required for KPIs |
| Text whitespace | Trim and normalize | Prevent category mismatch |
| Column names | Convert to snake_case | Make code reusable and beginner-friendly |
| Negative profit | Retain and flag | Negative profit is a valid business-loss signal |
| Invalid discount | Flag outside 0-1 | No invalid source values were found |
| Negative sales/quantity | Flag but do not silently remove | No source values were found |

## 5. Derived fields

| Field | Formula or rule |
|---|---|
| profit_margin_pct | Profit / Sales * 100 |
| profit_per_unit | Profit / Quantity |
| discount_band | 0%; 1-20%; 21-30%; 31-40%; 41-50%; Above 50% |
| negative_profit | True when Profit is below zero |
| is_loss_making | True when Profit is below zero |

## 6. Expected validation

- Raw rows remain 9,994.
- Cleaned rows should be 9,977 after duplicate removal.
- Missing critical values should be zero.
- Duplicate rows should be zero.
- Invalid discount values should be zero.
- Negative-profit rows should remain 1,869 after duplicate removal.

## 7. Date conversion

No date conversion was performed because the source CSV has no Order Date column.

## 8. Spelling and category checks

No conflicting spellings or capitalization inconsistencies were detected during Milestone 2. Category labels were trimmed but not manually altered.

## 9. Output

- Original source: `data/raw/SampleSuperstore.csv`
- Cleaned output: `data/processed/superstore_clean.csv`
