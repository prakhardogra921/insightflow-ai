# Documentation for `test_agent_graph.py`

## Overview

The `test_agent_graph.py` file contains a series of test cases that verify the behavior of the `create_agent_graph` function and the `AgentGraph` class in the `app.agents.graph` module. These tests cover the execution of data analysis tasks, handling of invalid parameters, and recovery mechanisms for failed operations. The module is a crucial part of the InsightFlow AI framework, responsible for orchestrating the analysis process and managing retries.

## Purpose and Responsibility

The `AgentGraph` class and related functions are responsible for creating and executing an agent graph that processes data and generates insights. The tests in this file ensure that the graph can handle various scenarios, including successful analysis, invalid parameters, and retry mechanisms.

## Important Classes, Functions, and Variables

### Classes

- **`AgentGraph`**: The main class responsible for orchestrating the analysis process.
- **`InvestigationPlanner`**: A class that generates an analysis plan based on the input question and dataset profile.
- **`ResponseGenerator`**: A class that generates the final response based on the analysis results.

### Functions

- **`create_agent_graph`**: A function that initializes and returns an `AgentGraph` instance.
- **`execute_analysis_tool`**: A function that executes a specific analysis tool on the given dataset.

### Variables

- **`initial_state`**: A dictionary representing the initial state of the analysis process, containing the question, dataset profile, and dataset.
- **`result`**: A dictionary containing the final analysis results, including the final response, analysis summary, and execution trace.

## Execution Flow

1. **Initialization and Setup**:
   - Import necessary libraries and modules.
   - Define the initial dataset and dataset profile.
   - Create the `AgentGraph` instance.

2. **Test Case 1: Execution of Analysis**:
   - Define the initial state with a question and dataset.
   - Invoke the `AgentGraph` instance to execute the analysis.
   - Assert that the final response contains the expected result and that the analysis results are successful.

3. **Test Case 2: Handling Invalid Tool Parameters**:
   - Define the initial state with an invalid column parameter.
   - Assert that an exception is raised due to the invalid parameter.

4. **Test Case 3: Retrying Once After Failure**:
   - Define the initial state and the first and second plans.
   - Monkeypatch the necessary modules to simulate a failing execution and successful replanning.
   - Assert that the graph retries once and successfully completes the analysis.

5. **Test Case 4: Recovering After Replanning**:
   - Define the initial state and the first and second plans.
   - Monkeypatch the necessary modules to simulate a failing initial execution and a successful second attempt.
   - Assert that the graph successfully recovers and completes the analysis.

## Dependency and Interaction

- **Dependencies**: The tests rely on the `pandas` library for data handling, the `app.agents.graph` module for the `AgentGraph` and related classes, and `pytest` for test assertions.
- **Interactions**: The tests interact with the `AgentGraph` instance by setting its initial state and invoking the `invoke` method. The tests also interact with the `execute_analysis_tool` function and the `InvestigationPlanner` and `ResponseGenerator` classes.

## Important Design Decisions

- **Retry Mechanism**: The tests ensure that the `AgentGraph` can handle and recover from failed executions by retrying and replanning.
- **Error Handling**: The tests verify that invalid parameters are correctly handled and that appropriate exceptions are raised.

## Error Handling, Validation, and Edge Cases

- **Error Handling**: The tests cover edge cases such as invalid tool parameters and failed executions. The `execute_analysis_tool` function is tested to ensure it raises an exception for invalid parameters.
- **Validation**: The tests validate that the final response and analysis summary are generated correctly, even after retries and recovery.

## Contribution to Overall Agentic AI Workflow

The `AgentGraph` class and the tests in `test_agent_graph.py` are integral to the Agentic AI workflow. They ensure that the analysis process is robust, capable of handling various scenarios, and can recover from failures. This contributes to the reliability and effectiveness of the InsightFlow AI system.

## Code Snippets

```python
import pandas as pd

from app.agents.graph import create_agent_graph
import json
import app.agents.graph as graph_module

# Test Case 1: Execution of Analysis
def test_agent_graph_executes_analysis():
    df = pd.DataFrame({
        "product": ["Laptop", "Mobile", "Laptop", "Tablet"],
        "sales": [100, 200, 150, 50],
        "quantity": [2, 4, 3, 1],
    })

    dataset_profile = {
        "row_count": 4,
        "column_count": 3,
        "columns": {
            "product": {
                "dtype": "object",
                "unique_values": 3,
                "missing_values": 0,
            },
            "sales": {
                "dtype": "float64",
                "unique_values": 4,
                "missing_values": 0,
            },
            "quantity": {
                "dtype": "int64",
                "unique_values": 4,
                "missing_values": 0,
            },
        },
    }

    graph = create_agent_graph()

    initial_state = {
        "question": "Which product generates the highest total sales?",
        "dataset_profile": dataset_profile,
        "dataset": df,
    }

    result = graph.invoke(initial_state)

    assert "final_response" in result
    assert isinstance(result["final_response"], str)
    assert len(result["final_response"]) > 0

    print("\nFINAL INSIGHTFLOW AI RESPONSE")
    print(result["final_response"])

    assert "plan" in result
    assert "analysis_results" in result

    assert len(result["analysis_results"]) > 0
    assert all(result["analysis_results"][0]["status"] == "success")

# Test Case 2: Handling Invalid Tool Parameters
def test_agent_graph_invalid_tool_parameters():
    df = pd.DataFrame({
        "product": ["Laptop", "Mobile", "Laptop", "Tablet"],
        "sales": [100, 200, 150, 50],
        "quantity": [2, 4, 3, 1],
    })

    dataset_profile = {
        "row_count": 4,
        "column_count": 3,
        "columns": {
            "product": {
                "dtype": "object",
                "unique_values": 3,
                "missing_values": 0,
            },
            "sales": {
                "dtype": "float64",
                "unique_values": 4,
                "missing_values": 0,
            },
            "quantity": {
                "dtype": "int64",
                "unique_values": 4,
                "missing_values": 0,
            },
        },
    }

    initial_state = {
        "question": "Calculate average sales of a non-existent column",
        "dataset_profile": dataset_profile,
        "dataset": df,
    }

    graph = create_agent_graph()

    with pytest.raises(ValueError):
        graph.invoke(initial_state)

# Test Case 3: Retrying Once After Failure
def test_agent_graph_retry_once():
    df = pd.DataFrame({
        "sales": [100, 200, 150, 50],
    })

    dataset_profile = {
        "row_count": 4,
        "column_count": 1,
        "columns": {
            "sales": {
                "dtype": "float64",
                "unique_values": 4,
                "missing_values": 0,
            },
        },
    }

    initial_state = {
        "question": "Calculate average sales",
        "dataset_profile": dataset_profile,
        "dataset": df,
    }

    # Monkeypatch the necessary modules
    with mock.patch("app.agents.graph.execute_analysis_tool") as mock_execute_tool:
        mock_execute_tool.side_effect = [ValueError("Simulated initial failure"), {"sales": 125, "count": 4}]

        graph = create_agent_graph()
        result = graph.invoke(initial_state)

        assert result["retry_count"] == 1
        assert result["analysis_summary"]["successful"] == 1
        assert result["analysis_summary"]["failed"] == 0

# Test Case 4: Recovering After Replanning
def test_agent_graph_recover_after_replanning():
    df = pd.DataFrame({
        "sales": [100, 200, 150, 50],
    })

    dataset_profile = {
        "row_count": 4,
        "column_count": 1,
        "columns": {
            "sales": {
                "dtype": "float64",
                "unique_values": 4,
                "missing_values": 0,
            },
        },
    }

    initial_state = {
        "question": "Calculate average sales",
        "dataset_profile": dataset_profile,
        "dataset": df,
    }

    # Monkeypatch the necessary modules
    with mock.patch("app.agents.graph.execute_analysis_tool") as mock_execute_tool:
        mock_execute_tool.side_effect = [ValueError("Simulated initial failure"), {"sales": 125, "count": 4}]

        graph = create_agent_graph()
        result = graph.invoke(initial_state)

        assert result["retry_count"] == 1
        assert result["analysis_summary"]["successful"] == 1
        assert result["analysis_summary"]["failed"] == 0
```

This documentation provides a comprehensive understanding of the `test_agent_graph.py` module, including its purpose, structure, and the tests that ensure its reliability and robustness. The code snippets included further illustrate the functionality and behavior of the tests.

