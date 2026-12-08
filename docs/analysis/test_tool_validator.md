# Documentation for `test_tool_validator.py` in InsightFlow AI

This chapter documents the `test_tool_validator.py` file, which contains unit tests for the `validate_analysis_tool` function in the `app.agents.tool_validator` module. These tests ensure that the tool validation logic works as expected, covering various scenarios including valid and invalid inputs.

## Purpose and Responsibility

The `test_tool_validator.py` file contains unit tests to verify the functionality of the `validate_analysis_tool` function, which is responsible for validating the parameters and the tool name passed to it. This function is crucial for ensuring that only valid and supported tools are executed, thereby preventing potential errors and security issues.

## Explanation of Important Classes, Functions, Methods, and Variables

- **`validate_analysis_tool`**:
  - **Purpose**: Validates the input parameters and tool name for an analysis tool.
  - **Parameters**:
    - `data` (DataFrame): The input data on which the tool will be applied.
    - `tool_name` (str): The name of the tool to be validated.
    - `params` (dict): The parameters to be passed to the tool.

- **`sample_data`**:
  - **Purpose**: A fixture that returns a sample DataFrame for testing.

- **`test_valid_statistical_summary`**:
  - **Purpose**: Verifies that the `statistical_summary` tool is valid when given a valid column.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with valid parameters.
    - Asserts that the function does not raise an exception.

- **`test_reject_invalid_column`**:
  - **Purpose**: Verifies that the `statistical_summary` tool raises an error when given an invalid column.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with an invalid column.
    - Asserts that a `ValueError` is raised with the expected message.

- **`test_reject_non_numeric_column`**:
  - **Purpose**: Verifies that the `statistical_summary` tool raises an error when given a non-numeric column.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with a non-numeric column.
    - Asserts that a `ValueError` is raised with the expected message.

- **`test_reject_missing_parameters`**:
  - **Purpose**: Verifies that the `breakdown_by_category` tool raises an error when missing required parameters.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with missing parameters.
    - Asserts that a `ValueError` is raised with the expected message.

- **`test_reject_unapproved_tool`**:
  - **Purpose**: Verifies that an unsupported tool raises an error.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with an unapproved tool name.
    - Asserts that a `ValueError` is raised with the expected message.

- **`test_reject_unexpected_parameters`**:
  - **Purpose**: Verifies that unexpected parameters raise an error.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with unexpected parameters.
    - Asserts that a `ValueError` is raised with the expected message.

- **`test_reject_invalid_top_n`**:
  - **Purpose**: Verifies that a negative value for `top_n` raises an error.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with a negative `top_n` value.
    - Asserts that a `ValueError` is raised with the expected message.

- **`test_reject_date_range_outside_dataset`**:
  - **Purpose**: Verifies that date ranges outside the dataset raise an error.
  - **Execution Flow**:
    - Calls `validate_analysis_tool` with date ranges that are outside the dataset.
    - Asserts that a `ValueError` is raised with the expected message.

## Execution Flow

### `test_valid_statistical_summary`

```python
def test_valid_statistical_summary(sample_data):
    assert validate_analysis_tool(
        sample_data,
        "statistical_summary",
        {"column": "sales"},
    )
```

1. The function `validate_analysis_tool` is called with valid parameters.
2. The function does not raise an exception, and the test passes.

### `test_reject_invalid_column`

```python
def test_reject_invalid_column(sample_data):
    with pytest.raises(ValueError, match="Invalid dataset column"):
        validate_analysis_tool(
            sample_data,
            "statistical_summary",
            {"column": "revenue"},
        )
```

1. The function `validate_analysis_tool` is called with an invalid column.
2. A `ValueError` is raised with the expected message.

### `test_reject_non_numeric_column`

```python
def test_reject_non_numeric_column(sample_data):
    with pytest.raises(ValueError, match="must be numeric"):
        validate_analysis_tool(
            sample_data,
            "statistical_summary",
            {"column": "product"},
        )
```

1. The function `validate_analysis_tool` is called with a non-numeric column.
2. A `ValueError` is raised with the expected message.

### `test_reject_missing_parameters`

```python
def test_reject_missing_parameters(sample_data):
    with pytest.raises(ValueError, match="Missing parameters"):
        validate_analysis_tool(
            sample_data,
            "breakdown_by_category",
            {"category_column": "product"},
        )
```

1. The function `validate_analysis_tool` is called with missing parameters.
2. A `ValueError` is raised with the expected message.

### `test_reject_unapproved_tool`

```python
def test_reject_unapproved_tool(sample_data):
    with pytest.raises(ValueError, match="Unsupported tool"):
        validate_analysis_tool(
            sample_data,
            "execute_arbitrary_python",
            {},
        )
```

1. The function `validate_analysis_tool` is called with an unapproved tool name.
2. A `ValueError` is raised with the expected message.

### `test_reject_unexpected_parameters`

```python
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
```

1. The function `validate_analysis_tool` is called with unexpected parameters.
2. A `ValueError` is raised with the expected message.

### `test_reject_invalid_top_n`

```python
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
```

1. The function `validate_analysis_tool` is called with an invalid `top_n` value.
2. A `ValueError` is raised with the expected message.

### `test_reject_date_range_outside_dataset`

```python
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
```

1. The function `validate_analysis_tool` is called with date ranges outside the dataset.
2. A `ValueError` is raised with the expected message.

## Dependencies and Interactions

The tests in `test_tool_validator.py` rely on the `validate_analysis_tool` function and the `pandas` library for DataFrame manipulation. The tests are designed to cover various scenarios, ensuring that the tool validation logic works correctly.

## Design Decisions

1. **Parameter Validation**: The tests ensure that all required parameters are present and valid. This prevents unexpected behavior when the tool is executed.
2. **Tool Name Validation**: The tests ensure that only approved tools can be executed, preventing the execution of unapproved tools.
3. **Date Range Validation**: The tests ensure that date ranges provided to tools like `compare_periods` are within the dataset, preventing potential errors.

## Error Handling, Validation, and Edge Cases

- **Parameter Validation**: The tests cover various parameter validation scenarios, ensuring that invalid inputs result in appropriate errors.
- **Tool Name Validation**: The tests ensure that unsupported tools raise errors, preventing the execution of unapproved code.
- **Date Range Validation**: The tests ensure that date ranges provided to tools are within the dataset, preventing out-of-range errors.

## Contribution to Overall Workflow

The tests in `test_tool_validator.py` contribute to the overall reliability and security of the InsightFlow AI project by ensuring that only valid and supported tools are executed. This prevents potential errors and security issues, ensuring a robust and reliable data analysis workflow.

By thoroughly validating the inputs and tool names, these tests enhance the overall reliability of the system, making it more secure and user-friendly.

