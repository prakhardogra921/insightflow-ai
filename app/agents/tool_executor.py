from app.agents.tool_validator import validate_analysis_tool
import pandas as pd

from app.analytics.analysis import (
    compare_periods,
    breakdown_by_category,
    top_categories,
)

from app.analytics.statistics import (
    correlation_analysis,
    detect_outliers,
    statistical_summary,
)


def execute_analysis_tool(
    df: pd.DataFrame,
    tool_name: str,
    parameters: dict,
):
    """
    Execute an approved analytical function against a DataFrame.

    Only explicitly registered tools can be executed.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("Input must be a pandas DataFrame.")

    if not isinstance(parameters, dict):
        raise TypeError("Parameters must be a dictionary.")
        
    validate_analysis_tool(
        df=df,
        tool_name=tool_name,
        parameters=parameters,
    )

    if tool_name == "breakdown_by_category":

        result = breakdown_by_category(
            df,
            parameters["category_column"],
            parameters["value_column"],
        )

    elif tool_name == "top_categories":

        result = top_categories(
            df,
            parameters["category_column"],
            parameters["value_column"],
            parameters.get("top_n", 5),
        )

    elif tool_name == "statistical_summary":

        result = statistical_summary(
            df,
            parameters["column"],
        )

    elif tool_name == "detect_outliers":

        result = detect_outliers(
            df,
            parameters["column"],
        )

    elif tool_name == "correlation_analysis":

        result = correlation_analysis(
            df,
            parameters["columns"],
        )

    elif tool_name == "compare_periods":

        result = compare_periods(
            df,
            parameters["date_column"],
            parameters["value_column"],
            parameters["current_start"],
            parameters["current_end"],
            parameters["previous_start"],
            parameters["previous_end"],
        )

    else:
        raise ValueError(f"Unsupported analysis tool: {tool_name}")

    # Preserve row labels for correlation matrices.
    if tool_name == "correlation_analysis":
        return (
            result
            .rename_axis("column")
            .reset_index()
            .to_dict(orient="records")
        )

    # Convert other Pandas DataFrames into ordinary Python structures.
    if isinstance(result, pd.DataFrame):
        return result.to_dict(orient="records")

    if isinstance(result, dict):
        return result

    raise TypeError("Unexpected analysis result type.")
