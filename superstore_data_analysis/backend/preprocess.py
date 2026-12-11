"""Run Milestone 3 preprocessing and write the processed dataset."""

from pathlib import Path
import sys

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from data_cleaning import clean_superstore_data, load_raw_data, validate_data
from feature_engineering import add_analytical_features


def main():
    raw_path = ROOT / "data" / "raw" / "SampleSuperstore.csv"
    processed_path = ROOT / "data" / "processed" / "superstore_clean.csv"

    raw = load_raw_data(raw_path)
    cleaned = clean_superstore_data(raw)
    featured = add_analytical_features(cleaned)
    validation = validate_data(featured)

    ROOT.joinpath("data", "processed").mkdir(parents=True, exist_ok=True)
    featured.to_csv(processed_path, index=False)

    print(f"Raw records: {len(raw):,}")
    print(f"Cleaned records: {len(featured):,}")
    print(f"Duplicates removed: {len(raw) - len(featured):,}")
    print(f"Negative-profit records: {validation['negative_profit']:,}")
    print(f"Processed dataset: {processed_path}")


if __name__ == "__main__":
    main()
