"""Business analysis functions based on actual Superstore data."""

from pathlib import Path
import json
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from kpi_calculations import calculate_core_kpis


def aggregate_by(df, column):
    """Aggregate sales and profit for a categorical column.

    Input:
        df (pandas.DataFrame): Cleaned Superstore data.
        column (str): Grouping column.

    Output:
        pandas.DataFrame: Sales, profit, quantity, margin, and record count.

    Return type:
        pandas.DataFrame

    Processing:
        Group rows and calculate totals and profit margin.

    Dependencies:
        pandas

    Error handling:
        Raises KeyError if the column is missing.

    Example:
        table = aggregate_by(df, "region")
    """
    table = df.groupby(column, observed=True, as_index=False).agg(
        sales=("sales", "sum"),
        profit=("profit", "sum"),
        quantity=("quantity", "sum"),
        records=("sales", "size"),
    )
    table["profit_margin_pct"] = table["profit"] / table["sales"] * 100
    return table


def discount_analysis(df):
    """Analyze profitability across discount bands.

    Input:
        df (pandas.DataFrame): Cleaned Superstore data.

    Output:
        pandas.DataFrame: Band-level sales, profit, margin, and record count.

    Return type:
        pandas.DataFrame

    Processing:
        Group by discount_band and calculate weighted totals and margins.

    Dependencies:
        pandas

    Example:
        table = discount_analysis(df)
    """
    table = df.groupby("discount_band", observed=True, as_index=False).agg(
        sales=("sales", "sum"),
        profit=("profit", "sum"),
        records=("sales", "size"),
    )
    table["profit_margin_pct"] = table["profit"] / table["sales"] * 100
    band_order = [
        "0%",
        "1-20%",
        "21-30%",
        "31-40%",
        "41-50%",
        "Above 50%",
    ]
    return table.assign(
        order=table["discount_band"].map(
            {name: index for index, name in enumerate(band_order)}
        )
    ).sort_values("order").drop(columns="order")


def answer_supported_questions(df):
    """Answer all business questions supported by the source fields.

    Input:
        df (pandas.DataFrame): Cleaned Superstore data.

    Output:
        dict: KPI values and ranked performance tables.

    Return type:
        dict

    Processing:
        Calculate KPIs and category, segment, region, sub-category,
        state, city, ship-mode, and discount-band rankings.

    Dependencies:
        pandas and kpi_calculations

    Error handling:
        Unsupported time/customer/order fields remain null or are described.

    Example:
        answers = answer_supported_questions(df)
    """
    kpis = calculate_core_kpis(df)
    category = aggregate_by(df, "category")
    segment = aggregate_by(df, "segment")
    region = aggregate_by(df, "region")
    subcategory = aggregate_by(df, "sub_category")
    state = aggregate_by(df, "state")
    city = aggregate_by(df, "city")
    shipping = aggregate_by(df, "ship_mode")
    discounts = discount_analysis(df)

    high_sales_low_profit = subcategory[
        (subcategory["sales"] >= subcategory["sales"].median())
        & (subcategory["profit"] <= subcategory["profit"].median())
    ].sort_values("sales", ascending=False)

    return {
        "kpis": kpis,
        "category": category.to_dict("records"),
        "segment": segment.to_dict("records"),
        "region": region.to_dict("records"),
        "subcategory": subcategory.to_dict("records"),
        "top_profit_subcategories": subcategory.nlargest(
            5, "profit"
        ).to_dict("records"),
        "bottom_profit_subcategories": subcategory.nsmallest(
            5, "profit"
        ).to_dict("records"),
        "bottom_states": state.nsmallest(10, "profit").to_dict("records"),
        "bottom_cities": city.nsmallest(10, "profit").to_dict("records"),
        "shipping": shipping.to_dict("records"),
        "discounts": discounts.to_dict("records"),
        "high_sales_low_profit": high_sales_low_profit.to_dict("records"),
        "unsupported": {
            "monthly_and_yearly_trends":
                "Order Date is not present.",
            "total_orders_and_average_order_value":
                "Order ID is not present.",
            "customer_analysis":
                "Customer ID is not present.",
        },
    }


def generate_business_insights_report(answers):
    """Generate a markdown business insights report.

    Input:
        answers (dict): Ranked performance and KPI outputs.

    Output:
        str: Markdown report.

    Return type:
        str

    Processing:
        Format actual KPIs and rankings and add evidence-based recommendations.

    Dependencies:
        json-compatible answer dictionary

    Example:
        report = generate_business_insights_report(answers)
    """
    kpis = answers["kpis"]
    category = pd.DataFrame(answers["category"])
    segment = pd.DataFrame(answers["segment"])
    region = pd.DataFrame(answers["region"])
    subcategory = pd.DataFrame(answers["subcategory"])
    states = pd.DataFrame(answers["bottom_states"])
    cities = pd.DataFrame(answers["bottom_cities"])
    shipping = pd.DataFrame(answers["shipping"])
    discounts = pd.DataFrame(answers["discounts"])

    top_category = category.loc[category["profit"].idxmax()]
    lowest_category = category.loc[category["profit"].idxmin()]
    top_segment = segment.loc[segment["sales"].idxmax()]
    top_region = region.loc[region["sales"].idxmax()]
    lowest_subcategory = subcategory.loc[subcategory["profit"].idxmin()]
    highest_subcategory = subcategory.loc[subcategory["profit"].idxmax()]
    worst_state = states.loc[states["profit"].idxmin()]
    worst_city = cities.loc[cities["profit"].idxmin()]

    report = [
        "# Milestone 5: Business Analytics and Insights",
        "",
        "## 1. Executive KPIs",
        "",
        f"- Total Sales: ${kpis['total_sales']:,.2f}",
        f"- Total Profit: ${kpis['total_profit']:,.2f}",
        f"- Total Quantity: {kpis['total_quantity']:,}",
        f"- Profit Margin: {kpis['profit_margin_pct']:.2f}%",
        f"- Average Discount: {kpis['average_discount_pct']:.2f}%",
        f"- Loss-Making Records: {kpis['loss_transaction_rate_pct']:.2f}% "
        f"({int(kpis['loss_transaction_rate_pct'] * kpis['record_count'] / 100):,} records)",
        "- Total Orders: Not available because Order ID is absent",
        "- Average Order Value: Not available because Order ID is absent",
        "",
        "## 2. Sales analysis",
        "",
        f"- The {top_region['region']} region has the highest sales "
        f"at ${top_region['sales']:,.2f}.",
        f"- The {top_segment['segment']} segment has the highest sales "
        f"at ${top_segment['sales']:,.2f}.",
        "",
        "## 3. Profit analysis",
        "",
        f"- {top_category['category']} has the highest category profit.",
        f"- {lowest_category['category']} has the lowest category profit.",
        f"- {highest_subcategory['sub_category']} has the highest sub-category profit.",
        f"- {lowest_subcategory['sub_category']} has the lowest sub-category profit.",
        f"- {worst_state['state']} is the lowest-profit state.",
        f"- {worst_city['city']} is the lowest-profit city.",
        "",
        "## 4. Category performance",
        "",
        "| Category | Sales | Profit | Margin |",
        "|---|---:|---:|---:|",
    ]
    for row in category.sort_values("sales", ascending=False).itertuples(index=False):
        report.append(
            f"| {row.category} | ${row.sales:,.2f} | "
            f"${row.profit:,.2f} | {row.profit_margin_pct:.2f}% |"
        )

    report.extend(["", "## 5. Discount analysis", "", "| Discount band | Sales | Profit | Margin |",
                   "|---|---:|---:|---:|"])
    for row in discounts.itertuples(index=False):
        report.append(
            f"| {row.discount_band} | ${row.sales:,.2f} | "
            f"${row.profit:,.2f} | {row.profit_margin_pct:.2f}% |"
        )

    report.extend(["", "## 6. Shipping analysis", "", "| Ship mode | Sales | Profit | Margin |",
                   "|---|---:|---:|---:|"])
    for row in shipping.sort_values("profit", ascending=False).itertuples(index=False):
        report.append(
            f"| {row.ship_mode} | ${row.sales:,.2f} | "
            f"${row.profit:,.2f} | {row.profit_margin_pct:.2f}% |"
        )

    report.extend(["", "## 7. High-sales, low-profit sub-categories", "",
                   "| Sub-Category | Sales | Profit | Margin |",
                   "|---|---:|---:|---:|"])
    high_sales_low_profit = pd.DataFrame(answers["high_sales_low_profit"])
    for row in high_sales_low_profit.itertuples(index=False):
        report.append(
            f"| {row.sub_category} | ${row.sales:,.2f} | "
            f"${row.profit:,.2f} | {row.profit_margin_pct:.2f}% |"
        )

    report.extend(
        [
            "",
            "## 8. Lowest-profit states",
            "",
            "| State | Sales | Profit | Margin |",
            "|---|---:|---:|---:|",
        ]
    )
    for row in states.itertuples(index=False):
        report.append(
            f"| {row.state} | ${row.sales:,.2f} | "
            f"${row.profit:,.2f} | {row.profit_margin_pct:.2f}% |"
        )

    report.extend(
        [
            "",
            "## 9. Actionable recommendations",
            "",
            "1. Review Tables and other negative-profit product economics before increasing sales effort.",
            "2. Review discount policy by band and prevent repeat erosion in low-margin bands.",
            "3. Use the Central and loss-making-state findings to prioritize regional remediation.",
            "4. Protect high-margin categories and segments while reducing losses in Furniture.",
            "5. Audit Philadelphia, Houston, and San Antonio for local assortment and discount factors.",
            "6. Enrich the dataset with Order Date, Order ID, Customer ID, and cost fields.",
            "",
            "## 10. Unsupported analysis",
            "",
            "- Monthly and yearly sales trends cannot be calculated without Order Date.",
            "- Total valid orders and Average Order Value cannot be calculated without Order ID.",
            "- Customer contribution and repeat behavior cannot be calculated without Customer ID.",
        ]
    )
    return "\n".join(report)


def main():
    """Generate Milestone 5 business analytics outputs."""
    reports = ROOT / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(ROOT / "data" / "processed" / "superstore_clean.csv")
    answers = answer_supported_questions(df)

    (reports / "business_analysis.json").write_text(
        json.dumps(answers, indent=2),
        encoding="utf-8",
    )
    report = generate_business_insights_report(answers)
    (reports / "business_insights.md").write_text(report, encoding="utf-8")

    print(f"Business analysis completed for {len(df):,} records.")
    print(f"Report: {reports / 'business_insights.md'}")


if __name__ == "__main__":
    main()
