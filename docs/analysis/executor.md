# Documentation for `tool_executor.py` in InsightFlow AI

## Overview

The `tool_executor.py` module in the InsightFlow AI project is responsible for executing predefined analytical functions against a given DataFrame. This module ensures that only approved and validated tools can be run, thereby maintaining the integrity and consistency of the analytical process. The module handles different types of analyses, including breakdown by category, top categories, statistical summary, outlier detection, correlation analysis, and period comparison.

## Purpose and Responsibility

The primary purpose of the `tool_executor.py` module is to serve as a central point for executing various analytical functions on provided data. It ensures that the input data is in the correct format, validates the tool being executed, and handles the execution of the tool based on its name and parameters. The module also converts the output to a format suitable for further processing or display.

## Important Classes, Functions, and Methods

### Classes

- None

### Functions

- `execute_analysis_tool(df: pd.DataFrame, tool_name: str, parameters: dict)`

### Methods

- `validate_analysis_tool(df: pd.DataFrame, tool_name: str, parameters: dict)`

### Variables

- None

## Execution Flow

1. **Input Validation**:
   - The function `execute_analysis_tool` first checks if the input DataFrame is a `pandas` DataFrame and if the parameters are a dictionary. If not, it raises a `TypeError`.

2. **Tool Validation**:
   - The function calls `validate_analysis_tool` to ensure that the tool being executed is registered and valid.

3. **Tool Execution**:
   - Depending on the `tool_name`, the appropriate analytical function is called with the provided parameters.

4. **Result Conversion**:
   - The result of the analytical function is converted to a dictionary format suitable for further processing or display.

5. **Exception Handling**:
   - The function includes error handling to manage unexpected output types.

## Dependencies and Interactions

- **Tool Validation**:
  - The `execute_analysis_tool` function calls the `validate_analysis_tool` function from the `tool_validator` module to ensure that the tool is registered and valid.

- **Analytical Functions**:
  - The `execute_analysis_tool` function calls various analytical functions from the `analysis` and `statistics` modules, including `breakdown_by_category`, `top_categories`, `statistical_summary`, `detect_outliers`, `correlation_analysis`, and `compare_periods`.

## Code Snippets

### Input Validation and Tool Validation

```python
# Validate input types
if not isinstance(df, pd.DataFrame):
    raise TypeError("Input must be a pandas DataFrame.")

if not isinstance(parameters, dict):
    raise TypeError("Parameters must be a dictionary.")
    
# Validate the tool
validate_analysis_tool(
    df=df,
    tool_name=tool_name,
    parameters=parameters,
)
```

### Tool Execution

```python
if tool_name == "breakdown_by_category":
    result = breakdown_by_category(
        df,
        parameters["category_column"],
        parameters["value_column"],
    )

elif tool_name == "top_categories":
    result = top_categories(
        df,
        parameters["category_column"],
        parameters["value_column"],
        parameters.get("top_n", 5),
    )

elif tool_name == "statistical_summary":
    result = statistical_summary(
        df,
        parameters["column"],
    )

elif tool_name == "detect_outliers":
    result = detect_outliers(
        df,
        parameters["column"],
    )

elif tool_name == "correlation_analysis":
    result = correlation_analysis(
        df,
        parameters["columns"],
    )

elif tool_name == "compare_periods":
    result = compare_periods(
        df,
        parameters["date_column"],
        parameters["value_column"],
        parameters["current_start"],
        parameters["current_end"],
        parameters["previous_start"],
        parameters["previous_end"],
    )
```

### Result Conversion

```python
# Preserve row labels for correlation matrices
if tool_name == "correlation_analysis":
    return (
        result
        .rename_axis("column")
        .reset_index()
        .to_dict(orient="records")
    )

# Convert other Pandas DataFrames into ordinary Python structures
if isinstance(result, pd.DataFrame):
    return result.to_dict(orient="records")

if isinstance(result, dict):
    return result

raise TypeError("Unexpected analysis result type.")
```

## Important Design Decisions

1. **Input Validation**:
   - Ensuring that the input DataFrame is a `pandas` DataFrame and the parameters are a dictionary helps prevent runtime errors and ensures the function operates correctly.

2. **Tool Validation**:
   - Using the `validate_analysis_tool` function ensures that only registered and validated tools can be executed, maintaining the integrity of the analysis process.

3. **Result Conversion**:
   - Converting the result to a dictionary format ensures that the output is consistent and suitable for further processing or display, regardless of the type of result produced by the analytical functions.

## Error Handling and Validation

The function includes robust error handling for input types and unexpected result types. This ensures that the module can gracefully handle incorrect inputs and unexpected outputs, providing clear error messages and preventing runtime errors.

## Contribution to the Overall Agentic AI Workflow

The `execute_analysis_tool` function plays a critical role in the overall workflow of the Agentic AI Data Analyst. It acts as a central point for executing various analytical functions, ensuring that the data analysis process is efficient, reliable, and consistent. By validating tools and inputs, the function helps maintain the integrity of the data and the results, making it a crucial component of the InsightFlow AI project.

