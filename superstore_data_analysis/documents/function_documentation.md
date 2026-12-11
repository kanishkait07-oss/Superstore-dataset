# Function-Level Documentation

## `load_raw_data(file_path)`

- Purpose: Load the source CSV.
- Input: `file_path` - string or Path.
- Output: Raw pandas DataFrame.
- Processing: Read CSV and reject empty input.
- Dependencies: pandas.
- Error handling: Raises `ValueError` for an empty dataset.

## `standardize_column_names(df)`

- Purpose: Convert names to lowercase snake_case.
- Input: `df` - pandas DataFrame.
- Output: Standardized DataFrame copy.
- Dependencies: pandas.
- Example: `standardize_column_names(raw_df)`.

## `clean_strings(df)`

- Purpose: Trim text and normalize whitespace.
- Input: `df` - pandas DataFrame.
- Output: Cleaned text DataFrame copy.
- Dependencies: pandas.

## `convert_data_types(df)`

- Purpose: Convert numeric fields and postal codes.
- Input: `df` - pandas DataFrame.
- Output: Typed DataFrame copy.
- Dependencies: pandas.

## `handle_missing_values(df)`

- Purpose: Remove rows missing critical measures.
- Input: `df` - pandas DataFrame.
- Output: Complete critical-measure rows.
- Dependencies: pandas.

## `remove_duplicates(df)`

- Purpose: Remove complete duplicate rows.
- Input: `df` - pandas DataFrame.
- Output: Unique DataFrame copy.
- Dependencies: pandas.

## `validate_data(df)`

- Purpose: Return data-quality counts.
- Input: `df` - pandas DataFrame.
- Output: Dictionary of validation results.
- Dependencies: pandas.

## `calculate_profit_margin(sales, profit)`

- Purpose: Safely calculate profit margin percentages.
- Input: `sales` and `profit` - array-like values.
- Output: NumPy array.
- Dependencies: NumPy.
- Error handling: Sales of zero return zero margin.

## `assign_discount_band(discount)`

- Purpose: Convert discount fractions into readable bands.
- Input: `discount` - array-like values.
- Output: pandas categorical Series.
- Dependencies: pandas.

## `add_analytical_features(df)`

- Purpose: Add margin, unit profit, discount band, and loss flags.
- Input: `df` - pandas DataFrame.
- Output: Feature-engineered DataFrame.
- Dependencies: pandas and NumPy.

## `calculate_core_kpis(df)`

- Purpose: Calculate executive KPIs.
- Input: `df` - pandas DataFrame.
- Output: KPI dictionary.
- Processing: Sum Sales, Profit, and Quantity; calculate margin and loss rate.
- Dependencies: pandas.

## `aggregate_by(df, column)`

- Purpose: Aggregate Sales and Profit by a category.
- Input: `df` - pandas DataFrame; `column` - group name.
- Output: Aggregate DataFrame.
- Dependencies: pandas.

## `discount_analysis(df)`

- Purpose: Aggregate profitability by discount band.
- Input: `df` - pandas DataFrame.
- Output: Ordered discount-band DataFrame.
- Dependencies: pandas.

## `answer_supported_questions(df)`

- Purpose: Prepare measured answers to supported business questions.
- Input: `df` - pandas DataFrame.
- Output: JSON-compatible dictionary.
- Dependencies: pandas and KPI modules.
- Unsupported areas: explicitly identified in the output.

## `numerical_summary(df)`

- Purpose: Describe numerical distributions.
- Input: `df` - pandas DataFrame.
- Output: Descriptive statistics DataFrame.

## `categorical_summary(df)`

- Purpose: Count categorical cardinality and top values.
- Input: `df` - pandas DataFrame.
- Output: Categorical summary DataFrame.

## `correlation_analysis(df)`

- Purpose: Calculate Pearson correlation.
- Input: `df` - pandas DataFrame.
- Output: Correlation matrix.

## `detect_outliers_iqr(df, column)`

- Purpose: Detect outliers using IQR fences.
- Input: `df` and a numerical `column`.
- Output: Lower fence, upper fence, and outlier count.

## `load_processed_dataset()`

- Purpose: Load the processed CSV.
- Input: None.
- Output: pandas DataFrame.
- Error handling: Raises `FileNotFoundError` or `ValueError`.

## `validate_processed_dataset(df)`

- Purpose: Validate required columns and data quality.
- Input: `df` - pandas DataFrame.
- Output: Validation dictionary.

## `aggregate_records(df, column)`

- Purpose: Return JSON-ready backend aggregates.
- Input: `df` - pandas DataFrame; `column` - string.
- Output: List of dictionaries.

## `build_dashboard_payload(df, kpis)`

- Purpose: Assemble the complete frontend payload.
- Input: `df` - pandas DataFrame; `kpis` - dictionary.
- Output: Dashboard JSON dictionary.

## Flask routes

- `health()`: Check backend status.
- `kpis()`: Return core KPI JSON.
- `dashboard()`: Filter and return the complete dashboard payload.
- `category()`: Return category aggregates.
- `segment()`: Return segment aggregates.
- `region()`: Return region aggregates.
- `discount()`: Return discount-band aggregates.
- `subcategory()`: Return sub-category aggregates.
- `frontend_index()`: Serve the dashboard.
- `frontend_css(file_name)`: Serve stylesheets.
- `frontend_js(file_name)`: Serve JavaScript.
