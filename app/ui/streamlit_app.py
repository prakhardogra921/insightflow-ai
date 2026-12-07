import io
import sys
from pathlib import Path
import plotly.express as px
import pandas as pd
import streamlit as st

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

from app.agents.graph import create_agent_graph
st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="📊",
    layout="wide"
)


@st.cache_resource
def load_agent_graph():
    return create_agent_graph()


def create_dataset_profile(dataset):
    return {
        "row_count": len(dataset),
        "column_count": len(dataset.columns),
        "columns": {
            column: {
                "dtype": str(dataset[column].dtype),
                "unique_values": int(dataset[column].nunique()),
                "missing_values": int(dataset[column].isnull().sum()),
            }
            for column in dataset.columns
        },
    }


st.title("📊 InsightFlow AI")
st.subheader("Your AI-powered Data Analyst")

st.write(
    "Upload a dataset, explore its structure, "
    "and ask questions in natural language."
)

uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx", "xls"]
)

if uploaded_file is not None:

    try:
        file_content = uploaded_file.getvalue()

        if uploaded_file.name.lower().endswith(".csv"):
            dataset = pd.read_csv(io.BytesIO(file_content))
        else:
            dataset = pd.read_excel(io.BytesIO(file_content))

        st.success("Dataset uploaded successfully!")

        st.subheader("Dataset Preview")
        st.dataframe(dataset.head(10), use_container_width=True)

        st.subheader("Dataset Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Rows", dataset.shape[0])

        with col2:
            st.metric("Columns", dataset.shape[1])

        with col3:
            st.metric(
                "Missing Values",
                int(dataset.isnull().sum().sum())
            )

        st.subheader("Column Information")

        column_info = pd.DataFrame({
            "Column": dataset.columns,
            "Data Type": dataset.dtypes.astype(str).values,
            "Missing Values": dataset.isnull().sum().values,
            "Unique Values": dataset.nunique().values
        })

        st.dataframe(column_info, use_container_width=True)

        st.divider()

        st.subheader("📈 Data Visualization")

        numeric_columns = dataset.select_dtypes(
            include=["number"]
        ).columns.tolist()

        if not numeric_columns:
            st.info("No numerical columns are available for visualization.")

        else:
            chart_type = st.selectbox(
                "Select Chart Type",
                ["Bar Chart", "Line Chart", "Scatter Plot", "Pie Chart"]
            )

            chart_col1, chart_col2 = st.columns(2)

            with chart_col1:
                x_column = st.selectbox(
                    "Select X-axis / Category",
                    dataset.columns.tolist()
                )

            with chart_col2:
                y_column = st.selectbox(
                    "Select Y-axis / Numerical Value",
                    numeric_columns
                )

            if chart_type == "Bar Chart":
                fig = px.bar(
                    dataset,
                    x=x_column,
                    y=y_column,
                    title=f"{y_column} by {x_column}"
                )

            elif chart_type == "Line Chart":
                fig = px.line(
                    dataset,
                    x=x_column,
                    y=y_column,
                    title=f"{y_column} Trend"
                )

            elif chart_type == "Scatter Plot":
                fig = px.scatter(
                    dataset,
                    x=x_column,
                    y=y_column,
                    title=f"{y_column} vs {x_column}"
                )

            else:
                fig = px.pie(
                    dataset,
                    names=x_column,
                    values=y_column,
                    title=f"{y_column} Distribution by {x_column}"
                )

            st.plotly_chart(fig, use_container_width=True)

        st.divider()

        st.subheader("Ask InsightFlow AI")

        question = st.text_area(
            "What would you like to know about this dataset?",
            placeholder="Example: Which product generates the highest total sales?"
        )

        if st.button("Analyze Dataset", type="primary"):

            if not question.strip():
                st.warning("Please enter a question first.")

            else:
                try:
                    with st.spinner(
                        "InsightFlow AI is investigating your dataset..."
                    ):

                        dataset_profile = create_dataset_profile(dataset)

                        graph = load_agent_graph()

                        initial_state = {
                            "question": question.strip(),
                            "dataset_profile": dataset_profile,
                            "dataset": dataset,
                        }

                        result = graph.invoke(initial_state)

                    st.success("Analysis completed!")

                    st.subheader("AI Analysis")

                    st.markdown(result.get(
                        "final_response",
                        "No response was generated."
                    ))
                    
                    # Automatic visualizations based on executed analysis tools

                    analysis_results = result.get("analysis_results", [])
                    charts_rendered = 0

                    for item in analysis_results:

                        if item.get("status") != "success":
                            continue

                        tool = item.get("tool")
                        data = item.get("result")

                        if not data:
                            continue

                        st.subheader(f"Visualization: {tool.replace('_', ' ').title()}")

                        # 1. Category breakdown and top categories
                        if tool in ["breakdown_by_category", "top_categories"]:

                            chart_df = pd.DataFrame(data)

                            if "total" in chart_df.columns and len(chart_df.columns) >= 2:
                                category_column = next(
                                    column for column in chart_df.columns
                                    if column != "total"
                                )

                                fig = px.bar(
                                    chart_df,
                                    x=category_column,
                                    y="total",
                                    title="Category-wise Analysis",
                                    labels={"total": "Total", category_column: "Category"},
                                )

                                st.plotly_chart(fig, use_container_width=True)
                                charts_rendered += 1

                        # 2. Correlation analysis
                        elif tool == "correlation_analysis":

                            correlation_df = pd.DataFrame(data)

                            if "column" in correlation_df.columns:
                                correlation_df = correlation_df.set_index("column")

                                fig = px.imshow(
                                    correlation_df,
                                    text_auto=True,
                                    aspect="auto",
                                    color_continuous_scale="RdBu_r",
                                    zmin=-1,
                                    zmax=1,
                                    title="Correlation Heatmap",
                                )

                                st.plotly_chart(fig, use_container_width=True)
                                charts_rendered += 1

                        # 3. Period comparison
                        elif tool == "compare_periods":

                            comparison_df = pd.DataFrame({
                                "Period": ["Previous Period", "Current Period"],
                                "Total": [
                                    data.get("previous_total", 0),
                                    data.get("current_total", 0),
                                ],
                            })

                            fig = px.bar(
                                comparison_df,
                                x="Period",
                                y="Total",
                                title="Period-over-Period Comparison",
                                text_auto=".2s",
                            )

                            st.plotly_chart(fig, use_container_width=True)

                            st.metric(
                                "Percentage Change",
                                (
                                    f"{data['percentage_change']:.2f}%"
                                    if data.get("percentage_change") is not None
                                    else "N/A"
                                ),
                                delta=(
                                    f"{data['absolute_change']:.2f}"
                                    if data.get("absolute_change") is not None
                                    else None
                                ),
                            )

                            charts_rendered += 1

                        # 4. Statistical summary
                        elif tool == "statistical_summary":

                            summary_df = pd.DataFrame({
                                "Statistic": ["Minimum", "Q1", "Median", "Q3", "Maximum"],
                                "Value": [
                                    data["min"],
                                    data["q1"],
                                    data["median"],
                                    data["q3"],
                                    data["max"],
                                ],
                            })

                            fig = px.bar(
                                summary_df,
                                x="Statistic",
                                y="Value",
                                title="Statistical Summary",
                                text_auto=".2s",
                            )

                            st.plotly_chart(fig, use_container_width=True)

                            col1, col2, col3 = st.columns(3)
                            col1.metric("Mean", f"{data['mean']:.2f}")
                            col2.metric("Median", f"{data['median']:.2f}")
                            col3.metric("Standard Deviation", f"{data['std']:.2f}")

                            charts_rendered += 1

                        # 5. Outlier detection
                        elif tool == "detect_outliers":

                            outlier_df = pd.DataFrame(data)

                            if not outlier_df.empty and "index" in outlier_df.columns:
                                column_name = item.get("analysis", {}).get("column")

                                if column_name and column_name in dataset.columns:
                                    values_df = pd.DataFrame({
                                        "index": dataset.index,
                                        "value": pd.to_numeric(
                                            dataset[column_name], errors="coerce"
                                        ),
                                    }).dropna()

                                    values_df["Type"] = values_df["index"].isin(
                                        outlier_df["index"]
                                    ).map({
                                        True: "Outlier",
                                        False: "Normal",
                                    })

                                    fig = px.scatter(
                                        values_df,
                                        x="index",
                                        y="value",
                                        color="Type",
                                        title=f"Outlier Detection: {column_name}",
                                    )

                                    st.plotly_chart(fig, use_container_width=True)
                                    charts_rendered += 1

                                else:
                                    st.info(
                                        "Outliers were detected, but the source column "
                                        "could not be identified for visualization."
                                    )

                            else:
                                st.info("No outliers were detected.")

                    if charts_rendered == 0:
                        st.info("No automatic visualization was generated for this analysis.")

                    """
                    st.subheader("📊 AI-Generated Visualizations")

                    chart_generated = False

                    for item in result.get("analysis_results", []):

                        if (
                            item.get("status") == "success"
                            and item.get("tool") in [
                                "breakdown_by_category",
                                "top_categories"
                            ]
                            and isinstance(item.get("result"), list)
                            and len(item["result"]) > 0
                        ):

                            chart_data = pd.DataFrame(item["result"])

                            if "total" in chart_data.columns:

                                category_columns = [
                                    column
                                    for column in chart_data.columns
                                    if column != "total"
                                ]

                                if category_columns:

                                    category_column = category_columns[0]

                                    fig = px.bar(
                                        chart_data,
                                        x=category_column,
                                        y="total",
                                        title=f"Total by {category_column}",
                                        text="total",
                                        labels={
                                            category_column: category_column,
                                            "total": "Total"
                                        }
                                    )

                                    fig.update_layout(
                                        xaxis_title=category_column,
                                        yaxis_title="Total",
                                        showlegend=False
                                    )

                                    st.plotly_chart(
                                        fig,
                                        use_container_width=True
                                    )

                                    chart_generated = True

                    if not chart_generated:
                        st.info(
                            "No chart-compatible analytical results "
                            "were generated for this investigation."
                        )
                    """
                    with st.expander("View Analysis Execution Details"):

                        st.write("Execution Summary")
                        st.json(result.get("analysis_summary", {}))

                        st.write("Individual Operations")

                        for item in result.get("analysis_results", []):
                            st.write(f"Tool: {item.get('tool')}")
                            st.write(f"Status: {item.get('status')}")
                            st.write("Result:")
                            st.json(item.get("result"))
                            st.divider()

                        st.write("Execution Metadata")
                        st.json(result.get("execution_metadata", {}))

                except Exception as e:
                    st.error(f"Analysis failed: {e}")

    except Exception as e:
        st.error(f"Unable to read the uploaded dataset: {e}")
