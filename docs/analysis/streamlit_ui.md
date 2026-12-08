# User Interface and Data Analysis in InsightFlow AI

## Overview

The `app/ui/streamlit_app.py` file contains the core user interface (UI) of the InsightFlow AI application. This module leverages Streamlit to create a dynamic and interactive web application for uploading, analyzing, and visualizing datasets. The file also handles the interaction between the user and the backend processing, providing a seamless user experience.

## Purpose and Responsibilities

The primary purpose of this module is to provide a user-friendly interface for uploading datasets, performing initial dataset profiling, visualizing data, and asking natural language questions to the AI for more in-depth analysis. The module ensures that the entire workflow is handled smoothly, from file upload to result display, including error handling and edge case management.

## Key Components

### 1. Page Configuration and Initialization

The module starts by setting up the Streamlit page configuration:

```python
st.set_page_config(
    page_title="InsightFlow AI",
    page_icon="????",
    layout="wide"
)
```

### 2. Loading the Agent Graph

The `load_agent_graph` function is used to initialize the agent graph, which is essential for processing user queries:

```python
@st.cache_resource
def load_agent_graph():
    return create_agent_graph()
```

### 3. Dataset Upload and Validation

The user can upload a dataset in CSV, XLS, or XLSX formats using the `file_uploader` widget:

```python
uploaded_file = st.file_uploader(
    "Upload your dataset",
    type=["csv", "xlsx", "xls"]
)
```

Upon uploading, the file is read and processed:

```python
if uploaded_file is not None:
    try:
        file_content = uploaded_file.getvalue()
        
        if uploaded_file.name.lower().endswith(".csv"):
            dataset = pd.read_csv(io.BytesIO(file_content))
        else:
            dataset = pd.read_excel(io.BytesIO(file_content))

        st.success("Dataset uploaded successfully!")
        
        # Further processing and visualization
    except Exception as e:
        st.error(f"Unable to read the uploaded dataset: {e}")
```

### 4. Dataset Overview and Preview

The module provides an overview of the dataset, including the number of rows and columns, missing values, and unique values for each column:

```python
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
```

Additionally, a preview of the dataset is displayed:

```python
st.subheader("Dataset Preview")
st.dataframe(dataset.head(10), use_container_width=True)
```

### 5. Data Visualization

Users can select various types of charts for visualizing numerical data:

```python
st.subheader("Data Visualization")

numeric_columns = dataset.select_dtypes(include=["number"]).columns.tolist()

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
```

### 6. Question Input and Analysis

Users can ask questions in natural language, and the AI processes the question to generate insights:

```python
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
        except Exception as e:
            st.error(f"Analysis failed: {e}")
```

### 7. Execution Details and Metadata

For debugging and traceability, the module logs the execution details and metadata:

```python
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
```

### 8. Error Handling

The module includes comprehensive error handling to ensure smooth user experience and prevent crashes:

```python
try:
    # Main processing logic
except Exception as e:
    st.error(f"Unable to read the uploaded dataset: {e}")
```

## Conclusion

The `app/ui/streamlit_app.py` module provides a comprehensive and user-friendly interface for uploading and analyzing datasets. It handles various aspects of the data processing pipeline, including dataset validation, visualization, and AI-driven analysis, while ensuring robust error handling and detailed execution tracking. This setup enhances the overall user experience and enables effective data exploration and analysis. 

---

This detailed documentation covers the key components and functionalities of the user interface, providing insights into how the application handles data processing and analysis tasks. If further customization or optimization is required, refer to the provided code snippets and comments.

