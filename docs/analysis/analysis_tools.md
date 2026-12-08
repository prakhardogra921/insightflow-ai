# Analysis and Documentation for `analysis.py`

## Overview

This module, `analysis.py`, is a crucial component of the `InsightFlow AI` project, focusing on data analysis and comparison functionalities. It utilizes `pandas` for data manipulation and provides functions for comparing time periods and categorizing data. The module interacts with other modules through data frames and specific parameters, contributing to the overall Agentic AI workflow.

## Purpose and Responsibilities

The primary responsibility of this module is to analyze and compare data across different time periods and categories. Specifically, it provides functions for comparing the total values between two time periods and categorizing data by a specified column. This analysis is essential for understanding trends and making informed decisions.

## Key Components

### Functions

1. **`compare_periods`**
2. **`breakdown_by_category`**
3. **`top_categories`**

### Important Variables and Parameters

- **`df`**: The input DataFrame.
- **`date_column`**: The name of the column containing dates.
- **`value_column`**: The name of the column containing the values to be analyzed.
- **`current_start` and `current_end`**: The start and end dates for the current period.
- **`previous_start` and `previous_end`**: The start and end dates for the previous period.
- **`category_column`**: The name of the column used for categorization.
- **`top_n`**: The number of top categories to return (default is 5).

## Execution Flow

### Step-by-Step Execution

1. **`compare_periods` Function**:
    - **Input Parameters**: `df`, `date_column`, `value_column`, `current_start`, `current_end`, `previous_start`, `previous_end`.
    - **Steps**:
        1. Check if the required columns are present.
        2. Convert the `date_column` to datetime type.
        3. Filter the DataFrame for the current and previous periods.
        4. Calculate the total values for the current and previous periods.
        5. Calculate the percentage change if applicable.
        6. Return a dictionary with the results.

2. **`breakdown_by_category` Function**:
    - **Input Parameters**: `df`, `category_column`, `value_column`.
    - **Steps**:
        1. Check if the required columns are present.
        2. Group the DataFrame by `category_column` and sum the `value_column`.
        3. Reset the index and rename the column to "total".
        4. Sort the resulting DataFrame by "total" in descending order.
        5. Return the sorted DataFrame.

3. **`top_categories` Function**:
    - **Input Parameters**: `df`, `category_column`, `value_column`, `top_n`.
    - **Steps**:
        1. Check if `top_n` is valid.
        2. Call `breakdown_by_category` to get the breakdown of categories.
        3. Return the top `n` categories based on the "total" value.

## Code Snippets

### `compare_periods` Function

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

### `breakdown_by_category` Function

```python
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
```

### `top_categories` Function

```python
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
```

## Important Design Decisions

1. **Validation**: The functions validate input parameters to ensure that required columns are present and that the data types are correct. This helps in maintaining robustness.
2. **Error Handling**: The functions raise `ValueError` for invalid input, such as missing columns or invalid date formats.
3. **Efficiency**: The use of `groupby` and `sum` in `breakdown_by_category` ensures efficient aggregation of data.

## Error Handling, Validation, and Edge Cases

- **`compare_periods`**:
    - Raises `ValueError` if required columns are missing.
    - Raises `ValueError` if the date column contains invalid or missing dates.

- **`breakdown_by_category`**:
    - Raises `ValueError` if required columns are missing.

- **`top_categories`**:
    - Raises `ValueError` if `top_n` is less than 1.

## Contribution to Agentic AI Workflow

This module plays a critical role in analyzing data trends and making them accessible for further processing or visualization. The functions provide a structured way to compare time periods and categorize data, which are essential for generating insights and driving decisions.

## Example Use Cases

### Example 1: Comparing Sales Data

```python
# Sample DataFrame
data = {
    'date': ['2023-01-01', '2023-01-02', '2023-02-01', '2023-02-02'],
    'sales': [100, 200, 300, 400]
}
df = pd.DataFrame(data)

# Compare sales from Jan-2023 to Feb-2023
current_start, current_end = '2023-01-01', '2023-01-31'
previous_start, previous_end = '2023-02-01', '2023-02-28'

result = compare_periods(df, 'date', 'sales', current_start, current_end, previous_start, previous_end)
print(result)
```

### Example 2: Breaking Down Sales by Category

```python
# Sample DataFrame
data = {
    'category': ['A', 'A', 'B', 'B'],
    'date': ['2023-01-01', '2023-01-02', '2023-02-01', '2023-02-02'],
    'sales': [100, 200, 300, 400]
}
df = pd.DataFrame(data)

# Break down sales by category
category_column = 'category'
value_column = 'sales'

result = breakdown_by_category(df, category_column, value_column)
print(result)

# Get top 2 categories
top_n = 2
top_categories_result = top_categories(df, category_column, value_column, top_n)
print(top_categories_result)
```

This documentation provides a comprehensive understanding of the `analysis.py` module, highlighting its functionality, implementation, and contributions to the broader project.

