"""Data cleaning and data quality tests."""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from data_cleaning import (
    clean_superstore_data,
    load_raw_data,
    remove_duplicates,
    validate_data,
)
from feature_engineering import add_analytical_features


def test_cleaned_dataset_shape_and_quality():
    raw = load_raw_data(ROOT / "data" / "raw" / "SampleSuperstore.csv")
    clean = add_analytical_features(clean_superstore_data(raw))

    assert len(raw) == 9994
    assert len(clean) == 9977
    assert clean.duplicated().sum() == 0
    assert clean[["sales", "profit", "quantity"]].isna().sum().sum() == 0
    assert ((clean["discount"] >= 0) & (clean["discount"] <= 1)).all()


def test_duplicate_removal():
    frame = pd.DataFrame(
        {
            "sales": [10.0, 10.0, 20.0],
            "profit": [2.0, 2.0, 4.0],
        }
    )
    result = remove_duplicates(frame)
    assert len(result) == 2


def test_derived_fields_exist():
    raw = load_raw_data(ROOT / "data" / "raw" / "SampleSuperstore.csv")
    clean = add_analytical_features(clean_superstore_data(raw))
    required = {
        "profit_margin_pct",
        "profit_per_unit",
        "discount_band",
        "negative_profit",
        "is_loss_making",
    }
    assert required.issubset(clean.columns)


def test_validation_counts():
    raw = load_raw_data(ROOT / "data" / "raw" / "SampleSuperstore.csv")
    clean = add_analytical_features(clean_superstore_data(raw))
    validation = validate_data(clean)

    assert validation["duplicate_rows"] == 0
    assert validation["missing_critical_values"] == 0
    assert validation["invalid_discount_count"] == 0
    assert validation["negative_sales"] == 0
    assert validation["negative_quantity"] == 0
