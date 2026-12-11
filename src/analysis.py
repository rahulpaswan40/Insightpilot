import pandas as pd


def validate_columns(df, required_columns):
    """Validate that all required columns are present."""
    missing = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {', '.join(missing)}"
        )


def calculate_kpis(df):
    """Calculate the main business KPIs."""

    validate_columns(
        df,
        ["sales", "profit", "order_id"]
    )

    sales = pd.to_numeric(
        df["sales"], errors="coerce"
    ).fillna(0)

    profit = pd.to_numeric(
        df["profit"], errors="coerce"
    ).fillna(0)

    total_revenue = sales.sum()
    total_profit = profit.sum()
    total_orders = df["order_id"].nunique()

    profit_margin = (
        (total_profit / total_revenue) * 100
        if total_revenue != 0 else 0
    )

    return {
        "total_revenue": round(float(total_revenue), 2),
        "total_profit": round(float(total_profit), 2),
        "total_orders": int(total_orders),
        "profit_margin": round(float(profit_margin), 2)
    }


def monthly_sales_trend(df):
    """Calculate monthly revenue and profit trends."""

    validate_columns(
        df,
        ["order_date", "sales", "profit"]
    )

    data = df.copy()

    data["order_date"] = pd.to_datetime(
        data["order_date"], errors="coerce"
    )

    data["sales"] = pd.to_numeric(
        data["sales"], errors="coerce"
    ).fillna(0)

    data["profit"] = pd.to_numeric(
        data["profit"], errors="coerce"
    ).fillna(0)

    data = data.dropna(subset=["order_date"])

    data["month"] = (
        data["order_date"]
        .dt.to_period("M")
        .dt.to_timestamp()
    )

    result = (
        data.groupby("month")
        .agg(
            revenue=("sales", "sum"),
            profit=("profit", "sum")
        )
        .reset_index()
        .sort_values("month")
    )

    return result


def sales_by_category(df):
    """Calculate sales and profit by category."""

    validate_columns(
        df,
        ["category", "sales", "profit"]
    )

    result = (
        df.groupby("category")
        .agg(
            revenue=("sales", "sum"),
            profit=("profit", "sum")
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
    )

    return result


def sales_by_region(df):
    """Calculate sales and profit by region."""

    validate_columns(
        df,
        ["region", "sales", "profit"]
    )

    result = (
        df.groupby("region")
        .agg(
            revenue=("sales", "sum"),
            profit=("profit", "sum")
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
    )

    return result


def top_products(df, limit=10):
    """Return the top products ranked by revenue."""

    validate_columns(
        df,
        ["product_name", "sales", "profit"]
    )

    if not isinstance(limit, int) or limit < 1:
        raise ValueError("limit must be a positive integer.")

    result = (
        df.groupby("product_name")
        .agg(
            revenue=("sales", "sum"),
            profit=("profit", "sum")
        )
        .reset_index()
        .sort_values("revenue", ascending=False)
        .head(limit)
    )

    return result