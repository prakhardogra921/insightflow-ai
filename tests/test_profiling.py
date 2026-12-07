
import pandas as pd
import pytest

from app.data.profiling import profile_dataframe


def test_profile_basic_dataframe():
    df = pd.DataFrame({
        "product": ["A", "B", "A"],
        "revenue": [100, 200, 100],
        "quantity": [1, 2, 1],
    })

    result = profile_dataframe(df)

    assert result["row_count"] == 3
    assert result["column_count"] == 3
    assert result["duplicate_rows"] == 1
    assert result["columns"]["product"]["unique_values"] == 2
    assert result["numeric_statistics"]["revenue"]["mean"] == pytest.approx(
        133.3333, abs=0.001
    )


def test_profile_missing_values():
    df = pd.DataFrame({
        "name": ["A", None, "C"],
        "score": [10, None, 30],
    })

    result = profile_dataframe(df)

    assert result["columns"]["name"]["missing_values"] == 1
    assert result["columns"]["score"]["missing_values"] == 1


def test_profile_empty_dataframe():
    df = pd.DataFrame()

    with pytest.raises(ValueError):
        profile_dataframe(df)


def test_profile_rejects_non_dataframe():
    with pytest.raises(TypeError):
        profile_dataframe([1, 2, 3])
