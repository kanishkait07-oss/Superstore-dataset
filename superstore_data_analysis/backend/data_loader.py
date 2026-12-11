"""Dataset loading and validation functions for the Flask backend."""

from pathlib import Path

import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "SampleSuperstore.csv"
PROCESSED_PATH = ROOT / "data" / "processed" / "superstore_clean.csv"


def load_processed_dataset():
    """Load the processed Superstore dataset.

    Input:
        No parameters.

    Output:
        pandas.DataFrame: Processed 18-column dataset.

    Return type:
        pandas.DataFrame

    Processing:
        Read and return superstore_clean.csv.

    Dependencies:
        pandas

    Error handling:
        Raises FileNotFoundError if the processed file is missing.
        Raises ValueError if the file is empty.

    Example:
        df = load_processed_dataset()
    """
    if not PROCESSED_PATH.exists():
        raise FileNotFoundError(
            f"Processed dataset missing: {PROCESSED_PATH}"
        )
    df = pd.read_csv(PROCESSED_PATH)
    if df.empty:
        raise ValueError("Processed dataset is empty.")
    return df


def validate_processed_dataset(df):
    """Validate processed dataset requirements.

    Input:
        df (pandas.DataFrame): Processed dataset.

    Output:
        dict: Validation status and key counts.

    Return type:
        dict

    Processing:
        Verify required columns, duplicates, critical nulls, and discount range.

    Dependencies:
        pandas

    Error handling:
        Returns is_valid false rather than silently accepting bad data.

    Example:
        status = validate_processed_dataset(df)
    """
    required = {
        "sales",
        "profit",
        "quantity",
        "discount",
        "category",
        "segment",
        "region",
    }
    missing_columns = sorted(required - set(df.columns))
    invalid_discount = int(
        ((df["discount"] < 0) | (df["discount"] > 1)).sum()
        if "discount" in df else len(df)
    )
    critical = ["sales", "profit", "quantity"]
    missing_critical = int(
        df[[column for column in critical if column in df]].isna().sum().sum()
    )
    duplicate_rows = int(df.duplicated().sum())
    return {
        "is_valid":
            not missing_columns
            and invalid_discount == 0
            and missing_critical == 0
            and duplicate_rows == 0,
        "row_count": int(len(df)),
        "missing_columns": missing_columns,
        "missing_critical_values": missing_critical,
        "duplicate_rows": duplicate_rows,
        "invalid_discount_count": invalid_discount,
    }
