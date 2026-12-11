"""Flask REST API for the Superstore data analysis project."""

from pathlib import Path
import sys

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

ROOT = Path(__file__).resolve().parents[1]
FRONTEND_DIR = ROOT / "frontend"
sys.path.insert(0, str(ROOT / "backend"))

from data_loader import load_processed_dataset, validate_processed_dataset
from kpi_calculations import calculate_core_kpis
from business_analysis import aggregate_by, discount_analysis
from visualization_data import aggregate_records, build_dashboard_payload


app = Flask(__name__)
CORS(app)


def filter_dataset(df):
    """Filter the processed dataset using dashboard query parameters.

    Input:
        df (pandas.DataFrame): Full processed dataset.

    Output:
        pandas.DataFrame: Filtered copy.

    Return type:
        pandas.DataFrame

    Processing:
        Read region, segment, and category query parameters. Values "All"
        and missing values are ignored.

    Dependencies:
        flask.request and pandas

    Error handling:
        Unknown filter values produce an empty payload and a 200 JSON
        response rather than a server crash.

    Example:
        GET /api/dashboard?region=West&segment=Consumer
    """
    result = df.copy()
    filters = {
        "region": request.args.get("region"),
        "segment": request.args.get("segment"),
        "category": request.args.get("category"),
    }
    for column, value in filters.items():
        if value and value.lower() != "all":
            result = result[result[column] == value]
    return result


@app.get("/")
def frontend_index():
    """Serve the dashboard HTML entry page."""
    return send_from_directory(FRONTEND_DIR, "index.html")


@app.get("/css/<path:file_name>")
def frontend_css(file_name):
    """Serve frontend stylesheets."""
    return send_from_directory(FRONTEND_DIR / "css", file_name)


@app.get("/js/<path:file_name>")
def frontend_js(file_name):
    """Serve frontend JavaScript modules."""
    return send_from_directory(FRONTEND_DIR / "js", file_name)


@app.get("/api/health")
def health():
    """Check backend and processed-dataset availability."""
    try:
        df = load_processed_dataset()
        validation = validate_processed_dataset(df)
        return jsonify(
            {
                "status": "ok" if validation["is_valid"] else "degraded",
                "validation": validation,
            }
        )
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"status": "error", "message": str(error)}), 503


@app.get("/api/kpis")
def kpis():
    """Return core KPI values."""
    try:
        df = load_processed_dataset()
        return jsonify(calculate_core_kpis(df))
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 503


@app.get("/api/dashboard")
def dashboard():
    """Return the complete JSON payload required by the dashboard."""
    try:
        df = load_processed_dataset()
        validation = validate_processed_dataset(df)
        if not validation["is_valid"]:
            return jsonify(
                {"error": "Processed dataset validation failed", "details": validation}
            ), 500
        df = filter_dataset(df)
        if df.empty:
            return jsonify(
                {
                    "kpis": {
                        "total_sales": 0,
                        "total_profit": 0,
                        "total_quantity": 0,
                        "profit_margin_pct": 0,
                        "average_discount_pct": 0,
                        "loss_transaction_rate_pct": 0,
                        "record_count": 0,
                        "total_orders": None,
                        "average_order_value": None,
                    },
                    "category": [],
                    "segment": [],
                    "region": [],
                    "subcategory": [],
                    "shipping": [],
                    "state": [],
                    "city": [],
                    "discount": [],
                    "high_sales_low_profit": [],
                    "limitations": {
                        "time_series": "Order Date is not present.",
                        "customer_analysis": "Customer ID is not present.",
                        "order_analysis": "Order ID is not present.",
                    },
                }
            )
        payload = build_dashboard_payload(
            df,
            calculate_core_kpis(df),
        )
        return jsonify(payload)
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 503


@app.get("/api/category")
def category():
    """Return category-level Sales and Profit aggregates."""
    try:
        df = load_processed_dataset()
        return jsonify(aggregate_records(df, "category"))
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 503


@app.get("/api/segment")
def segment():
    """Return segment-level Sales and Profit aggregates."""
    try:
        df = load_processed_dataset()
        return jsonify(aggregate_records(df, "segment"))
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 503


@app.get("/api/region")
def region():
    """Return region-level Sales and Profit aggregates."""
    try:
        df = load_processed_dataset()
        return jsonify(aggregate_records(df, "region"))
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 503


@app.get("/api/discount")
def discount():
    """Return discount-band profitability aggregates."""
    try:
        df = load_processed_dataset()
        return jsonify(discount_analysis(df).to_dict("records"))
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 503


@app.get("/api/subcategory")
def subcategory():
    """Return sub-category Sales and Profit aggregates."""
    try:
        df = load_processed_dataset()
        return jsonify(aggregate_records(df, "sub_category"))
    except (FileNotFoundError, ValueError, KeyError) as error:
        return jsonify({"error": str(error)}), 503


@app.errorhandler(404)
def not_found(error):
    """Return a JSON error for unknown API paths."""
    return jsonify({"error": "Endpoint not found"}), 404


@app.errorhandler(500)
def internal_error(error):
    """Return a JSON error for unexpected server failures."""
    return jsonify({"error": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
