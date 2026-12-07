
import json

from app.agents.llm_client import OllamaClient


class InvestigationPlanner:
    def __init__(self, llm_client=None):
        self.llm = llm_client or OllamaClient()

    def create_plan(self, question: str, dataset_profile: dict) -> str:
        available_tools = {
            "breakdown_by_category": {
                "description": "Calculate total values grouped by a category.",
                "parameters": ["category_column", "value_column"],
            },
            "top_categories": {
                "description": "Find the highest-value categories.",
                "parameters": ["category_column", "value_column", "top_n"],
            },
            "statistical_summary": {
                "description": "Calculate count, mean, median, standard deviation, minimum and maximum.",
                "parameters": ["column"],
            },
            "detect_outliers": {
                "description": "Identify outliers in a numeric column using the IQR method.",
                "parameters": ["column"],
            },
            "correlation_analysis": {
                "description": "Calculate correlations between numeric columns.",
                "parameters": ["columns"],
            },
            "compare_periods": {
                "description": "Compare values across two date ranges.",
                "parameters": [
                    "date_column",
                    "value_column",
                    "current_start",
                    "current_end",
                    "previous_start",
                    "previous_end",
                ],
            },
        }

        system_prompt = """
You are the investigation planner for an AI data analyst.

Your job is to convert the user's analytical question into
a sequence of executable investigation steps.

IMPORTANT RULES:

1. Select tools only from the supplied tool catalogue.
2. Never invent column names. Use only columns in the dataset profile.
3. DATE HANDLING IS STRICT:
   - Never invent dates, months, years, or date ranges.
   - Never assume the current date or dataset's time period.
   - Only use compare_periods when the user explicitly provides
     both date ranges.
   - If the user asks a relative question such as "previous month"
     without specifying the actual date ranges, do not select
     compare_periods.
   - Instead, select another useful analysis tool, such as
     breakdown_by_category, if appropriate.
   - If no meaningful analysis can be performed without clarification,
     explain the missing information in the investigation objective.
4. Use only parameters supported by the selected tool.
5. Prefer simple, relevant investigations over unnecessary steps.
6. Return valid JSON only. Do not include Markdown or explanations outside JSON.

Return this structure:

{
  "objective": "string",
  "investigation_steps": [
    {
      "priority": 1,
      "analysis": "Why this analysis is needed",
      "tool": "approved_tool_name",
      "parameters": {},
      "expected_output": "What the tool should return"
    }
  ]
}
"""

        prompt = f"""
USER QUESTION:
{question}

DATASET PROFILE:
{json.dumps(dataset_profile, default=str)}

AVAILABLE TOOLS:
{json.dumps(available_tools, indent=2)}

Create an investigation plan.
Return valid JSON only.
"""

        return self.llm.generate(
            prompt=prompt,
            system_prompt=system_prompt,
        )
