
import pandas as pd

from app.agents.graph import create_agent_graph

import json
import app.agents.graph as graph_module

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

    successful_results = [
        item for item in result["analysis_results"]
        if item["status"] == "success"
    ]

    assert len(successful_results) > 0

    print("\nINSIGHTFLOW AI - EXECUTION RESULTS")

    for item in result["analysis_results"]:
        print("\nTool:", item["tool"])
        print("Status:", item["status"])
        print("Result:", item["result"])
        
    assert "analysis_summary" in result
    assert result["analysis_summary"]["total"] > 0

    assert (
        result["analysis_summary"]["successful"]
        + result["analysis_summary"]["failed"]
        == result["analysis_summary"]["total"]
    )


def test_agent_graph_handles_invalid_tool_parameters():

    df = pd.DataFrame({
        "product": ["Laptop", "Mobile"],
        "sales": [100, 200],
        "quantity": [2, 4],
    })

    dataset_profile = {
        "row_count": 2,
        "column_count": 3,
        "columns": {
            "product": {"dtype": "object"},
            "sales": {"dtype": "float64"},
            "quantity": {"dtype": "int64"},
        },
    }

    graph = create_agent_graph()

    # Deliberately provide an invalid column.
    initial_state = {
        "question": "Calculate the average revenue.",
        "dataset_profile": dataset_profile,
        "dataset": df,
    }

    # We test the executor directly through a controlled
    # graph input in the next step. For now, verify that
    # invalid parameters are rejected by the executor.
    from app.agents.tool_executor import execute_analysis_tool

    import pytest

    with pytest.raises(ValueError, match="Invalid dataset column"):
        execute_analysis_tool(
            df,
            "statistical_summary",
            {"column": "revenue"},
        )
        

def test_agent_graph_retries_once_after_failure(monkeypatch):

    df = pd.DataFrame({
        "product": ["Laptop", "Mobile"],
        "sales": [100, 200],
    })

    dataset_profile = {
        "row_count": 2,
        "column_count": 2,
        "columns": {
            "product": {"dtype": "object"},
            "sales": {"dtype": "int64"},
        },
    }

    first_plan = {
        "investigation_steps": [
            {
                "tool": "statistical_summary",
                "analysis": "First attempt",
                "parameters": {"column": "sales"},
            }
        ]
    }

    second_plan = {
        "investigation_steps": [
            {
                "tool": "statistical_summary",
                "analysis": "Revised attempt",
                "parameters": {"column": "sales"},
            }
        ]
    }

    class FakePlanner:

        def __init__(self):
            self.calls = 0

        def create_plan(self, question, dataset_profile):
            self.calls += 1

            if self.calls == 1:
                return json.dumps(first_plan)

            return json.dumps(second_plan)

    class FakeResponseGenerator:

        def generate_response(self, question, analysis_results):
            return "Analysis completed with execution errors."

    fake_planner = FakePlanner()

    monkeypatch.setattr(
        graph_module,
        "InvestigationPlanner",
        lambda: fake_planner,
    )

    monkeypatch.setattr(
        graph_module,
        "ResponseGenerator",
        FakeResponseGenerator,
    )

    execution_calls = {"count": 0}

    def failing_executor(df, tool_name, parameters):
        execution_calls["count"] += 1
        raise ValueError("Simulated analytical failure")

    monkeypatch.setattr(
        graph_module,
        "execute_analysis_tool",
        failing_executor,
    )

    graph = graph_module.create_agent_graph()

    initial_state = {
        "question": "Calculate total sales by product.",
        "dataset_profile": dataset_profile,
        "dataset": df,
        "retry_count": 0,
    }

    result = graph.invoke(initial_state)

    # Planner should run initially and once more during replanning.
    assert fake_planner.calls == 2

    # Executor should run twice: initial attempt + one retry.
    assert execution_calls["count"] == 2

    # Retry counter should never exceed one.
    assert result["retry_count"] == 1
    assert result["planning_attempts"] == 2
    assert result["execution_attempts"] == 2
    assert result["replanning_occurred"] is True
    assert result["recovery_succeeded"] is False
    assert result["execution_status"] == "failed"
    trace = result["execution_trace"]

    event_names = [
        item["event"] for item in trace
    ]

    assert "replanning_started" in event_names
    assert "tool_execution_failed" in event_names
    assert event_names[-1] == "investigation_completed"
    # Final response should still be generated.
    assert result["final_response"]

    # Second attempt also failed, so the summary should reflect it.
    assert result["analysis_summary"]["failed"] == 1

    print("\nRETRY MECHANISM TEST")
    print("Planner calls:", fake_planner.calls)
    print("Execution calls:", execution_calls["count"])
    print("Retry count:", result["retry_count"])
    print("Final response:", result["final_response"])

def test_agent_graph_recovers_after_replanning(monkeypatch):

    df = pd.DataFrame({
        "product": ["Laptop", "Mobile"],
        "sales": [100, 200],
    })

    dataset_profile = {
        "row_count": 2,
        "column_count": 2,
        "columns": {
            "product": {"dtype": "object"},
            "sales": {"dtype": "int64"},
        },
    }

    first_plan = {
        "investigation_steps": [
            {
                "tool": "statistical_summary",
                "analysis": "Initial attempt",
                "parameters": {"column": "sales"},
            }
        ]
    }

    revised_plan = {
        "investigation_steps": [
            {
                "tool": "statistical_summary",
                "analysis": "Revised attempt",
                "parameters": {"column": "sales"},
            }
        ]
    }

    class FakePlanner:

        def __init__(self):
            self.calls = 0

        def create_plan(self, question, dataset_profile):
            self.calls += 1

            if self.calls == 1:
                return json.dumps(first_plan)

            return json.dumps(revised_plan)

    class FakeResponseGenerator:

        def generate_response(self, question, analysis_results):
            return "Successfully recovered and completed the analysis."

    fake_planner = FakePlanner()

    monkeypatch.setattr(
        graph_module,
        "InvestigationPlanner",
        lambda: fake_planner,
    )

    monkeypatch.setattr(
        graph_module,
        "ResponseGenerator",
        FakeResponseGenerator,
    )

    execution_calls = {"count": 0}

    def recovering_executor(df, tool_name, parameters):

        execution_calls["count"] += 1

        if execution_calls["count"] == 1:
            raise ValueError("Simulated initial failure")

        return {
            "column": "sales",
            "mean": 150,
            "count": 2,
        }

    monkeypatch.setattr(
        graph_module,
        "execute_analysis_tool",
        recovering_executor,
    )

    graph = graph_module.create_agent_graph()

    initial_state = {
        "question": "Calculate average sales.",
        "dataset_profile": dataset_profile,
        "dataset": df,
        "retry_count": 0,
    }

    result = graph.invoke(initial_state)

    # Planner runs initially and once during replanning.
    assert fake_planner.calls == 2

    # First execution fails; second succeeds.
    assert execution_calls["count"] == 2

    # Exactly one retry was performed.
    assert result["retry_count"] == 1
    assert result["planning_attempts"] == 2
    assert result["execution_attempts"] == 2
    assert result["replanning_occurred"] is True
    assert result["recovery_succeeded"] is True
    assert result["execution_status"] == "success"
    # Verify execution trace
    trace = result["execution_trace"]

    event_names = [
        item["event"] for item in trace
    ]

    assert "planning_started" in event_names
    assert "plan_generated" in event_names
    assert "execution_started" in event_names
    assert "tool_execution_failed" in event_names
    assert "replanning_started" in event_names
    assert "revised_plan_generated" in event_names
    assert "tool_execution_succeeded" in event_names
    assert "investigation_completed" in event_names

    # Completion must be the final event.
    assert event_names[-1] == "investigation_completed"

    print("\nINSIGHTFLOW AI EXECUTION TRACE")

    for event in trace:
        print(
            event["event"],
            "|",
            event["status"],
            "|",
            event["details"],
        )
    # Final execution must be successful.
    assert result["analysis_summary"]["successful"] == 1
    assert result["analysis_summary"]["failed"] == 0

    assert result["analysis_results"][0]["status"] == "success"

    # Final response must be generated.
    assert "Successfully recovered" in result["final_response"]

    print("\nSUCCESSFUL RECOVERY TEST")
    print("Planner calls:", fake_planner.calls)
    print("Execution calls:", execution_calls["count"])
    print("Retry count:", result["retry_count"])
    print("Analysis summary:", result["analysis_summary"])
    print("Final response:", result["final_response"])
