
from app.agents.response_generator import ResponseGenerator


def test_response_generator():

    generator = ResponseGenerator()

    analysis_results = [
        {
            "tool": "breakdown_by_category",
            "analysis": "Compare sales by product.",
            "status": "success",
            "result": [
                {"product": "Laptop", "total": 250},
                {"product": "Mobile", "total": 200},
                {"product": "Tablet", "total": 50},
            ],
        }
    ]

    response = generator.generate_response(
        question="Which product generates the highest sales?",
        analysis_results=analysis_results,
    )

    assert isinstance(response, str)
    assert len(response) > 0

    print("\nINSIGHTFLOW AI - FINAL RESPONSE")
    print(response)


def test_response_generator_handles_failed_analysis():

    generator = ResponseGenerator()

    analysis_results = [
        {
            "tool": "compare_periods",
            "analysis": "Compare monthly sales.",
            "status": "failed",
            "result": None,
            "error": "Current date range falls outside the dataset date range.",
        }
    ]

    response = generator.generate_response(
        question="Why did sales decline?",
        analysis_results=analysis_results,
    )

    assert isinstance(response, str)
    assert len(response) > 0

    print("\nFAILED ANALYSIS RESPONSE")
    print(response)
