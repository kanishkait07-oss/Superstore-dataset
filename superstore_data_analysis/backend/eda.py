"""Exploratory data analysis functions for Milestone 4."""

import json
from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "superstore_clean.csv"
REPORTS_PATH = ROOT / "reports"


def load_processed_data(file_path=DATA_PATH):
    """Load the processed Superstore dataset.

    Input:
        file_path (str or Path): Path to the cleaned CSV.

    Output:
        pandas.DataFrame: Processed dataset.

    Return type:
        pandas.DataFrame

    Processing:
        Read the CSV and verify that it is not empty.

    Dependencies:
        pandas

    Error handling:
        Raises ValueError when the dataset is empty.

    Example:
        df = load_processed_data()
    """
    df = pd.read_csv(file_path)
    if df.empty:
        raise ValueError("The processed dataset is empty.")
    return df


def numerical_summary(df):
    """Generate summary statistics for numerical columns.

    Input:
        df (pandas.DataFrame): Processed Superstore data.

    Output:
        pandas.DataFrame: Count, mean, standard deviation, minimum,
        quartiles, and maximum.

    Return type:
        pandas.DataFrame

    Processing:
        Select numerical columns and transpose their descriptive summary.

    Dependencies:
        pandas

    Error handling:
        Excludes non-numerical columns automatically.

    Example:
        summary = numerical_summary(df)
    """
    columns = [
        "sales",
        "quantity",
        "discount",
        "profit",
        "profit_margin_pct",
        "profit_per_unit",
    ]
    return df[columns].describe().T


def categorical_summary(df):
    """Summarize categorical cardinality and top values.

    Input:
        df (pandas.DataFrame): Processed Superstore data.

    Output:
        pandas.DataFrame: Unique, missing, and most-frequent value counts.

    Return type:
        pandas.DataFrame

    Processing:
        Count unique and missing values and identify each column's mode.

    Dependencies:
        pandas

    Example:
        summary = categorical_summary(df)
    """
    columns = [
        "ship_mode",
        "segment",
        "region",
        "category",
        "sub_category",
        "state",
        "city",
    ]
    rows = []
    for column in columns:
        mode = df[column].mode()
        rows.append(
            {
                "column": column,
                "unique_values": int(df[column].nunique()),
                "missing_values": int(df[column].isna().sum()),
                "top_value": mode.iloc[0] if not mode.empty else None,
                "top_frequency": int(df[column].value_counts().iloc[0]),
            }
        )
    return pd.DataFrame(rows)


def aggregate_performance(df, group_column):
    """Aggregate Sales, Profit, Quantity, margin, and record count.

    Input:
        df (pandas.DataFrame): Processed Superstore data.
        group_column (str): Column used for grouping.

    Output:
        pandas.DataFrame: Performance table sorted by Sales descending.

    Return type:
        pandas.DataFrame

    Processing:
        Group by the requested column and calculate sums and weighted margin.

    Dependencies:
        pandas

    Error handling:
        Raises KeyError through Pandas if group_column is missing.

    Example:
        region = aggregate_performance(df, "region")
    """
    result = (
        df.groupby(group_column, observed=True, as_index=False)
        .agg(
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            quantity=("quantity", "sum"),
            records=("sales", "size"),
        )
    )
    result["profit_margin_pct"] = result["profit"] / result["sales"] * 100
    return result.sort_values("sales", ascending=False)


def correlation_analysis(df):
    """Calculate correlations among numerical measures.

    Input:
        df (pandas.DataFrame): Processed Superstore data.

    Output:
        pandas.DataFrame: Pearson correlation matrix.

    Return type:
        pandas.DataFrame

    Processing:
        Calculate pairwise Pearson correlations for key numerical fields.

    Dependencies:
        pandas

    Example:
        correlations = correlation_analysis(df)
    """
    columns = ["sales", "quantity", "discount", "profit", "profit_margin_pct"]
    return df[columns].corr(method="pearson")


def detect_outliers_iqr(df, column):
    """Identify outliers using the IQR rule.

    Input:
        df (pandas.DataFrame): Processed Superstore data.
        column (str): Numerical column to inspect.

    Output:
        tuple: Lower fence, upper fence, and outlier row count.

    Return type:
        tuple[float, float, int]

    Processing:
        Calculate Q1 and Q3, IQR, and lower/upper fences.

    Dependencies:
        pandas

    Example:
        lower, upper, count = detect_outliers_iqr(df, "sales")
    """
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    count = int(((df[column] < lower) | (df[column] > upper)).sum())
    return float(lower), float(upper), count


def build_eda_results(df):
    """Build a dictionary of core EDA outputs.

    Input:
        df (pandas.DataFrame): Processed Superstore data.

    Output:
        dict: Summaries and ranked aggregates.

    Return type:
        dict

    Processing:
        Combine numerical, categorical, correlation, geographic, product,
        segment, category, and discount analyses.

    Dependencies:
        Functions in this module

    Example:
        results = build_eda_results(df)
    """
    category = aggregate_performance(df, "category")
    segment = aggregate_performance(df, "segment")
    region = aggregate_performance(df, "region")
    subcategory = aggregate_performance(df, "sub_category")
    state = aggregate_performance(df, "state").sort_values("profit")
    city = aggregate_performance(df, "city").sort_values("profit")
    discount = (
        df.groupby("discount_band", observed=True, as_index=False)
        .agg(
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            records=("sales", "size"),
        )
    )
    discount["profit_margin_pct"] = (
        discount["profit"] / discount["sales"] * 100
    )

    sales_lower, sales_upper, sales_outliers = detect_outliers_iqr(df, "sales")
    profit_lower, profit_upper, profit_outliers = detect_outliers_iqr(df, "profit")

    return {
        "row_count": int(len(df)),
        "numerical_summary": numerical_summary(df).to_dict("index"),
        "categorical_summary": categorical_summary(df).to_dict("records"),
        "correlation": correlation_analysis(df).to_dict(),
        "category": category.to_dict("records"),
        "segment": segment.to_dict("records"),
        "region": region.to_dict("records"),
        "subcategory": subcategory.to_dict("records"),
        "bottom_states": state.head(10).to_dict("records"),
        "bottom_cities": city.head(10).to_dict("records"),
        "discount": discount.to_dict("records"),
        "loss_record_count": int((df["profit"] < 0).sum()),
        "loss_record_rate_pct": float((df["profit"] < 0).mean() * 100),
        "sales_outliers": {
            "lower_fence": sales_lower,
            "upper_fence": sales_upper,
            "count": sales_outliers,
        },
        "profit_outliers": {
            "lower_fence": profit_lower,
            "upper_fence": profit_upper,
            "count": profit_outliers,
        },
    }


def generate_markdown_report(df, results):
    """Generate the Milestone 4 markdown report.

    Input:
        df (pandas.DataFrame): Processed dataset.
        results (dict): EDA outputs.

    Output:
        str: Markdown-formatted report.

    Return type:
        str

    Processing:
        Format key tables and actual findings from the results dictionary.

    Dependencies:
        pandas and JSON-compatible results

    Example:
        report = generate_markdown_report(df, results)
    """
    category = pd.DataFrame(results["category"])
    segment = pd.DataFrame(results["segment"])
    region = pd.DataFrame(results["region"])
    subcategory = pd.DataFrame(results["subcategory"])
    bottom_states = pd.DataFrame(results["bottom_states"])
    bottom_cities = pd.DataFrame(results["bottom_cities"])

    top_category_profit = category.loc[category["profit"].idxmax()]
    lowest_category_profit = category.loc[category["profit"].idxmin()]
    top_segment = segment.loc[segment["sales"].idxmax()]
    top_region = region.loc[region["sales"].idxmax()]
    lowest_subcategory = subcategory.loc[subcategory["profit"].idxmin()]
    strongest_subcategory = subcategory.loc[subcategory["profit"].idxmax()]

    correlations = results["correlation"]
    sales_discount = correlations["sales"]["discount"]
    profit_discount = correlations["profit"]["discount"]
    sales_profit = correlations["sales"]["profit"]

    lines = [
        "# Milestone 4: Exploratory Data Analysis Report",
        "",
        "## 1. Business question",
        "",
        "What patterns in sales, profit, discounts, segments, regions, and products are supported by the cleaned dataset?",
        "",
        "## 2. Analytical approach",
        "",
        "- Univariate: numerical distributions and categorical frequencies.",
        "- Bivariate: sales/profit by category, segment, region, and discount.",
        "- Multivariate: correlation matrix and combined sales-profit-margin comparisons.",
        "- Negative-profit and IQR outlier checks.",
        "",
        "## 3. Dataset scale",
        "",
        f"- Processed rows: {results['row_count']:,}",
        f"- Loss-making records: {results['loss_record_count']:,}",
        f"- Loss-making record rate: {results['loss_record_rate_pct']:.2f}%",
        "",
        "## 4. Numerical summary",
        "",
        "| Measure | Count | Mean | Std. Dev. | Minimum | Median | Maximum |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for measure, values in results["numerical_summary"].items():
        lines.append(
            f"| {measure} | {values['count']:.0f} | {values['mean']:.2f} | "
            f"{values['std']:.2f} | {values['min']:.2f} | "
            f"{values['50%']:.2f} | {values['max']:.2f} |"
        )

    lines.extend(
        [
            "",
            "## 5. Categorical analysis",
            "",
            "| Column | Unique | Missing | Top value | Frequency |",
            "|---|---:|---:|---|---:|",
        ]
    )
    for row in results["categorical_summary"]:
        lines.append(
            f"| {row['column']} | {row['unique_values']} | "
            f"{row['missing_values']} | {row['top_value']} | "
            f"{row['top_frequency']} |"
        )

    lines.extend(
        [
            "",
            "## 6. Category performance",
            "",
            "| Category | Sales | Profit | Quantity | Margin |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for row in category.sort_values("sales", ascending=False).itertuples(index=False):
        lines.append(
            f"| {row.category} | ${row.sales:,.2f} | ${row.profit:,.2f} | "
            f"{row.quantity:,} | {row.profit_margin_pct:.2f}% |"
        )

    lines.extend(
        [
            "",
            "## 7. Segment performance",
            "",
            "| Segment | Sales | Profit | Quantity | Margin |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for row in segment.sort_values("sales", ascending=False).itertuples(index=False):
        lines.append(
            f"| {row.segment} | ${row.sales:,.2f} | ${row.profit:,.2f} | "
            f"{row.quantity:,} | {row.profit_margin_pct:.2f}% |"
        )

    lines.extend(
        [
            "",
            "## 8. Regional performance",
            "",
            "| Region | Sales | Profit | Quantity | Margin |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for row in region.sort_values("sales", ascending=False).itertuples(index=False):
        lines.append(
            f"| {row.region} | ${row.sales:,.2f} | ${row.profit:,.2f} | "
            f"{row.quantity:,} | {row.profit_margin_pct:.2f}% |"
        )

    lines.extend(
        [
            "",
            "## 9. Product performance",
            "",
            "| Sub-Category | Sales | Profit | Quantity | Margin |",
            "|---|---:|---:|---:|---:|",
        ]
    )
    for row in subcategory.sort_values("profit").head(10).itertuples(index=False):
        lines.append(
            f"| {row.sub_category} | ${row.sales:,.2f} | ${row.profit:,.2f} | "
            f"{row.quantity:,} | {row.profit_margin_pct:.2f}% |"
        )

    lines.extend(
        [
            "",
            "## 10. Lowest-profit states",
            "",
            "| State | Sales | Profit | Margin |",
            "|---|---:|---:|---:|",
        ]
    )
    for row in bottom_states.itertuples(index=False):
        lines.append(
            f"| {row.state} | ${row.sales:,.2f} | ${row.profit:,.2f} | "
            f"{row.profit_margin_pct:.2f}% |"
        )

    lines.extend(
        [
            "",
            "## 11. Lowest-profit cities",
            "",
            "| City | Sales | Profit | Margin |",
            "|---|---:|---:|---:|",
        ]
    )
    for row in bottom_cities.itertuples(index=False):
        lines.append(
            f"| {row.city} | ${row.sales:,.2f} | ${row.profit:,.2f} | "
            f"{row.profit_margin_pct:.2f}% |"
        )

    lines.extend(
        [
            "",
            "## 12. Correlation findings",
            "",
            f"- Sales and Profit Pearson correlation: {sales_profit:.3f}",
            f"- Sales and Discount Pearson correlation: {sales_discount:.3f}",
            f"- Profit and Discount Pearson correlation: {profit_discount:.3f}",
            "",
            "## 13. Outlier findings",
            "",
            f"- Sales IQR upper fence: ${results['sales_outliers']['upper_fence']:,.2f}; "
            f"{results['sales_outliers']['count']:,} outliers.",
            f"- Profit IQR fences: ${results['profit_outliers']['lower_fence']:,.2f} "
            f"to ${results['profit_outliers']['upper_fence']:,.2f}; "
            f"{results['profit_outliers']['count']:,} outliers.",
            "",
            "## 14. Measured conclusions",
            "",
            f"- {top_category_profit['category']} has the highest category profit.",
            f"- {lowest_category_profit['category']} has the lowest category profit.",
            f"- {top_segment['segment']} is the highest-sales segment.",
            f"- {top_region['region']} is the highest-sales region.",
            f"- {strongest_subcategory['sub_category']} has the highest sub-category profit.",
            f"- {lowest_subcategory['sub_category']} has the lowest sub-category profit.",
            "",
            "## 15. Limitations",
            "",
            "- Trend analysis is blocked because Order Date is unavailable.",
            "- Customer analysis is blocked because Customer ID is unavailable.",
            "- Order-level AOV and order count are blocked because Order ID is unavailable.",
            "- Correlation and aggregate patterns are descriptive, not causal.",
        ]
    )
    return "\n".join(lines)


def main():
    """Run Milestone 4 EDA and save report and JSON outputs."""
    REPORTS_PATH.mkdir(parents=True, exist_ok=True)
    df = load_processed_data()
    results = build_eda_results(df)

    with (REPORTS_PATH / "eda_results.json").open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=2)

    report = generate_markdown_report(df, results)
    (REPORTS_PATH / "eda_report.md").write_text(report, encoding="utf-8")

    print(f"EDA completed for {len(df):,} records.")
    print(f"Report: {REPORTS_PATH / 'eda_report.md'}")


if __name__ == "__main__":
    main()
