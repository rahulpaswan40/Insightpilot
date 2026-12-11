import pandas as pd
import plotly.express as px


def monthly_sales_chart(df):
    """Create a chronological monthly sales trend chart."""

    required_columns = ["order_date", "sales"]

    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()

    data["order_date"] = pd.to_datetime(
        data["order_date"], errors="coerce"
    )
    data["sales"] = pd.to_numeric(data["sales"], errors="coerce")

    data = data.dropna(subset=["order_date", "sales"])

    monthly = (
        data.set_index("order_date")
        .resample("MS")["sales"]
        .sum()
        .reset_index()
    )

    fig = px.line(
        monthly,
        x="order_date",
        y="sales",
        markers=True,
        title="Monthly Sales Trend",
        labels={
            "order_date": "Month",
            "sales": "Revenue"
        }
    )

    fig.update_layout(
        template="plotly_white",
        xaxis_title="Month",
        yaxis_title="Revenue",
        hovermode="x unified"
    )

    return fig


def category_sales_chart(df):
    """Compare revenue across product categories."""

    required_columns = ["category", "sales"]

    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()
    data["sales"] = pd.to_numeric(data["sales"], errors="coerce")
    data = data.dropna(subset=["category", "sales"])

    category_data = (
        data.groupby("category", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=False)
    )

    fig = px.bar(
        category_data,
        x="category",
        y="sales",
        title="Revenue by Category",
        labels={
            "category": "Category",
            "sales": "Revenue"
        },
        text_auto=".2s"
    )

    fig.update_layout(template="plotly_white")

    return fig


def regional_sales_chart(df):
    """Compare revenue across regions."""

    required_columns = ["region", "sales"]

    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    data = df.copy()
    data["sales"] = pd.to_numeric(data["sales"], errors="coerce")
    data = data.dropna(subset=["region", "sales"])

    region_data = (
        data.groupby("region", as_index=False)["sales"]
        .sum()
        .sort_values("sales", ascending=False)
    )

    fig = px.bar(
        region_data,
        x="region",
        y="sales",
        title="Revenue by Region",
        labels={
            "region": "Region",
            "sales": "Revenue"
        },
        text_auto=".2s"
    )

    fig.update_layout(template="plotly_white")

    return fig