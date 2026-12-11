"""Feature engineering functions for the cleaned Superstore dataset."""

import numpy as np
import pandas as pd


def calculate_profit_margin(sales, profit):
    """Calculate profit margin percentages safely.

    Input:
        sales (array-like): Sales values.
        profit (array-like): Profit values.

    Output:
        numpy.ndarray: Margin percentages.

    Return type:
        numpy.ndarray

    Processing:
        Divide profit by sales and multiply by 100; return zero for sales
        that equal zero.

    Dependencies:
        numpy

    Error handling:
        Zero sales values are handled without division errors.

    Example:
        margins = calculate_profit_margin(df["sales"], df["profit"])
    """
    sales_array = np.asarray(sales, dtype=float)
    profit_array = np.asarray(profit, dtype=float)
    with np.errstate(divide="ignore", invalid="ignore"):
        margins = np.where(sales_array != 0, profit_array / sales_array * 100, 0)
    return margins


def assign_discount_band(discount):
    """Assign a transaction to a readable discount band.

    Input:
        discount (array-like): Discount fractions.

    Output:
        pandas.Series: Categorical discount bands.

    Return type:
        pandas.Series

    Processing:
        Use bands for 0%, 1-20%, 21-30%, 31-40%, 41-50%, and above 50%.

    Dependencies:
        pandas

    Error handling:
        Values outside 0 to 1 become missing and should be reviewed.

    Example:
        df["discount_band"] = assign_discount_band(df["discount"])
    """
    return pd.cut(
        pd.Series(discount),
        bins=[-0.001, 0, 0.20, 0.30, 0.40, 0.50, 1.001],
        labels=["0%", "1-20%", "21-30%", "31-40%", "41-50%", "Above 50%"],
    )


def add_analytical_features(df):
    """Create derived analytical columns.

    Input:
        df (pandas.DataFrame): Cleaned Superstore data.

    Output:
        pandas.DataFrame: Copy with derived fields.

    Return type:
        pandas.DataFrame

    Processing:
        Create profit_margin_pct, profit_per_unit, discount_band,
        negative_profit, and is_loss_making.

    Dependencies:
        numpy and pandas

    Error handling:
        Zero quantity and sales values are handled explicitly.

    Example:
        featured = add_analytical_features(cleaned_df)
    """
    result = df.copy()
    result["profit_margin_pct"] = calculate_profit_margin(
        result["sales"], result["profit"]
    )
    result["profit_per_unit"] = np.where(
        result["quantity"] != 0,
        result["profit"] / result["quantity"],
        0,
    )
    result["discount_band"] = assign_discount_band(result["discount"]).values
    result["negative_profit"] = result["profit"] < 0
    result["is_loss_making"] = result["profit"] < 0
    return result
