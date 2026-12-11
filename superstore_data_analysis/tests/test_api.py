"""Flask API, frontend, and chart validation tests."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend"))

from app import app


def test_health_endpoint():
    client = app.test_client()
    response = client.get("/api/health")
    body = response.get_json()

    assert response.status_code == 200
    assert body["status"] == "ok"
    assert body["validation"]["is_valid"]


def test_kpi_endpoint():
    client = app.test_client()
    response = client.get("/api/kpis")
    body = response.get_json()

    assert response.status_code == 200
    assert body["record_count"] == 9977
    assert abs(body["total_sales"] - 2296195.5903) < 0.01
    assert abs(body["total_profit"] - 286241.4226) < 0.01


def test_region_filter():
    client = app.test_client()
    response = client.get("/api/dashboard?region=West")
    body = response.get_json()

    assert response.status_code == 200
    assert body["kpis"]["record_count"] == 3193
    assert abs(body["kpis"]["total_sales"] - 725255.6365) < 0.01


def test_combined_filter():
    client = app.test_client()
    response = client.get(
        "/api/dashboard?region=West&segment=Consumer&category=Technology"
    )
    body = response.get_json()

    assert response.status_code == 200
    assert body["kpis"]["record_count"] == 302
    assert abs(body["kpis"]["total_sales"] - 132991.746) < 0.01


def test_unknown_filter_returns_zero_payload():
    client = app.test_client()
    response = client.get("/api/dashboard?region=Unknown")
    body = response.get_json()

    assert response.status_code == 200
    assert body["kpis"]["record_count"] == 0
    assert body["kpis"]["total_sales"] == 0
    assert body["region"] == []


def test_frontend_entry_and_assets_exist():
    client = app.test_client()
    assert client.get("/").status_code == 200
    assert client.get("/css/style.css").status_code == 200
    assert client.get("/js/dashboard.js").status_code == 200


def test_generated_chart_files_exist():
    chart_dir = ROOT / "reports" / "charts"
    expected = [
        "category_sales_donut.png",
        "region_sales.png",
        "sales_histogram.png",
        "profit_boxplot_category.png",
        "sales_profit_scatter.png",
        "correlation_heatmap.png",
        "top_subcategories_profit.png",
        "bottom_subcategories_profit.png",
        "discount_margin.png",
    ]
    assert all((chart_dir / name).is_file() for name in expected)
