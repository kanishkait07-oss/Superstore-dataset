"""KPI and business aggregate tests."""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from kpi_calculations import calculate_core_kpis
from business_analysis import aggregate_by, discount_analysis


def load_cleaned():
    return pd.read_csv(ROOT / "data" / "processed" / "superstore_clean.csv")


def test_core_kpi_totals_cross_check():
    df = load_cleaned()
    kpis = calculate_core_kpis(df)

    assert kpis["record_count"] == len(df)
    assert abs(kpis["total_sales"] - df["sales"].sum()) < 0.01
    assert abs(kpis["total_profit"] - df["profit"].sum()) < 0.01
    assert kpis["total_quantity"] == int(df["quantity"].sum())


def test_profit_margin_calculation():
    df = load_cleaned()
    kpis = calculate_core_kpis(df)
    expected = df["profit"].sum() / df["sales"].sum() * 100
    assert abs(kpis["profit_margin_pct"] - expected) < 0.0001


def test_region_aggregate_totals():
    df = load_cleaned()
    region = aggregate_by(df, "region")

    assert abs(region["sales"].sum() - df["sales"].sum()) < 0.01
    assert abs(region["profit"].sum() - df["profit"].sum()) < 0.01
    assert set(region["region"]) == {"West", "East", "Central", "South"}


def test_discount_bands_are_complete():
    df = load_cleaned()
    discounts = discount_analysis(df)
    assert len(discounts) == 6
    assert abs(discounts["sales"].sum() - df["sales"].sum()) < 0.01
