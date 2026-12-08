# Analytics Engine

The Analytics Engine is a critical component of the InsightFlow AI project, providing a suite of tools for data analysis and comparison. This chapter delves into the functionality, implementation, and limitations of the `analysis.py` and `statistics.py` modules, which are key contributors to the overall Agentic AI workflow.

## Introduction

The Analytics Engine utilizes `pandas` for data manipulation and analysis, offering functions for comparing data across different time periods, categorizing data, detecting outliers, and generating statistical summaries. This chapter aims to provide a comprehensive understanding of the implementation and usage of these tools.

## Analysis Tools

### 1. `compare_periods` Function

#### Purpose and Implementation

The `compare_periods` function compares the total values between two time periods and calculates the percentage change if applicable.

#### Parameters
- `df`: The input DataFrame.
- `date_column`: The name of the column containing dates.
- `value_column`: The name of the column containing the values to be analyzed.
- `current_start` and `current_end`: The start and end dates for the current period.
- `previous_start` and `previous_end`: The start and end dates for the previous period.

#### Steps
1. **Input Validation**: Check if the required columns are present and validate date formats.
2. **Filtering**: Filter the DataFrame for the current and previous periods.
3. **Calculation**: Calculate the total values for the current and previous periods.
4. **Percentage Change**: Calculate the percentage change if the previous total is non-zero.
5. **Return Results**: Return a dictionary with the results.

#### Code Example
```python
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
```

#### Example Usage
```python
# Sample DataFrame
data = {
    'date': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-02-01', '2023-02-02'],
    'sales': [100, 200, 150, 300, 400]
}

df = pd.DataFrame(data)

correlation_analysis(df, ['date', 'sales'])
```

### 2. `correlation_analysis` Function

#### Purpose and Implementation

The `correlation_analysis` function measures the strength and direction of the relationship between pairs of numeric columns in a DataFrame.

#### Parameters
- `df (pd.DataFrame)`: The input DataFrame.
- `columns (list[str])`: A list of column names for which to calculate the correlation.

#### Steps
1. **Input Validation**: Validate input columns.
2. **Extract Numeric Columns**: Extract numeric columns.
3. **Compute Correlation Matrix**: Compute the correlation matrix.
4. **Return Results**: Round results to 4 decimal places and return as a DataFrame.

#### Code Example
```python
def correlation_analysis(
    df: pd.DataFrame,
    columns: list[str],
) -> pd.DataFrame:
    if len(columns) < 2:
        raise ValueError("At least two columns are required.")
    
    numeric_columns = [col for col in columns if pd.api.types.is_numeric_dtype(df[col])]
    if not numeric_columns:
        raise ValueError("No valid numeric columns found.")
    
    correlation_matrix = df[numeric_columns].corr().round(4)
    return correlation_matrix
```

#### Example Usage
```python
import pandas as pd

data = {
    'A': [1, 2, 3, 4, 5],
    'B': [5, 4, 3, 2, 1],
    'C': [2, 3, 4, 5, 6]
}

df = pd.DataFrame(data)

correlation_analysis(df, ['A', 'B', 'C'])
```

### 3. `detect_outliers` Function

#### Purpose and Implementation

The `detect_outliers` function identifies and returns outliers in a specified column based on the interquartile range (IQR).

#### Parameters
- `df (pd.DataFrame)`: The input DataFrame.
- `column (str)`: The name of the column for which to detect outliers.

#### Steps
1. **Input Validation**: Validate column and convert values to numeric.
2. **Compute Quartiles and IQR**: Compute the quartiles and IQR.
3. **Identify Outliers**: Identify outliers based on the IQR.
4. **Return Results**: Return a DataFrame of outlier indices and values.

#### Code Example
```python
def detect_outliers(
    df: pd.DataFrame,
    column: str,
) -> pd.DataFrame:
    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")
    
    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError(f"Column {column} does not contain valid numeric values.")
    
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1
    
    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr
    
    outliers = df[(df[column] < lower_bound) | (df[column] > upper_bound)]
    
    return outliers
```

#### Example Usage
```python
import pandas as pd

data = {
    'A': [1, 2, 3, 4, 5, 100]
}

df = pd.DataFrame(data)

detect_outliers(df, 'A')
```

### 4. `statistical_summary` Function

#### Purpose and Implementation

The `statistical_summary` function generates a statistical summary for a specified numeric column.

#### Parameters
- `df (pd.DataFrame)`: The input DataFrame.
- `column (str)`: The name of the column for which to generate the summary.

#### Steps
1. **Input Validation**: Validate column and convert values to numeric.
2. **Compute Key Measures**: Compute key statistical measures.
3. **Return Results**: Return a dictionary containing the summary measures.

#### Code Example
```python
def statistical_summary(
    df: pd.DataFrame,
    column: str,
) -> dict:
    if column not in df.columns:
        raise ValueError(f"Column not found: {column}")
    
    if not pd.api.types.is_numeric_dtype(df[column]):
        raise ValueError(f"Column {column} does not contain valid numeric values.")
    
    summary = {
        "count": df[column].count(),
        "mean": df[column].mean(),
        "median": df[column].median(),
        "std": df[column].std(),
        "min": df[column].min(),
        "max": df[column].max(),
        "q1": df[column].quantile(0.25),
        "q3": df[column].quantile(0.75)
    }
    
    return summary
```

#### Example Usage
```python
import pandas as pd

data = {
    'A': [1, 2, 3, 4, 5]
}

df = pd.DataFrame(data)

statistical_summary(df, 'A')
```

## Limitations

- **Input Validation**: The functions enforce strict input validation, which can be restrictive but ensures robustness.
- **Rounding**: The `correlation_analysis` function rounds the correlation coefficients to four decimal places for readability.
- **Outlier Detection**: The IQR method is used for outlier detection, which may not be suitable for all types of data distributions.

## Conclusion

The Analytics Engine provides a comprehensive set of tools for data analysis and comparison, enabling effective data-driven insights within the InsightFlow AI project. By leveraging robust validation, accurate computation, and clear error handling, these functions support the broader data analysis workflow, ensuring that data is prepared and analyzed with precision.

## Dependencies

- **`pandas`**: The core library for DataFrame operations and statistical computations.

## Interactions

- **Interactions**: These functions are used within the InsightFlow AI project to preprocess and analyze data before further processing or visualization. They are integrated into the overall data pipeline, contributing to the generation of meaningful insights.

---

This chapter provides a detailed overview of the `analysis.py` and `statistics.py` modules, explaining their purpose, implementation, and limitations. By understanding these tools, users can effectively utilize the Analytics Engine for data analysis and comparison within the InsightFlow AI project.

