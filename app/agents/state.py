
from typing import TypedDict, Any
import pandas as pd


class AgentState(TypedDict, total=False):
    question: str
    dataset_profile: dict[str, Any]
    dataset: pd.DataFrame

    plan: dict[str, Any]
    analysis_results: list[dict[str, Any]]
    analysis_summary: dict[str, Any]

    final_response: str
    error: str
    retry_count: int

    # Execution observability
    planning_attempts: int
    execution_attempts: int
    replanning_occurred: bool
    recovery_succeeded: bool
    execution_status: str
    execution_trace: list[dict[str, Any]]
    execution_id: str
    execution_started_at: str
    execution_completed_at: str
    execution_metadata: dict[str, Any]