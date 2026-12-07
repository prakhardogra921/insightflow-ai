
import pandas as pd
import pytest

from app.analytics.analysis import (
    compare_periods,
    breakdown_by_category,
    top_categories,
)


@pytest.fixture
def sales_data():
    return pd.DataFrame({
        "date": [
            "2026-01-05",
            "2026-01-10",
            "2026-02-05",
            "2026-02-10",
        ],
        "product": [
            "Laptop",
            "Mobile",
            "Laptop",
            "Mobile",
        ],
        "sales": [100, 200, 80, 120],
    })


def test_compare_periods(sales_data):
    result = compare_periods(
        df=sales_data,
        date_column="date",
        value_column="sales",
        current_start="2026-02-01",
        current_end="2026-02-28",
        previous_start="2026-01-01",
        previous_end="2026-01-31",
    )

    assert result["current_total"] == 200
    assert result["previous_total"] == 300
    assert result["percentage_change"] == pytest.approx(-33.3333, abs=0.001)


def test_breakdown_by_category(sales_data):
    result = breakdown_by_category(
        sales_data,
        "product",
        "sales",
    )

    assert result.iloc[0]["product"] == "Mobile"
    assert result.iloc[0]["total"] == 320


def test_top_categories(sales_data):
    result = top_categories(
        sales_data,
        "product",
        "sales",
        top_n=1,
    )

    assert len(result) == 1
    assert result.iloc[0]["product"] == "Mobile"


def test_invalid_column(sales_data):
    with pytest.raises(ValueError):
        breakdown_by_category(
            sales_data,
            "invalid_column",
            "sales",
        )
