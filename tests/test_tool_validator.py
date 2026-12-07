
import pandas as pd
import pytest

from app.agents.tool_validator import validate_analysis_tool


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "product": ["Laptop", "Mobile", "Tablet"],
        "sales": [100, 200, 50],
        "quantity": [2, 4, 1],
    })


def test_valid_statistical_summary(sample_data):
    assert validate_analysis_tool(
        sample_data,
        "statistical_summary",
        {"column": "sales"},
    )


def test_reject_invalid_column(sample_data):
    with pytest.raises(ValueError, match="Invalid dataset column"):
        validate_analysis_tool(
            sample_data,
            "statistical_summary",
            {"column": "revenue"},
        )


def test_reject_non_numeric_column(sample_data):
    with pytest.raises(ValueError, match="must be numeric"):
        validate_analysis_tool(
            sample_data,
            "statistical_summary",
            {"column": "product"},
        )


def test_reject_missing_parameters(sample_data):
    with pytest.raises(ValueError, match="Missing parameters"):
        validate_analysis_tool(
            sample_data,
            "breakdown_by_category",
            {"category_column": "product"},
        )


def test_reject_unapproved_tool(sample_data):
    with pytest.raises(ValueError, match="Unsupported tool"):
        validate_analysis_tool(
            sample_data,
            "execute_arbitrary_python",
            {},
        )


def test_reject_unexpected_parameters(sample_data):
    with pytest.raises(ValueError, match="Unexpected parameters"):
        validate_analysis_tool(
            sample_data,
            "statistical_summary",
            {
                "column": "sales",
                "python_code": "print('hello')",
            },
        )


def test_reject_invalid_top_n(sample_data):
    with pytest.raises(ValueError, match="positive integer"):
        validate_analysis_tool(
            sample_data,
            "top_categories",
            {
                "category_column": "product",
                "value_column": "sales",
                "top_n": -1,
            },
        )

def test_reject_date_range_outside_dataset():

    df = pd.DataFrame({
        "date": pd.to_datetime([
            "2024-01-01",
            "2024-01-15",
            "2024-01-31",
        ]),
        "sales": [100, 200, 300],
    })

    with pytest.raises(ValueError, match="outside the dataset"):
        validate_analysis_tool(
            df,
            "compare_periods",
            {
                "date_column": "date",
                "value_column": "sales",
                "current_start": "2024-02-01",
                "current_end": "2024-02-28",
                "previous_start": "2024-01-01",
                "previous_end": "2024-01-31",
            },
        )