"""KPI calculations supported by the available Superstore fields."""

import pandas as pd


def calculate_core_kpis(df):
    """Calculate core executive KPIs.

    Input:
        df (pandas.DataFrame): Cleaned Superstore data.

    Output:
        dict: Sales, profit, quantity, margin, discount, and loss KPIs.

    Return type:
        dict

    Processing:
        Sum Sales, Profit, and Quantity; calculate weighted profit margin,
        average discount, loss-record rate, and record count.

    Dependencies:
        pandas

    Error handling:
        Returns margin zero if total sales is zero.

    Example:
        kpis = calculate_core_kpis(cleaned_df)
    """
    total_sales = float(df["sales"].sum())
    total_profit = float(df["profit"].sum())
    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "total_quantity": int(df["quantity"].sum()),
        "profit_margin_pct": (
            total_profit / total_sales * 100 if total_sales != 0 else 0.0
        ),
        "average_discount_pct": float(df["discount"].mean() * 100),
        "loss_transaction_rate_pct": float((df["profit"] < 0).mean() * 100),
        "record_count": int(len(df)),
        "total_orders": None,
        "average_order_value": None,
    }
