
import pandas as pd


TOOL_PARAMETERS = {
    "breakdown_by_category": {
        "required": {"category_column", "value_column"},
        "optional": set(),
    },
    "top_categories": {
        "required": {"category_column", "value_column"},
        "optional": {"top_n"},
    },
    "statistical_summary": {
        "required": {"column"},
        "optional": set(),
    },
    "detect_outliers": {
        "required": {"column"},
        "optional": set(),
    },
    "correlation_analysis": {
        "required": {"columns"},
        "optional": set(),
    },
    "compare_periods": {
        "required": {
            "date_column",
            "value_column",
            "current_start",
            "current_end",
            "previous_start",
            "previous_end",
        },
        "optional": set(),
    },
}


def validate_analysis_tool(
    df: pd.DataFrame,
    tool_name: str,
    parameters: dict,
):
    if not isinstance(df, pd.DataFrame):
        raise TypeError("Dataset must be a pandas DataFrame.")

    if tool_name not in TOOL_PARAMETERS:
        raise ValueError(f"Unsupported tool: {tool_name}")

    if not isinstance(parameters, dict):
        raise TypeError("Parameters must be a dictionary.")

    schema = TOOL_PARAMETERS[tool_name]

    required = schema["required"]
    optional = schema["optional"]

    supplied = set(parameters.keys())

    missing = required - supplied
    unexpected = supplied - required - optional

    if missing:
        raise ValueError(f"Missing parameters: {missing}")

    if unexpected:
        raise ValueError(f"Unexpected parameters: {unexpected}")

    for key in ("column", "category_column", "value_column", "date_column"):
        if key in parameters:
            column = parameters[key]

            if not isinstance(column, str) or column not in df.columns:
                raise ValueError(f"Invalid dataset column: {column}")

    if tool_name in {
        "statistical_summary",
        "detect_outliers",
        "breakdown_by_category",
        "top_categories",
    }:
        value_column = (
            parameters.get("column")
            or parameters.get("value_column")
        )

        if not pd.api.types.is_numeric_dtype(df[value_column]):
            raise ValueError(
                f"Column '{value_column}' must be numeric."
            )

    if tool_name == "correlation_analysis":
        columns = parameters["columns"]

        if not isinstance(columns, list) or len(columns) < 2:
            raise ValueError(
                "Correlation analysis requires at least two columns."
            )

        for column in columns:
            if column not in df.columns:
                raise ValueError(f"Invalid dataset column: {column}")

            if not pd.api.types.is_numeric_dtype(df[column]):
                raise ValueError(
                    f"Column '{column}' must be numeric."
                )


    if tool_name == "compare_periods":
        date_column = parameters["date_column"]

        if not pd.api.types.is_datetime64_any_dtype(df[date_column]):
            raise ValueError(
                f"Column '{date_column}' must contain datetime values."
            )

        parsed_dates = {}

        for key in (
            "current_start",
            "current_end",
            "previous_start",
            "previous_end",
        ):
            try:
                parsed_dates[key] = pd.to_datetime(
                    parameters[key],
                    errors="raise",
                )
            except (ValueError, TypeError):
                raise ValueError(f"Invalid date parameter: {key}")

        current_start = parsed_dates["current_start"]
        current_end = parsed_dates["current_end"]
        previous_start = parsed_dates["previous_start"]
        previous_end = parsed_dates["previous_end"]

        if current_start > current_end:
            raise ValueError("Invalid current date range.")

        if previous_start > previous_end:
            raise ValueError("Invalid previous date range.")

        dataset_min = df[date_column].min()
        dataset_max = df[date_column].max()

        if pd.isna(dataset_min) or pd.isna(dataset_max):
            raise ValueError("Dataset contains no valid dates.")

        if current_start < dataset_min or current_end > dataset_max:
            raise ValueError(
                "Current date range falls outside the dataset date range."
            )

        if previous_start < dataset_min or previous_end > dataset_max:
            raise ValueError(
                "Previous date range falls outside the dataset date range."
            )


    if tool_name == "top_categories":
        top_n = parameters.get("top_n", 5)

        if not isinstance(top_n, int) or isinstance(top_n, bool) or top_n <= 0:
            raise ValueError("top_n must be a positive integer.")

    return True
