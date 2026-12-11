"""Prepare backend JSON records for frontend visualization."""

import pandas as pd


def aggregate_records(df, column):
    """Aggregate visualization data by one column.

    Input:
        df (pandas.DataFrame): Processed data.
        column (str): Grouping column.

    Output:
        list[dict]: JSON-compatible records.

    Return type:
        list[dict]

    Processing:
        Sum Sales, Profit, and Quantity and calculate profit margin.

    Dependencies:
        pandas

    Error handling:
        Zero-sales groups receive a zero margin.

    Example:
        records = aggregate_records(df, "region")
    """
    table = df.groupby(column, observed=True, as_index=False).agg(
        sales=("sales", "sum"),
        profit=("profit", "sum"),
        quantity=("quantity", "sum"),
        records=("sales", "size"),
    )
    table["profit_margin_pct"] = (
        table["profit"] / table["sales"].replace(0, float("nan")) * 100
    ).fillna(0)
    table = table.sort_values("sales", ascending=False)
    return table.to_dict("records")


def build_dashboard_payload(df, kpis):
    """Build the complete dashboard API payload.

    Input:
        df (pandas.DataFrame): Processed data.
        kpis (dict): Calculated KPI dictionary.

    Output:
        dict: KPI, aggregate, discount, and limitation data.

    Return type:
        dict

    Processing:
        Prepare category, segment, region, sub-category, ship-mode,
        state, city, discount, and product-risk records.

    Dependencies:
        pandas

    Example:
        payload = build_dashboard_payload(df, kpis)
    """
    subcategory = pd.DataFrame(aggregate_records(df, "sub_category"))
    category = aggregate_records(df, "category")
    segment = aggregate_records(df, "segment")
    region = aggregate_records(df, "region")
    shipping = aggregate_records(df, "ship_mode")
    states = aggregate_records(df, "state")
    cities = aggregate_records(df, "city")

    discounts = (
        df.groupby("discount_band", observed=True, as_index=False)
        .agg(
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            records=("sales", "size"),
        )
    )
    discounts["profit_margin_pct"] = (
        discounts["profit"] / discounts["sales"].replace(0, float("nan")) * 100
    ).fillna(0)

    return {
        "kpis": kpis,
        "category": category,
        "segment": segment,
        "region": region,
        "subcategory": subcategory.to_dict("records"),
        "shipping": shipping,
        "state": sorted(states, key=lambda item: item["profit"]),
        "city": sorted(cities, key=lambda item: item["profit"]),
        "discount": discounts.to_dict("records"),
        "high_sales_low_profit": subcategory[
            (subcategory["sales"] >= subcategory["sales"].median())
            & (subcategory["profit"] <= subcategory["profit"].median())
        ].sort_values("sales", ascending=False).to_dict("records"),
        "limitations": {
            "time_series": "Order Date is not present.",
            "customer_analysis": "Customer ID is not present.",
            "order_analysis": "Order ID is not present.",
        },
    }


def export_json(data, output_path):
    """Export JSON data to a file.

    Input:
        data (dict or list): JSON-compatible Python data.
        output_path (str or Path): Destination file.

    Output:
        pathlib.Path: The destination path.

    Return type:
        pathlib.Path

    Processing:
        Serialize with indentation and UTF-8 encoding.

    Dependencies:
        pathlib and json

    Error handling:
        Raises TypeError if data is not JSON serializable.

    Example:
        path = export_json(payload, "reports/dashboard_data.json")
    """
    import json

    destination = __import__("pathlib").Path(output_path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return destination
