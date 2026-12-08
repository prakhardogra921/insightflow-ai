# Documentation for `test_planner.py` in InsightFlow AI

## Overview

The `test_planner.py` file in the InsightFlow AI project contains test cases for the `InvestigationPlanner` class, which is part of the `app.agents.planner` module. This module is responsible for generating an investigation plan for an AI analyst based on a given question and dataset profile.

## Purpose and Responsibility

The `InvestigationPlanner` class is designed to analyze a given question and dataset profile to generate a structured plan for the AI analyst to follow. The test cases in this file verify that the planner produces a valid investigation plan with the correct tools and parameters.

## Key Components

### Classes and Functions

- **`InvestigationPlanner`**: The main class that creates an investigation plan based on a question and dataset profile.
- **`test_investigation_planner`**: A test function to validate the functionality of the `InvestigationPlanner`.

### Important Variables

- **`dataset_profile`**: A dictionary containing metadata about the dataset, such as the number of rows and columns, data types, and missing values.
- **`question`**: A string representing the user's question for the AI analyst.
- **`response`**: The output from the `create_plan` method, which is a JSON-formatted string representing the investigation plan.

## Execution Flow

1. **Initialization**: The `InvestigationPlanner` instance is created.
2. **Input Data Preparation**: The `dataset_profile` and `question` are defined.
3. **Plan Creation**: The `create_plan` method of the `InvestigationPlanner` class is called with the `question` and `dataset_profile` as arguments.
4. **Output Handling**: The response from the `create_plan` method is printed in a formatted manner.
5. **Assertion Validation**: The response is parsed and validated using assertions to ensure it contains the expected keys and values.

## Code Analysis

### Test Function

```python
import json

from app.agents.planner import InvestigationPlanner

def test_investigation_planner():
    planner = InvestigationPlanner()

    dataset_profile = {
        "row_count": 10000,
        "column_count": 5,
        "columns": {
            "date": {
                "dtype": "datetime64[ns]",
                "missing_values": 0,
                "unique_values": 365
            },
            "product": {
                "dtype": "object",
                "missing_values": 0,
                "unique_values": 12
            },
            "region": {
                "dtype": "object",
                "missing_values": 0,
                "unique_values": 5
            },
            "sales": {
                "dtype": "float64",
                "missing_values": 10,
                "unique_values": 8500
            },
            "quantity": {
                "dtype": "int64",
                "missing_values": 0,
                "unique_values": 100
            }
        },
        "duplicate_rows": 5
    }

    question = (
        "Why did sales drop by 20% compared "
        "with the previous month?"
    )

    response = planner.create_plan(
        question=question,
        dataset_profile=dataset_profile,
    )

    print("\n" + "=" * 60)
    print("INSIGHTFLOW AI - INVESTIGATION PLAN")
    print("=" * 60)

    print(json.dumps(json.loads(response), indent=4))

    result = json.loads(response)

    assert "objective" in result
    assert "investigation_steps" in result
    assert len(result["investigation_steps"]) > 0

    allowed_tools = {
        "breakdown_by_category",
        "top_categories",
        "statistical_summary",
        "detect_outliers",
        "correlation_analysis",
        "compare_periods",
    }

    for step in result["investigation_steps"]:
        assert step["tool"] in allowed_tools
        assert isinstance(step["parameters"], dict)
        assert "analysis" in step
        assert "expected_output" in step
```

### Explanation

- **Initialization**: An instance of `InvestigationPlanner` is created.
- **Dataset Profile**: A detailed dataset profile is defined, including the number of rows, columns, and specific metadata for each column.
- **Question**: A user question is specified, asking for the reason behind a 20% drop in sales.
- **Plan Creation**: The `create_plan` method is called with the `question` and `dataset_profile` to generate an investigation plan.
- **Output**: The generated plan is printed in a formatted JSON structure.
- **Validation**: Assertions are used to ensure the generated plan contains the necessary keys and that the tools used are within the allowed set.

## Important Design Decisions

- **JSON Output**: The `create_plan` method returns a JSON string, which is then parsed and validated. This ensures that the output is structured and easily understandable.
- **Tool Validation**: The test ensures that the tools proposed by the planner are within a predefined set of allowed tools, ensuring consistency and reliability.

## Error Handling and Edge Cases

- The test function includes assertions to validate the structure and content of the generated plan. This helps in catching issues early during development.
- The test does not explicitly handle errors, but the assertions act as a form of error handling by ensuring the expected structure is present.

## Contribution to Overall Workflow

The `InvestigationPlanner` and its test cases contribute to the overall workflow by ensuring that the AI analyst has a structured and validated plan to follow. This enhances the reliability and efficiency of the AI analysis process.

## Conclusion

The `test_planner.py` file provides comprehensive testing of the `InvestigationPlanner` class, ensuring that it generates valid and useful investigation plans. This is critical for the reliability and effectiveness of the InsightFlow AI system.

