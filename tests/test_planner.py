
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
        

