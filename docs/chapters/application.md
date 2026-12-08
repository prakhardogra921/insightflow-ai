# Application Interface and Response Generation

## Introduction

This chapter outlines the user journey from uploading a dataset to receiving the final analytical report and visualizations in the InsightFlow AI application. We will cover the key components and functionalities of the application's user interface (UI) and the `ResponseGenerator` module, which converts the analysis results into a final natural-language report.

## User Journey Overview

The user journey from uploading a dataset to receiving the final analytical report and visualizations involves several steps:

1. **Dataset Upload**: Users can upload datasets in CSV, XLS, or XLSX formats.
2. **Dataset Overview and Validation**: The application provides an overview of the dataset, including the number of rows, columns, and missing values.
3. **Data Visualization**: Users can visualize numerical data using various chart types.
4. **Question Input and Analysis**: Users can ask questions in natural language, and the AI processes the question to generate insights.
5. **Final Report Generation**: The `ResponseGenerator` module converts the analysis results into a final natural-language report, providing insights and recommendations.

## Key Components and Functionalities

### 1. Dataset Upload and Validation

The user can upload a dataset in CSV, XLS, or XLSX formats using the `file_uploader` widget. Upon successful upload, the file is read and processed to provide an overview of the dataset:

```python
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
        
        # Further processing and visualization
    except Exception as e:
        st.error(f"Unable to read the uploaded dataset: {e}")
```

### 2. Dataset Overview and Preview

The application provides an overview of the dataset, including the number of rows and columns, missing values, and unique values for each column:

```markdown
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

A preview of the dataset is also displayed:

```markdown
st.subheader("Dataset Preview")
st.dataframe(dataset.head(10), use_container_width=True)
```

### 3. Data Visualization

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

### 4. Question Input and Analysis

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

### 5. Final Report Generation

The `ResponseGenerator` module converts the analysis results into a final natural-language report:

```python
class ResponseGenerator:
    def __init__(self, llm_client):
        self.llm_client = llm_client

    def generate_report(self, question, analysis_results):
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

        return self.llm_client.generate(prompt=prompt, system_prompt=system_prompt)
```

### 6. Final Report Presentation

The final report is displayed to the user:

```markdown
st.subheader("Final Report")
report = response_generator.generate_report(question, analysis_results)
st.markdown(report)
```

## Error Handling and Validation

The code does not explicitly handle errors, but the `ResponseGenerator` ensures that the LLM does not make unfounded assumptions or conclusions by adhering to the strict rules defined in the `system_prompt`.

## Conclusion

The `ResponseGenerator` module plays a vital role in the InsightFlow AI system by converting raw analysis results into a comprehensible report, providing clear guidance on the findings, limitations, and next steps. This ensures that the user can take appropriate actions based on the insights provided. The application's user interface and `ResponseGenerator` work together to offer a seamless and informative user experience. 

```python
# Example of using the ResponseGenerator with the LLM client
llm_client = OllamaClient()
response_generator = ResponseGenerator(llm_client)
report = response_generator.generate_report(question, analysis_results)
st.markdown(report)
```

This concludes the user journey and technical details of the InsightFlow AI application. For further customization or advanced features, refer to the documentation and codebase.

