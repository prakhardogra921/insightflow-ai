
import pandas as pd


def compare_periods(
    df: pd.DataFrame,
    date_column: str,
    value_column: str,
    current_start: str,
    current_end: str,
    previous_start: str,
    previous_end: str,
) -> dict:

    required_columns = [date_column, value_column]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Column not found: {column}")

    data = df.copy()
    data[date_column] = pd.to_datetime(
        data[date_column], errors="coerce"
    )

    if data[date_column].isna().any():
        raise ValueError("Date column contains invalid or missing dates.")

    current = data[
        (data[date_column] >= current_start)
        & (data[date_column] <= current_end)
    ]

    previous = data[
        (data[date_column] >= previous_start)
        & (data[date_column] <= previous_end)
    ]

    current_total = float(current[value_column].sum())
    previous_total = float(previous[value_column].sum())

    percentage_change = None

    if previous_total != 0:
        percentage_change = (
            (current_total - previous_total)
            / previous_total
        ) * 100

    return {
        "current_total": current_total,
        "previous_total": previous_total,
        "absolute_change": current_total - previous_total,
        "percentage_change": percentage_change,
    }


def breakdown_by_category(
    df: pd.DataFrame,
    category_column: str,
    value_column: str,
) -> pd.DataFrame:

    if category_column not in df.columns:
        raise ValueError(f"Column not found: {category_column}")

    if value_column not in df.columns:
        raise ValueError(f"Column not found: {value_column}")

    return (
        df.groupby(category_column, dropna=False)[value_column]
        .sum()
        .reset_index(name="total")
        .sort_values("total", ascending=False)
    )


def top_categories(
    df: pd.DataFrame,
    category_column: str,
    value_column: str,
    top_n: int = 5,
) -> pd.DataFrame:

    if top_n < 1:
        raise ValueError("top_n must be at least 1.")

    result = breakdown_by_category(
        df,
        category_column,
        value_column,
    )

    return result.head(top_n)
