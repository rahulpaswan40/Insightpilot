import pandas as pd
from src.analysis import (
    calculate_kpis,
    monthly_sales_trend,
    sales_by_category,
    sales_by_region,
    top_products
)


def sample_data():
    return pd.DataFrame({
        "order_id": ["O1", "O2", "O3"],
        "order_date": ["2024-01-05", "2024-02-10", "2024-02-15"],
        "sales": [100, 200, 300],
        "profit": [10, 40, 60],
        "category": ["Furniture", "Technology", "Technology"],
        "region": ["East", "West", "East"],
        "product_name": ["Chair", "Laptop", "Mouse"]
    })


def test_calculate_kpis():
    result = calculate_kpis(sample_data())
    assert result["total_revenue"] == 600
    assert result["total_profit"] == 110
    assert result["total_orders"] == 3


def test_monthly_sales_trend():
    result = monthly_sales_trend(sample_data())
    assert len(result) == 2
    assert result["revenue"].sum() == 600


def test_sales_by_category():
    result = sales_by_category(sample_data())
    assert result.iloc[0]["category"] == "Technology"


def test_sales_by_region():
    result = sales_by_region(sample_data())
    assert result["revenue"].sum() == 600


def test_top_products():
    result = top_products(sample_data(), limit=2)
    assert len(result) == 2
    assert result.iloc[0]["product_name"] == "Mouse"