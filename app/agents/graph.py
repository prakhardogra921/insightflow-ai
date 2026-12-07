
import json
from datetime import datetime, timezone
import uuid
from langgraph.graph import StateGraph, START, END

from app.agents.state import AgentState
from app.agents.planner import InvestigationPlanner
from app.agents.tool_executor import execute_analysis_tool
from app.agents.response_generator import ResponseGenerator


def create_agent_graph():

    planner = InvestigationPlanner()
    response_generator = ResponseGenerator()



    def planning_node(state: AgentState):
        execution_id = state.get("execution_id") or str(uuid.uuid4())

        execution_started_at = (
            state.get("execution_started_at")
            or datetime.now(timezone.utc).isoformat()
        )
        trace = state.get("execution_trace", []).copy()

        trace.append({
            "event": "planning_started",
            "details": "Generating initial investigation plan.",
            "status": "in_progress",
        })

        response = planner.create_plan(
            question=state["question"],
            dataset_profile=state["dataset_profile"],
        )

        plan = json.loads(response)

        trace.append({
            "event": "plan_generated",
            "details": (
                f"Generated {len(plan['investigation_steps'])} "
                "investigation step(s)."
            ),
            "status": "success",
        })

        return {
            "plan": plan,
            "planning_attempts": state.get("planning_attempts", 0) + 1,
            "replanning_occurred": state.get("replanning_occurred", False),
            "execution_trace": trace,
            "execution_id": execution_id,
"execution_started_at": execution_started_at,
        }




    def execution_node(state: AgentState):

        df = state["dataset"]
        plan = state["plan"]

        analysis_results = []
        trace = state.get("execution_trace", []).copy()

        trace.append({
            "event": "execution_started",
            "details": (
                f"Executing {len(plan['investigation_steps'])} "
                "analytical operation(s)."
            ),
            "status": "in_progress",
        })

        for step in plan["investigation_steps"]:

            tool_name = step["tool"]
            parameters = step["parameters"]

            try:
                result = execute_analysis_tool(
                    df=df,
                    tool_name=tool_name,
                    parameters=parameters,
                )

                analysis_results.append({
                    "tool": tool_name,
                    "analysis": step["analysis"],
                    "result": result,
                    "status": "success",
                })

                trace.append({
                    "event": "tool_execution_succeeded",
                    "details": f"Tool '{tool_name}' executed successfully.",
                    "status": "success",
                })

            except Exception as exc:

                analysis_results.append({
                    "tool": tool_name,
                    "analysis": step["analysis"],
                    "result": None,
                    "status": "failed",
                    "error": str(exc),
                })

                trace.append({
                    "event": "tool_execution_failed",
                    "details": f"Tool '{tool_name}' failed: {str(exc)}",
                    "status": "failure",
                })

        return {
            "analysis_results": analysis_results,
            "execution_attempts": (
                state.get("execution_attempts", 0)
                + len(plan["investigation_steps"])
            ),
            "execution_trace": trace,
        }


    def response_node(state: AgentState):

        final_response = response_generator.generate_response(
            question=state["question"],
            analysis_results=state["analysis_results"],
        )

        trace = state.get("execution_trace", []).copy()

        trace.append({
            "event": "investigation_completed",
            "details": (
                f"Investigation finished with status: "
                f"{state.get('execution_status', 'unknown')}."
            ),
            "status": state.get("execution_status", "unknown"),
        })
        execution_completed_at = datetime.now(timezone.utc).isoformat()

        analysis_summary = state.get("analysis_summary", {})

        execution_metadata = {
            "execution_id": state.get("execution_id"),
            "started_at": state.get("execution_started_at"),
            "completed_at": execution_completed_at,
            "total_operations": state.get("execution_attempts", 0),
            "successful_operations": analysis_summary.get("successful", 0),
            "failed_operations": analysis_summary.get("failed", 0),
            "planning_attempts": state.get("planning_attempts", 0),
            "execution_attempts": state.get("execution_attempts", 0),
            "retry_count": state.get("retry_count", 0),
            "replanning_occurred": state.get("replanning_occurred", False),
            "recovery_succeeded": state.get("recovery_succeeded", False),
            "execution_status": state.get("execution_status", "unknown"),
        }
        return {
            "final_response": final_response,
            "execution_trace": trace,
            "execution_completed_at": execution_completed_at,
            "execution_metadata": execution_metadata,
        }


    def failure_checker_node(state: AgentState):

        results = state["analysis_results"]

        failed_count = sum(
            1 for item in results
            if item["status"] == "failed"
        )

        successful_count = sum(
            1 for item in results
            if item["status"] == "success"
        )

        retry_count = state.get("retry_count", 0)

        recovery_succeeded = (
            retry_count > 0 and successful_count > 0
        )

        if failed_count == 0:
            execution_status = "success"
        elif successful_count > 0:
            execution_status = "partial_success"
        else:
            execution_status = "failed"

        trace = state.get("execution_trace", []).copy()

        trace.append({
            "event": "execution_evaluated",
            "details": (
                f"{successful_count} successful and "
                f"{failed_count} failed operation(s)."
            ),
            "status": execution_status,
        })

        return {
            "error": (
                f"{failed_count} analysis operation(s) failed."
                if failed_count > 0
                else ""
            ),
            "analysis_summary": {
                "total": len(results),
                "successful": successful_count,
                "failed": failed_count,
            },
            "recovery_succeeded": recovery_succeeded,
            "execution_status": execution_status,
            "execution_trace": trace,
        }




    def replanning_node(state: AgentState):

        trace = state.get("execution_trace", []).copy()

        trace.append({
            "event": "replanning_started",
            "details": "Initial investigation failed. Revising the plan.",
            "status": "in_progress",
        })

        failures = [
            item for item in state["analysis_results"]
            if item["status"] == "failed"
        ]

        failure_details = json.dumps(failures, indent=2)

        previous_plan = json.dumps(
            state["plan"],
            indent=2,
        )

        revised_question = f"""
    Original user question:
    {state["question"]}

    The previous investigation failed completely.

    Previous plan:
    {previous_plan}

    Execution errors:
    {failure_details}

    Create a revised investigation plan.

    IMPORTANT:
    - Avoid repeating the failed approach if possible.
    - Use only the available analytical tools.
    - Use only actual dataset columns.
    - Do not invent dates or parameters.
    - Prefer an alternative analysis that can answer the
      original question.
    """

        response = planner.create_plan(
            question=revised_question,
            dataset_profile=state["dataset_profile"],
        )

        revised_plan = json.loads(response)

        trace.append({
            "event": "revised_plan_generated",
            "details": (
                f"Generated {len(revised_plan['investigation_steps'])} "
                "revised investigation step(s)."
            ),
            "status": "success",
        })

        return {
            "plan": revised_plan,
            "retry_count": state.get("retry_count", 0) + 1,
            "planning_attempts": (
                state.get("planning_attempts", 0) + 1
            ),
            "replanning_occurred": True,
            "execution_trace": trace,
        }

    def route_after_failure_check(state: AgentState):

        summary = state["analysis_summary"]

        if (
            summary["failed"] > 0
            and summary["successful"] == 0
            and state.get("retry_count", 0) < 1
        ):
            return "replanner"

        return "response_generator"
    workflow = StateGraph(AgentState)

    workflow.add_node("planner", planning_node)
    workflow.add_node("executor", execution_node)
    workflow.add_node("failure_checker", failure_checker_node)
    workflow.add_node("response_generator", response_node)
    workflow.add_node("replanner", replanning_node)

    workflow.add_edge(START, "planner")
    workflow.add_edge("planner", "executor")
    workflow.add_edge("executor", "failure_checker")

    workflow.add_conditional_edges(
        "failure_checker",
        route_after_failure_check,
        {
            "replanner": "replanner",
            "response_generator": "response_generator",
        },
    )

    workflow.add_edge("replanner", "executor")
    workflow.add_edge("response_generator", END)

    return workflow.compile()
    """
    workflow.add_conditional_edges(
        "failure_checker",
        route_after_failure_check,
        {
            "replanner": "replanner",
            "response_generator": "response_generator",
        },
    )

    workflow.add_edge("replanner", "executor")
    return workflow.compile()
    """