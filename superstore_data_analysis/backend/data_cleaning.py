"""Data loading and cleaning functions for Milestone 3."""

import pandas as pd


NUMERIC_COLUMNS = ["Sales", "Quantity", "Discount", "Profit"]
TEXT_COLUMNS = [
    "Ship Mode",
    "Segment",
    "Country",
    "City",
    "State",
    "Region",
    "Category",
    "Sub-Category",
]


def load_raw_data(file_path):
    """Load a raw CSV and validate that it is readable.

    Input:
        file_path (str or Path): Path to the source CSV.

    Output:
        pandas.DataFrame: Raw data loaded into memory.

    Return type:
        pandas.DataFrame

    Processing:
        Read the CSV using Pandas and verify that it is not empty.

    Dependencies:
        pandas

    Error handling:
        Raises ValueError when no data rows are loaded.

    Example:
        df = load_raw_data("data/raw/SampleSuperstore.csv")
    """
    df = pd.read_csv(file_path)
    if df.empty:
        raise ValueError("The source dataset is empty.")
    return df


def standardize_column_names(df):
    """Convert column names to lowercase snake_case.

    Input:
        df (pandas.DataFrame): Dataset to standardize.

    Output:
        pandas.DataFrame: Copy with standardized names.

    Return type:
        pandas.DataFrame

    Processing:
        Trim whitespace, replace sequences of non-alphanumeric characters
        with underscores, and convert names to lowercase.

    Dependencies:
        pandas

    Error handling:
        Returns a copy and raises a clear error if df is not a DataFrame.

    Example:
        standardized = standardize_column_names(raw_df)
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("df must be a pandas DataFrame.")

    result = df.copy()
    result.columns = (
        result.columns
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "_", regex=True)
        .str.strip("_")
    )
    return result


def clean_strings(df):
    """Trim strings and standardize selected categorical labels.

    Input:
        df (pandas.DataFrame): Dataset containing text columns.

    Output:
        pandas.DataFrame: Copy with cleaned string values.

    Return type:
        pandas.DataFrame

    Processing:
        Strip leading/trailing whitespace and normalize common whitespace.

    Dependencies:
        pandas

    Error handling:
        Missing text columns are ignored.

    Example:
        cleaned = clean_strings(df)
    """
    result = df.copy()
    for column in result.select_dtypes(include=["object", "string"]).columns:
        result[column] = result[column].astype("string").str.strip()
        result[column] = result[column].str.replace(r"\s+", " ", regex=True)
    return result


def convert_data_types(df):
    """Convert numeric columns and postal code to appropriate types.

    Input:
        df (pandas.DataFrame): Dataset before numeric conversion.

    Output:
        pandas.DataFrame: Copy with numeric columns converted.

    Return type:
        pandas.DataFrame

    Processing:
        Convert Sales, Quantity, Discount, and Profit to numeric values.
        Convert postal_code to nullable integer if present.

    Dependencies:
        pandas

    Error handling:
        Invalid numeric text is converted to missing values.

    Example:
        typed = convert_data_types(df)
    """
    result = df.copy()
    for column in ["sales", "quantity", "discount", "profit"]:
        if column in result.columns:
            result[column] = pd.to_numeric(result[column], errors="coerce")
    if "postal_code" in result.columns:
        result["postal_code"] = pd.to_numeric(
            result["postal_code"], errors="coerce"
        ).astype("Int64")
    return result


def handle_missing_values(df):
    """Report missing values and remove rows missing critical measures.

    Input:
        df (pandas.DataFrame): Dataset after type conversion.

    Output:
        pandas.DataFrame: Copy without rows missing critical measures.

    Return type:
        pandas.DataFrame

    Processing:
        Remove rows missing Sales, Profit, or Quantity because they cannot
        contribute valid KPI calculations.

    Dependencies:
        pandas

    Error handling:
        Raises TypeError if df is not a DataFrame.

    Example:
        complete = handle_missing_values(df)
    """
    if not isinstance(df, pd.DataFrame):
        raise TypeError("df must be a pandas DataFrame.")
    critical = [column for column in ["sales", "profit", "quantity"] if column in df]
    return df.dropna(subset=critical).copy()


def remove_duplicates(df):
    """Remove fully duplicated rows.

    Input:
        df (pandas.DataFrame): Dataset that may contain duplicates.

    Output:
        pandas.DataFrame: Copy with duplicates removed.

    Return type:
        pandas.DataFrame

    Processing:
        Keep the first occurrence of each complete duplicate row.

    Dependencies:
        pandas

    Example:
        unique = remove_duplicates(df)
    """
    return df.drop_duplicates().copy()


def validate_data(df):
    """Validate source measures and return a validation summary.

    Input:
        df (pandas.DataFrame): Cleaned dataset.

    Output:
        dict: Counts for missing values, duplicates, and invalid measures.

    Return type:
        dict

    Processing:
        Check missing critical values, duplicates, negative sales, negative
        quantity, and discounts outside the inclusive range of zero to one.

    Dependencies:
        pandas

    Example:
        validation = validate_data(df)
    """
    return {
        "missing_critical_values": int(
            df[["sales", "profit", "quantity"]].isna().sum().sum()
        ),
        "duplicate_rows": int(df.duplicated().sum()),
        "negative_sales": int((df["sales"] < 0).sum()),
        "negative_quantity": int((df["quantity"] < 0).sum()),
        "invalid_discount_count": int(
            ((df["discount"] < 0) | (df["discount"] > 1)).sum()
        ),
        "negative_profit": int((df["profit"] < 0).sum()),
    }


def clean_superstore_data(df):
    """Run the complete data-cleaning pipeline.

    Input:
        df (pandas.DataFrame): Raw Superstore data.

    Output:
        pandas.DataFrame: Cleaned and typed data.

    Return type:
        pandas.DataFrame

    Processing:
        Standardize columns, clean strings, convert types, remove missing
        critical records, and remove fully duplicated rows.

    Dependencies:
        load/cleaning functions in this module

    Example:
        cleaned = clean_superstore_data(load_raw_data("data/raw/SampleSuperstore.csv"))
    """
    result = standardize_column_names(df)
    result = clean_strings(result)
    result = convert_data_types(result)
    result = handle_missing_values(result)
    result = remove_duplicates(result)
    return result
