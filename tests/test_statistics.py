
import pandas as pd
import pytest

from app.analytics.statistics import (
    correlation_analysis,
    detect_outliers,
    statistical_summary,
)


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "sales": [100, 200, 300, 400, 1000],
        "quantity": [1, 2, 3, 4, 10],
        "profit": [10, 20, 30, 40, 100],
    })


def test_correlation_analysis(sample_data):
    result = correlation_analysis(
        sample_data,
        ["sales", "quantity", "profit"],
    )

    assert result.shape == (3, 3)
    assert result.loc["sales", "quantity"] == pytest.approx(1.0)


def test_outlier_detection(sample_data):
    result = detect_outliers(sample_data, "sales")

    assert len(result) == 1
    assert result.iloc[0]["value"] == 1000


def test_statistical_summary(sample_data):
    result = statistical_summary(sample_data, "sales")

    assert result["count"] == 5
    assert result["mean"] == 400
    assert result["median"] == 300
    assert result["max"] == 1000


def test_invalid_column(sample_data):
    with pytest.raises(ValueError):
        statistical_summary(sample_data, "invalid_column")
