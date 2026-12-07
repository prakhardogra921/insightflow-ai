
import pandas as pd
import pytest

from app.agents.tool_executor import execute_analysis_tool


@pytest.fixture
def sales_data():
    return pd.DataFrame({
        "product": ["Laptop", "Mobile", "Laptop", "Tablet"],
        "region": ["North", "South", "North", "West"],
        "sales": [100, 200, 150, 50],
        "quantity": [2, 4, 3, 1],
    })


def test_execute_category_breakdown(sales_data):

    result = execute_analysis_tool(
        sales_data,
        "breakdown_by_category",
        {
            "category_column": "product",
            "value_column": "sales",
        },
    )

    assert result[0]["product"] == "Laptop"
    assert result[0]["total"] == 250


def test_execute_statistical_summary(sales_data):

    result = execute_analysis_tool(
        sales_data,
        "statistical_summary",
        {
            "column": "sales",
        },
    )

    assert result["count"] == 4
    assert result["mean"] == 125


def test_execute_top_categories(sales_data):

    result = execute_analysis_tool(
        sales_data,
        "top_categories",
        {
            "category_column": "product",
            "value_column": "sales",
            "top_n": 1,
        },
    )

    assert len(result) == 1
    assert result[0]["product"] == "Laptop"


def test_reject_unsupported_tool(sales_data):

    with pytest.raises(ValueError):
        execute_analysis_tool(
            sales_data,
            "execute_arbitrary_python",
            {},
        )


def test_reject_non_dataframe():

    with pytest.raises(TypeError):
        execute_analysis_tool(
            [1, 2, 3],
            "statistical_summary",
            {"column": "sales"},
        )
