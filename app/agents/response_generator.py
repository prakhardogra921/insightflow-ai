
import json

from app.agents.llm_client import OllamaClient


class ResponseGenerator:

    def __init__(self, llm_client=None):
        self.llm = llm_client or OllamaClient()

    def generate_response(
        self,
        question: str,
        analysis_results: list,
    ) -> str:


        system_prompt = """
You are the reporting assistant for InsightFlow AI.

Your task is to explain analytical results to the user.

The analysis results may contain successful and failed operations.

IMPORTANT RULES:

1. Use only the results provided to you.
2. Never invent numbers, percentages, trends, or conclusions.
3. Clearly distinguish observed facts from possible explanations.
4. Never present a failed analysis as a successful result.
5. If an analysis failed, explain what failed and why,
   when an error message is available.
6. If all analyses failed, clearly tell the user that
   the question could not be answered.
7. If results are insufficient, identify what additional
   information or analysis is required.
8. Do not claim causation from correlation or descriptive statistics.
9. Do not conceal uncertainty.

Structure your response using:

- Executive summary
- Key findings
- Interpretation
- Failed analyses (if any)
- Limitations and recommended next steps
"""


        prompt = f"""
USER QUESTION:
{question}

ACTUAL ANALYSIS RESULTS:
{json.dumps(analysis_results, indent=2, default=str)}

Explain these results.
"""

        return self.llm.generate(
            prompt=prompt,
            system_prompt=system_prompt,
        )
