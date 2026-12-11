"""Python visualization functions for Milestone 6."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "processed" / "superstore_clean.csv"
CHARTS_PATH = ROOT / "reports" / "charts"

sns.set_theme(style="whitegrid")
plt.rcParams["figure.dpi"] = 150


def load_visualization_data():
    """Load cleaned data for chart generation.

    Input:
        No parameters.

    Output:
        pandas.DataFrame: Cleaned Superstore data.

    Return type:
        pandas.DataFrame

    Processing:
        Read the processed CSV.

    Dependencies:
        pandas

    Example:
        df = load_visualization_data()
    """
    return pd.read_csv(DATA_PATH)


def save_bar_chart(df, group_column, value_column, title, file_name):
    """Create a grouped bar chart for a categorical measure.

    Input:
        df (pandas.DataFrame): Cleaned data.
        group_column (str): Categorical axis.
        value_column (str): Measure to sum.
        title (str): Chart title.
        file_name (str): Output PNG name.

    Output:
        pathlib.Path: Saved chart path.

    Return type:
        pathlib.Path

    Processing:
        Aggregate values by the categorical column and plot descending bars.

    Dependencies:
        pandas, matplotlib, seaborn

    Example:
        save_bar_chart(df, "region", "sales", "Sales by Region", "region_sales.png")
    """
    table = df.groupby(group_column, observed=True)[value_column].sum().sort_values()
    fig, ax = plt.subplots(figsize=(9, 5))
    table.plot(kind="barh", ax=ax, color="#2367d1")
    ax.set_title(title)
    ax.set_xlabel(value_column.replace("_", " ").title())
    ax.set_ylabel(group_column.replace("_", " ").title())
    fig.tight_layout()
    output = CHARTS_PATH / file_name
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def save_category_donut(df):
    """Create a sales donut chart for categories.

    Input:
        df (pandas.DataFrame): Cleaned data.

    Output:
        pathlib.Path: Saved chart path.

    Return type:
        pathlib.Path

    Processing:
        Sum Sales by Category and render a donut chart.

    Dependencies:
        pandas, matplotlib

    Example:
        save_category_donut(df)
    """
    table = df.groupby("category", observed=True)["sales"].sum()
    fig, ax = plt.subplots(figsize=(7, 6))
    ax.pie(
        table.values,
        labels=table.index,
        autopct="%1.1f%%",
        startangle=90,
        colors=["#2367d1", "#38bdf8", "#f0aa43"],
        wedgeprops={"width": 0.38},
    )
    ax.set_title("Sales Share by Category")
    fig.tight_layout()
    output = CHARTS_PATH / "category_sales_donut.png"
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def save_histogram(df):
    """Create a Sales distribution histogram.

    Input:
        df (pandas.DataFrame): Cleaned data.

    Output:
        pathlib.Path: Saved chart path.

    Return type:
        pathlib.Path

    Processing:
        Plot the distribution of Sales with a moderate bin count.

    Dependencies:
        pandas, matplotlib

    Example:
        save_histogram(df)
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.hist(df["sales"], bins=40, color="#2367d1", edgecolor="white")
    ax.set_title("Distribution of Transaction Sales")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Record Count")
    fig.tight_layout()
    output = CHARTS_PATH / "sales_histogram.png"
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def save_boxplot(df):
    """Create a Profit box plot by category.

    Input:
        df (pandas.DataFrame): Cleaned data.

    Output:
        pathlib.Path: Saved chart path.

    Return type:
        pathlib.Path

    Processing:
        Compare Profit distributions across categories.

    Dependencies:
        pandas, seaborn

    Example:
        save_boxplot(df)
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.boxplot(
        data=df,
        x="category",
        y="profit",
        hue="category",
        palette="Set2",
        legend=False,
        ax=ax,
    )
    ax.axhline(0, color="#d95d63", linestyle="--", linewidth=1)
    ax.set_title("Profit Distribution by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Profit")
    fig.tight_layout()
    output = CHARTS_PATH / "profit_boxplot_category.png"
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def save_scatterplot(df):
    """Create a Sales versus Profit scatter plot.

    Input:
        df (pandas.DataFrame): Cleaned data.

    Output:
        pathlib.Path: Saved chart path.

    Return type:
        pathlib.Path

    Processing:
        Plot transaction-level Sales and Profit and mark the zero-profit line.

    Dependencies:
        pandas, matplotlib

    Example:
        save_scatterplot(df)
    """
    fig, ax = plt.subplots(figsize=(9, 5))
    colors = df["profit"].map(lambda value: "#d95d63" if value < 0 else "#22a06b")
    ax.scatter(df["sales"], df["profit"], c=colors, alpha=0.35, s=12)
    ax.axhline(0, color="#17243d", linestyle="--", linewidth=1)
    ax.set_title("Sales versus Profit")
    ax.set_xlabel("Sales")
    ax.set_ylabel("Profit")
    fig.tight_layout()
    output = CHARTS_PATH / "sales_profit_scatter.png"
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def save_correlation_heatmap(df):
    """Create a correlation heatmap.

    Input:
        df (pandas.DataFrame): Cleaned data.

    Output:
        pathlib.Path: Saved chart path.

    Return type:
        pathlib.Path

    Processing:
        Calculate Pearson correlations and display an annotated heatmap.

    Dependencies:
        pandas, seaborn

    Example:
        save_correlation_heatmap(df)
    """
    columns = ["sales", "quantity", "discount", "profit", "profit_margin_pct"]
    correlation = df[columns].corr(method="pearson")
    fig, ax = plt.subplots(figsize=(8, 6))
    sns.heatmap(
        correlation,
        annot=True,
        cmap="RdBu",
        center=0,
        fmt=".2f",
        ax=ax,
    )
    ax.set_title("Numerical Measure Correlations")
    fig.tight_layout()
    output = CHARTS_PATH / "correlation_heatmap.png"
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def save_top_bottom_subcategories(df):
    """Create top and bottom sub-category profit charts.

    Input:
        df (pandas.DataFrame): Cleaned data.

    Output:
        tuple[pathlib.Path, pathlib.Path]: Top and bottom chart paths.

    Return type:
        tuple

    Processing:
        Aggregate sub-category Profit and display five highest and lowest values.

    Dependencies:
        pandas, matplotlib

    Example:
        top, bottom = save_top_bottom_subcategories(df)
    """
    table = df.groupby("sub_category", observed=True)["profit"].sum()
    top = table.nlargest(5).sort_values()
    bottom = table.nsmallest(5).sort_values()

    fig, ax = plt.subplots(figsize=(9, 5))
    top.plot(kind="barh", ax=ax, color="#22a06b")
    ax.set_title("Top 5 Sub-Categories by Profit")
    ax.set_xlabel("Profit")
    fig.tight_layout()
    top_output = CHARTS_PATH / "top_subcategories_profit.png"
    fig.savefig(top_output, bbox_inches="tight")
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 5))
    bottom.plot(kind="barh", ax=ax, color="#d95d63")
    ax.set_title("Bottom 5 Sub-Categories by Profit")
    ax.set_xlabel("Profit")
    fig.tight_layout()
    bottom_output = CHARTS_PATH / "bottom_subcategories_profit.png"
    fig.savefig(bottom_output, bbox_inches="tight")
    plt.close(fig)
    return top_output, bottom_output


def save_discount_chart(df):
    """Create a discount-band profit margin chart.

    Input:
        df (pandas.DataFrame): Cleaned data.

    Output:
        pathlib.Path: Saved chart path.

    Return type:
        pathlib.Path

    Processing:
        Aggregate Sales and Profit by discount band and calculate margin.

    Dependencies:
        pandas, matplotlib

    Example:
        save_discount_chart(df)
    """
    table = df.groupby("discount_band", observed=True).agg(
        sales=("sales", "sum"),
        profit=("profit", "sum"),
    )
    table["margin"] = table["profit"] / table["sales"] * 100
    table = table.reset_index()

    fig, ax = plt.subplots(figsize=(9, 5))
    colors = ["#22a06b" if value >= 0 else "#d95d63" for value in table["margin"]]
    ax.bar(table["discount_band"], table["margin"], color=colors)
    ax.axhline(0, color="#17243d", linestyle="--", linewidth=1)
    ax.set_title("Profit Margin by Discount Band")
    ax.set_xlabel("Discount Band")
    ax.set_ylabel("Profit Margin (%)")
    fig.tight_layout()
    output = CHARTS_PATH / "discount_margin.png"
    fig.savefig(output, bbox_inches="tight")
    plt.close(fig)
    return output


def generate_chart_report(chart_paths):
    """Generate a chart interpretation report.

    Input:
        chart_paths (list[pathlib.Path]): Generated chart files.

    Output:
        str: Markdown report.

    Return type:
        str

    Processing:
        Link each supported chart and explain its business interpretation.

    Dependencies:
        pathlib

    Example:
        report = generate_chart_report(chart_paths)
    """
    relative = {path.name: path for path in chart_paths}
    names = [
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
    report = [
        "# Milestone 6: Data Visualization Report",
        "",
        "## 1. Chart set",
        "",
    ]
    interpretations = {
        "category_sales_donut.png":
            "Technology and Office Supplies contribute the largest sales shares; this supports category mix review.",
        "region_sales.png":
            "The West region has the largest sales in the cleaned dataset.",
        "sales_histogram.png":
            "Sales are highly right-skewed, with many lower-value records and a smaller high-value tail.",
        "profit_boxplot_category.png":
            "Furniture contains visible loss-making observations and should be reviewed for discount and cost pressure.",
        "sales_profit_scatter.png":
            "Negative-profit records occur across transaction sizes, so sales volume alone does not indicate profitability.",
        "correlation_heatmap.png":
            "Sales and Profit have a moderate positive correlation; Discount and Profit have a negative correlation.",
        "top_subcategories_profit.png":
            "Copiers and other leading sub-categories can inform protection and cross-sell actions.",
        "bottom_subcategories_profit.png":
            "Tables and other bottom sub-categories require product economics review.",
        "discount_margin.png":
            "Discount bands above 20% are associated with negative margin in the aggregate.",
    }
    for name in names:
        if name not in relative:
            continue
        report.append(f"## {name.replace('_', ' ').replace('.png', '').title()}")
        report.append("")
        report.append(f"![{name}](charts/{name})")
        report.append("")
        report.append(f"**Business interpretation:** {interpretations[name]}")
        report.append("")
    report.extend(
        [
            "## Unsupported trend charts",
            "",
            "Monthly and yearly Sales/Profit line charts were not created because the source has no Order Date.",
        ]
    )
    return "\n".join(report)


def main():
    """Generate all Milestone 6 Python charts and the interpretation report."""
    CHARTS_PATH.mkdir(parents=True, exist_ok=True)
    df = load_visualization_data()
    chart_paths = [
        save_category_donut(df),
        save_bar_chart(
            df, "region", "sales", "Sales by Region", "region_sales.png"
        ),
        save_histogram(df),
        save_boxplot(df),
        save_scatterplot(df),
        save_correlation_heatmap(df),
        *save_top_bottom_subcategories(df),
        save_discount_chart(df),
    ]
    report = generate_chart_report(chart_paths)
    (ROOT / "reports" / "visualization_insights.md").write_text(
        report,
        encoding="utf-8",
    )
    print(f"Generated {len(chart_paths)} charts.")
    print(f"Report: {ROOT / 'reports' / 'visualization_insights.md'}")


if __name__ == "__main__":
    main()
