from pathlib import Path
import json

import numpy as np
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "dataset" / "SampleSuperstore.csv"
REPORTS = ROOT / "reports"


def clean_dataframe(df):
    df = df.copy()
    df["Postal Code"] = pd.to_numeric(df["Postal Code"], errors="coerce").astype("Int64")
    numeric = ["Sales", "Quantity", "Discount", "Profit"]
    for column in numeric:
        df[column] = pd.to_numeric(df[column], errors="coerce")
    df = df.drop_duplicates()
    df = df.dropna(subset=["Sales", "Profit", "Quantity"])
    df["Profit_Margin_Pct"] = np.where(
        df["Sales"] != 0,
        df["Profit"] / df["Sales"] * 100,
        0,
    )
    df["Profit_Per_Unit"] = np.where(
        df["Quantity"] != 0,
        df["Profit"] / df["Quantity"],
        0,
    )
    df["Discount_Band"] = pd.cut(
        df["Discount"],
        bins=[-0.001, 0, 0.20, 0.30, 0.40, 0.50, 1.001],
        labels=["0%", "1-20%", "21-30%", "31-40%", "41-50%", "Above 50%"],
    )
    return df


def aggregate_by(df, columns):
    return (
        df.groupby(columns, as_index=False, dropna=False, observed=True)
        .agg(
            Sales=("Sales", "sum"),
            Profit=("Profit", "sum"),
            Quantity=("Quantity", "sum"),
            Records=("Sales", "size"),
            Avg_Discount=("Discount", "mean"),
        )
        .assign(Profit_Margin_Pct=lambda x: np.where(x["Sales"] != 0, x["Profit"] / x["Sales"] * 100, 0))
    )


def records(table):
    return json.loads(table.replace({np.nan: None}).to_json(orient="records"))


def main():
    REPORTS.mkdir(parents=True, exist_ok=True)
    df = clean_dataframe(pd.read_csv(DATA_PATH))
    df.to_csv(REPORTS / "superstore_clean.csv", index=False)

    kpis = {
        "Total_Sales": float(df["Sales"].sum()),
        "Total_Profit": float(df["Profit"].sum()),
        "Total_Quantity": int(df["Quantity"].sum()),
        "Profit_Margin_Pct": float(df["Profit"].sum() / df["Sales"].sum() * 100),
        "Average_Discount_Pct": float(df["Discount"].mean() * 100),
        "Loss_Transaction_Rate_Pct": float((df["Profit"] < 0).mean() * 100),
        "Record_Count": int(len(df)),
    }

    category = aggregate_by(df, "Category")
    subcategory = aggregate_by(df, "Sub-Category")
    region = aggregate_by(df, "Region")
    segment = aggregate_by(df, "Segment")
    ship_mode = aggregate_by(df, "Ship Mode")
    discount = aggregate_by(df, "Discount_Band")
    state = aggregate_by(df, "State")
    city = aggregate_by(df, ["State", "City"])

    category = category.sort_values("Sales", ascending=False)
    subcategory = subcategory.sort_values("Sales", ascending=False)
    region = region.sort_values("Sales", ascending=False)
    segment = segment.sort_values("Sales", ascending=False)
    ship_mode = ship_mode.sort_values("Sales", ascending=False)
    discount = discount.sort_values("Discount_Band")
    state = state.sort_values("Profit", ascending=True)
    city = city.sort_values("Profit", ascending=True)

    top_products = subcategory.nlargest(10, "Profit")
    bottom_products = subcategory.nsmallest(10, "Profit")
    top_states = state.nsmallest(10, "Profit")
    top_cities = city.nsmallest(10, "Profit")
    high_sales_low_profit = subcategory.assign(
        Sales_Rank=lambda x: x["Sales"].rank(pct=True),
        Profit_Rank=lambda x: x["Profit"].rank(pct=True),
    ).query("Sales_Rank >= 0.50 and Profit_Rank <= 0.50").sort_values("Sales", ascending=False)

    dashboard = {
        "kpis": kpis,
        "records": records(df[[
            "Ship Mode", "Segment", "Country", "City", "State", "Postal Code",
            "Region", "Category", "Sub-Category", "Sales", "Quantity",
            "Discount", "Profit", "Profit_Margin_Pct", "Profit_Per_Unit",
            "Discount_Band",
        ]]),
        "category": records(category),
        "subcategory": records(subcategory),
        "region": records(region),
        "segment": records(segment),
        "shipMode": records(ship_mode),
        "discount": records(discount),
        "state": records(state),
        "city": records(city),
        "topProducts": records(top_products),
        "bottomProducts": records(bottom_products),
        "topLossStates": records(top_states),
        "topLossCities": records(top_cities),
        "highSalesLowProfit": records(high_sales_low_profit),
        "discountScatter": records(df[["Discount", "Profit_Margin_Pct", "Sales", "Sub-Category"]]),
        "limitations": {
            "timeSeries": "Order Date is not present in the source dataset.",
            "customerAnalysis": "Customer ID is not present in the source dataset.",
            "orderAnalysis": "Order ID is not present in the source dataset.",
        },
    }
    (REPORTS / "dashboard_data.json").write_text(
        json.dumps(dashboard, indent=2),
        encoding="utf-8",
    )

    best_category = category.loc[category["Profit"].idxmax(), "Category"]
    worst_category = category.loc[category["Profit"].idxmin(), "Category"]
    best_region = region.loc[region["Sales"].idxmax(), "Region"]
    worst_state = state.iloc[0]["State"]
    worst_subcategory = subcategory.loc[subcategory["Profit"].idxmin(), "Sub-Category"]
    discount_zero = df[df["Discount"] == 0]["Profit_Margin_Pct"].mean()
    discount_high = df[df["Discount"] >= 0.40]["Profit_Margin_Pct"].mean()

    insights = f"""# Generated Business Insights

- **Overall:** Sales are ${kpis['Total_Sales']:,.2f}, profit is ${kpis['Total_Profit']:,.2f}, and the overall margin is {kpis['Profit_Margin_Pct']:.2f}%.
- **Category:** {best_category} has the highest category profit, while {worst_category} has the lowest category profit.
- **Region:** {best_region} has the highest sales.
- **Product:** {worst_subcategory} has the lowest sub-category profit.
- **Geography:** {worst_state} has the lowest state-level profit.
- **Discount:** Average margin is {discount_zero:.2f}% at zero discount versus {discount_high:.2f}% at discounts of 40% or higher.
- **Losses:** {kpis['Loss_Transaction_Rate_Pct']:.2f}% of source records have negative profit.
- **Important limitation:** no Order Date, Customer ID, or Order ID fields are available, so trend and repeat-customer analysis cannot be responsibly derived.

## Recommended actions

1. Review discount thresholds, especially for discounts above 40%.
2. Audit low-profit sub-categories and cities before increasing sales investment.
3. Protect high-margin categories and segments with targeted retention and cross-sell programs.
4. Reconcile low-performing locations against freight, competition, and local assortment.
5. Enrich the source with order date, customer ID, order ID, cost, and product cost fields.
"""
    (REPORTS / "insights.md").write_text(insights, encoding="utf-8")

    print(f"Processed {len(df):,} records.")
    print(f"Sales: ${kpis['Total_Sales']:,.2f}")
    print(f"Profit: ${kpis['Total_Profit']:,.2f}")
    print(f"Outputs written to {REPORTS}")


if __name__ == "__main__":
    main()
