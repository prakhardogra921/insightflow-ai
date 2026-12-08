# Documentation for `statistics.py` in InsightFlow AI

## Overview

The `statistics.py` module is a critical component of the InsightFlow AI project, responsible for performing statistical analysis, detecting outliers, and generating a statistical summary for selected columns within a DataFrame. This module is essential for data analysts to gain insights into the distribution and characteristics of data.

## Module Purpose and Responsibility

The primary purpose of this module is to provide robust statistical tools for data analysis. It includes functions for:
- **Correlation Analysis:** Measuring the strength and direction of the relationship between pairs of numeric columns.
- **Outlier Detection:** Identifying values that lie outside the interquartile range, which can be crucial for data cleaning and anomaly detection.
- **Statistical Summary:** Providing a concise summary of key statistical measures for a single numeric column.

## Key Classes and Functions

### `correlation_analysis`

```python
def correlation_analysis(
    df: pd.DataFrame,
    columns: list[str],
) -> pd.DataFrame:
```

**Purpose:**
- To calculate the correlation between pairs of numeric columns in a DataFrame.

**Parameters:**
- `df (pd.DataFrame)`: The input DataFrame.
- `columns (list[str])`: A list of column names for which to calculate the correlation.

**Returns:**
- A DataFrame containing the correlation coefficients between the specified columns.

**Important Considerations:**
- The function raises a `ValueError` if fewer than two columns are provided or if any of the specified columns are not found in the DataFrame.
- It only returns correlations for numeric columns.

**Example Usage:**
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

### `detect_outliers`

```python
def detect_outliers(
    df: pd.DataFrame,
    column: str,
) -> pd.DataFrame:
```

**Purpose:**
- To identify and return outliers in a specified column based on the interquartile range (IQR).

**Parameters:**
- `df (pd.DataFrame)`: The input DataFrame.
- `column (str)`: The name of the column for which to detect outliers.

**Returns:**
- A DataFrame containing the index and value of the detected outliers.

**Important Considerations:**
- The function raises a `ValueError` if the specified column is not found or if the column contains no valid numeric values.
- Outliers are identified as values that fall outside the range `Q1 - 1.5 * IQR` to `Q3 + 1.5 * IQR`.

**Example Usage:**
```python
import pandas as pd

data = {
    'A': [1, 2, 3, 4, 5, 100]
}

df = pd.DataFrame(data)

detect_outliers(df, 'A')
```

### `statistical_summary`

```python
def statistical_summary(
    df: pd.DataFrame,
    column: str,
) -> dict:
```

**Purpose:**
- To generate a statistical summary for a specified numeric column.

**Parameters:**
- `df (pd.DataFrame)`: The input DataFrame.
- `column (str)`: The name of the column for which to generate the summary.

**Returns:**
- A dictionary containing key statistical measures for the specified column.

**Important Considerations:**
- The function raises a `ValueError` if the specified column is not found or if the column contains no valid numeric values.
- The summary includes measures such as count, mean, median, standard deviation, minimum, maximum, and quartiles.

**Example Usage:**
```python
import pandas as pd

data = {
    'A': [1, 2, 3, 4, 5]
}

df = pd.DataFrame(data)

statistical_summary(df, 'A')
```

## Execution Flow

1. **Correlation Analysis:**
   - Input: DataFrame `df` and list of column names `columns`.
   - Process:
     - Validate input columns.
     - Extract numeric columns.
     - Compute correlation matrix.
     - Round results to 4 decimal places.
   - Output: DataFrame of correlation coefficients.

2. **Outlier Detection:**
   - Input: DataFrame `df` and column name `column`.
   - Process:
     - Validate column.
     - Convert column values to numeric.
     - Compute quartiles and IQR.
     - Identify outliers based on IQR.
   - Output: DataFrame of outlier indices and values.

3. **Statistical Summary:**
   - Input: DataFrame `df` and column name `column`.
   - Process:
     - Validate column.
     - Convert column values to numeric.
     - Compute key statistical measures.
   - Output: Dictionary of statistical summary measures.

## Dependencies and Interactions

- **Dependencies:** The functions rely on the `pandas` library for DataFrame operations and statistical computations.
- **Interactions:** These functions are used within the InsightFlow AI project to preprocess and analyze data before further processing or visualization.

## Design Decisions

- **Validation Checks:** Each function includes detailed validation checks to ensure robustness and to prevent errors due to incorrect inputs.
- **Rounding:** The `correlation_analysis` function rounds the correlation coefficients to four decimal places for readability.
- **Outlier Detection:** The IQR method is used to identify outliers, which is a common and effective approach in statistics.

## Error Handling, Validation, and Edge Cases

- **Input Validation:**
  - Functions validate the input DataFrame and columns.
  - Ensure that the columns contain valid numeric values.
- **Edge Cases:**
  - Handle cases where no valid numeric values are found in the specified columns.
  - Ensure that at least two columns are provided for correlation analysis.

## Contribution to Agentic AI Workflow

- **Data Preparation:** The functions in `statistics.py` are integral to data preparation, allowing for quick and accurate analysis of data distributions and relationships.
- **Insight Generation:** By providing statistical summaries, detecting outliers, and calculating correlations, these functions help in generating insights that are crucial for making data-driven decisions.

## Conclusion

The `statistics.py` module offers essential statistical tools for data analysis within the InsightFlow AI project. By ensuring robust validation, clear error handling, and accurate computation, these functions support the broader data analysis workflow, enabling effective data-driven insights.

