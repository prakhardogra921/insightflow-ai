
import pandas as pd


def correlation_analysis(
    df: pd.DataFrame,
    columns: list[str],
) -> pd.DataFrame:

    if len(columns) < 2:
        raise ValueError("At least two columns are required.")

    for column in columns:
        if column not in df.columns:
            raise ValueError(f"Column not found: {column}")

    numeric_df = df[columns].select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        raise ValueError("At least two numeric columns are required.")

    return numeric_df.corr().round(4)


def detect_outliers(
    df: pd.DataFrame,
    column: str,
) -> pd.DataFrame:

    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")

    series = pd.to_numeric(df[column], errors="coerce").dropna()

    if series.empty:
        raise ValueError("Column contains no valid numeric values.")

    q1 = series.quantile(0.25)
    q3 = series.quantile(0.75)

    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = series[
        (series < lower_bound) | (series > upper_bound)
    ]

    return pd.DataFrame({
        "index": outliers.index,
        "value": outliers.values,
    })


def statistical_summary(
    df: pd.DataFrame,
    column: str,
) -> dict:

    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")

    series = pd.to_numeric(df[column], errors="coerce").dropna()

    if series.empty:
        raise ValueError("Column contains no valid numeric values.")

    return {
        "count": int(series.count()),
        "mean": float(series.mean()),
        "median": float(series.median()),
        "std": float(series.std()),
        "min": float(series.min()),
        "max": float(series.max()),
        "q1": float(series.quantile(0.25)),
        "q3": float(series.quantile(0.75)),
    }
