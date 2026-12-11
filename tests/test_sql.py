import sqlite3
import pytest

from src.sql_tools import run_query


@pytest.fixture
def connection():
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE sales (order_id TEXT, sales REAL)"
    )
    conn.executemany(
        "INSERT INTO sales VALUES (?, ?)",
        [("O1", 100), ("O2", 200)]
    )

    yield conn
    conn.close()


def test_select_query_returns_dataframe(connection):
    result = run_query(connection, "SELECT * FROM sales")

    assert len(result) == 2
    assert list(result.columns) == ["order_id", "sales"]


@pytest.mark.parametrize("query", [
    "DELETE FROM sales",
    "UPDATE sales SET sales=0",
    "DROP TABLE sales",
    "INSERT INTO sales VALUES ('O3', 300)",
    "SELECT * FROM sales; DELETE FROM sales"
])
def test_unsafe_queries_are_rejected(connection, query):
    with pytest.raises(ValueError):
        run_query(connection, query)