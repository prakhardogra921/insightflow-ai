
import pandas as pd

from app.database.duckdb_manager import DuckDBManager


def test_duckdb_load_and_query():

    manager = DuckDBManager()

    df = pd.DataFrame({
        "product": ["Laptop", "Mobile", "Laptop"],
        "region": ["North", "South", "North"],
        "sales": [100, 200, 50]
    })

    manager.load_dataframe(df)

    result = manager.run_query(
        "SELECT COUNT(*) AS row_count FROM dataset"
    )

    assert result.iloc[0]["row_count"] == 3

    manager.close()


def test_duckdb_aggregation():

    manager = DuckDBManager()

    df = pd.DataFrame({
        "region": ["North", "South", "North"],
        "sales": [100, 200, 50]
    })

    manager.load_dataframe(df)

    result = manager.run_query("""
        SELECT
            region,
            SUM(sales) AS total_sales
        FROM dataset
        GROUP BY region
        ORDER BY total_sales DESC
    """)

    assert result.iloc[0]["region"] == "South"
    assert result.iloc[0]["total_sales"] == 200

    manager.close()
