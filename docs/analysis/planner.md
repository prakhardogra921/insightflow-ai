# Documentation for `InsightFlow AI` - Planner Module

## Overview

The `planner.py` module is a critical component of the `InsightFlow AI` system, responsible for translating user queries into a structured sequence of data analysis steps. This document provides a detailed analysis of the module's implementation, including its purpose, key components, execution flow, and interactions with other modules.

## Purpose and Responsibilities

The primary responsibility of the `InvestigationPlanner` class is to generate an investigation plan based on the user's question and the dataset metadata. The plan is structured as a JSON object that outlines a sequence of data analysis steps, each defined by a specific tool and its parameters.

## Key Classes and Functions

### Class: `InvestigationPlanner`

```python
import json

from app.agents.llm_client import OllamaClient

class InvestigationPlanner:
    def __init__(self, llm_client=None):
        self.llm = llm_client or OllamaClient()

    def create_plan(self, question: str, dataset_profile: dict) -> str:
        # Method implementation
```

- **`__init__(self, llm_client=None)`**: The constructor initializes the planner with an `OllamaClient` instance. If no client is provided, it defaults to an instance of `OllamaClient`.
- **`create_plan(self, question: str, dataset_profile: dict) -> str`**: This method generates an investigation plan based on the provided user question and dataset profile. It returns the plan as a JSON string.

## Execution Flow

1. **Initialization**: The `InvestigationPlanner` is instantiated, either with a custom `OllamaClient` or a default one.
2. **Tool Catalogue Initialization**: A dictionary of available tools is defined, each with a description and parameters.
3. **System Prompt Setup**: A system prompt is configured, providing guidelines for the LLM on how to generate the investigation plan.
4. **Prompt Construction**: The user's question, dataset profile, and available tools are combined into a single prompt.
5. **LLM Interaction**: The `llm.generate` method is called with the constructed prompt and system prompt.
6. **Plan Generation**: The LLM generates a JSON plan based on the provided inputs.
7. **Return Plan**: The generated JSON plan is returned as a string.

### Detailed Steps

```python
# Tool Catalogue Definition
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

# System Prompt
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

# Prompt Construction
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

# Plan Generation
return self.llm.generate(
    prompt=prompt,
    system_prompt=system_prompt,
)
```

### Explanation of Key Components

- **`available_tools`**: A dictionary defining the available tools, their descriptions, and required parameters.
- **`system_prompt`**: A structured prompt providing guidelines to the LLM on how to generate the investigation plan.
- **`prompt`**: A combined prompt that includes the user's question, dataset profile, and available tools.

## Error Handling and Validation

- **Date Handling**: The planner enforces strict date handling rules, ensuring that date ranges are only used when explicitly provided by the user.
- **Tool Selection**: The planner selects tools based on the available catalogue, ensuring that only valid tools are used.
- **Parameter Validation**: The planner ensures that only valid parameters are used for each selected tool.

## Dependencies and Interactions

- **Interaction with `OllamaClient`**: The `InvestigationPlanner` relies on the `OllamaClient` for generating the investigation plan.
- **Dataset Metadata**: The planner uses the dataset profile to ensure that only valid column names are used.

## Design Decisions

- **Tool Catalogue**: The tool catalogue ensures that the planner uses only approved tools, reducing the risk of errors and ensuring consistency.
- **JSON Structure**: The JSON structure for the investigation plan provides a clear and structured format, making it easier to parse and execute.

## Contribution to the Overall Workflow

The `InvestigationPlanner` is a crucial component of the overall workflow, transforming user questions into actionable analysis steps. It ensures that the generated plans are both valid and relevant, leveraging the LLM to provide intelligent and context-aware responses.

## Conclusion

The `InvestigationPlanner` module plays a vital role in the `InsightFlow AI` system by translating user queries into structured analysis plans. Its design and implementation ensure that the generated plans are valid, relevant, and consistent with the available dataset metadata and tool catalogue.

