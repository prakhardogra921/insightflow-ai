# InsightFlow AI – Agentic AI Data Analyst

**An Agentic AI application that analyzes datasets using natural-language instructions, local large language models, deterministic Python analytics, and automated visualizations.**

InsightFlow AI is a locally running AI-powered data analyst. It allows users to upload CSV or Excel datasets, ask questions in natural language, and receive analytical findings supported by Python-based calculations and automatically generated visualizations.

The project explores how agentic workflows can combine Large Language Models (LLMs), analytical tools, and workflow orchestration to build a practical AI data-analysis assistant.

---

## 1. Key Features

### Natural-language data analysis
- Upload CSV and Excel datasets.
- Ask questions about the uploaded data using natural language.
- Use an LLM-powered investigation planner to determine which analytical operations are required.
- Execute the selected analytical tools against the dataset.
- Generate evidence-based responses using the actual analytical results.

### Dataset profiling
- Identify dataset dimensions (rows and columns).
- Inspect column names and data types.
- Calculate unique-value counts.
- Identify missing values.
- Preview uploaded data.

### Analytical capabilities

| Analysis | Description |
|---|---|
| Category breakdown | Aggregate numerical values by category |
| Top categories | Identify the highest-performing categories |
| Statistical summary | Calculate count, mean, median, standard deviation, minimum, maximum, and quartiles |
| Correlation analysis | Calculate correlations between numerical variables |
| Outlier detection | Identify potential outliers using the Interquartile Range (IQR) method |
| Period comparison | Compare numerical totals across two date ranges |

### Automatic visualizations
InsightFlow AI generates visualizations based on the analytical tools executed by the agent.

- Bar charts for category breakdowns and top categories.
- Correlation heatmaps.
- Period-comparison charts.
- Statistical summary charts and key metrics.
- Scatter plots highlighting detected outliers.

The application also includes a manual visualization section supporting bar, line, scatter, and pie charts.

### Agentic workflow
- Investigation planning using a local LLM.
- Workflow orchestration using LangGraph.
- Controlled execution of registered analytical tools.
- Execution-status tracking.
- Failure detection and replanning.
- Response generation based on analytical evidence.

---

## 2. Architecture

InsightFlow AI follows a planner–executor–response-generator architecture.

### High-level workflow

1. **Dataset ingestion:** The user uploads a CSV or Excel file.
2. **Dataset profiling:** The application examines the dataset and creates a profile.
3. **User query:** The user submits a natural-language analytical question.
4. **Investigation planning:** The local LLM determines the analytical operations required.
5. **Tool execution:** The application executes approved analytical functions using Python and Pandas.
6. **Failure handling:** The workflow checks execution results and can replan when an operation fails.
7. **Response generation:** The LLM creates a response grounded in the actual analytical results.
8. **Visualization:** The application displays relevant charts and metrics.

### Architecture components

| Component | Responsibility |
|---|---|
| Streamlit UI | Dataset upload, questions, results, and visualizations |
| Investigation Planner | Converts natural-language questions into analytical plans |
| LangGraph | Orchestrates the agent workflow |
| Tool Executor | Executes registered analytical functions |
| Analytics Modules | Perform deterministic statistical and data-analysis operations |
| Response Generator | Produces explanations based on execution results |
| Ollama | Runs the local language model |

### Workflow nodes

The LangGraph workflow includes:

- **Planner:** Creates an analytical investigation plan.
- **Executor:** Runs the selected analytical tools.
- **Failure Checker:** Evaluates execution outcomes.
- **Replanner:** Revises the plan when recovery is appropriate.
- **Response Generator:** Produces the final analytical response.

---

## 3. Technology Stack

| Technology | Usage |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| LangGraph | Agent workflow orchestration |
| Ollama | Local LLM inference |
| Qwen 2.5 7B | Local language model |
| Pandas | Dataset processing and analytics |
| Plotly | Interactive visualizations |
| Pytest | Automated testing |

The project is designed to run locally without requiring a paid LLM API.

---

## 4. Project Structure

```text
insightflow-ai/
│
├── app/
│   ├── agents/
│   │   ├── graph.py
│   │   ├── planner.py
│   │   ├── state.py
│   │   ├── tool_executor.py
│   │   └── response_generator.py
│   │
│   ├── analytics/
│   │   ├── analysis.py
│   │   └── statistics.py
│   │
│   └── ui/
│       └── streamlit_app.py
│
├── tests/
│   ├── test_agent_graph.py
│   ├── test_planner.py
│   ├── test_llm_client.py
│   └── ...
│
├── requirements.txt
├── README.md
└── .gitignore
```

*The structure above highlights the main application modules. Additional files and tests may be present in the repository.*

---

## 5. Installation and Setup

### Prerequisites

- Python 3.11
- Ollama
- Git
- A locally available Ollama-compatible language model

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/insightflow-ai.git
cd insightflow-ai
```

### Step 2: Create a virtual environment

Windows:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Step 4: Install and start Ollama

Install Ollama from:

https://ollama.com/

Download the Qwen 2.5 7B model:

```powershell
ollama pull qwen2.5:7b
```

Start the Ollama service in a separate terminal:

```powershell
ollama serve
```

If the Ollama service is already running, you do not need to start another instance.

### Step 5: Run the application

From the project root:

```powershell
streamlit run app/ui/streamlit_app.py
```

Streamlit will provide a local browser address for accessing the application.

---

## 6. Using InsightFlow AI

1. Launch the Streamlit application.
2. Upload a CSV or Excel dataset.
3. Review the dataset preview and profiling information.
4. Enter a question about the uploaded dataset.
5. Select **Analyze Dataset**.
6. Review the analytical response and automatically generated visualizations.
7. Inspect the execution details to see which analytical tools were executed.

### Example questions

**Category analysis**
- Which product generates the highest total sales?
- Show the top five products by revenue.
- Which category contributes the most to total sales?

**Statistical analysis**
- Provide a statistical summary of sales.
- What is the average and median sales value?
- Identify potential outliers in sales.

**Correlation analysis**
- What is the correlation between sales and quantity?
- Identify relationships between numerical variables.

**Period comparison**
- Compare sales between two date ranges.
- How much did revenue change between the current and previous period?

The exact questions that can be answered depend on the columns and data available in the uploaded dataset.

---

## 7. Analytical Methods

### Correlation analysis

Uses Pandas correlation calculations to measure relationships between numerical variables.

### Outlier detection

Uses the Interquartile Range (IQR) method:

- Calculate the first quartile (Q1).
- Calculate the third quartile (Q3).
- Calculate the interquartile range: IQR = Q3 − Q1.
- Identify values below Q1 − 1.5 × IQR or above Q3 + 1.5 × IQR.

### Statistical summary

Calculates descriptive statistics including:
- Count
- Mean
- Median
- Standard deviation
- Minimum and maximum
- First and third quartiles

### Period comparison

Calculates:
- Current-period total
- Previous-period total
- Absolute change
- Percentage change

---

## 8. Testing

The project uses Pytest for automated testing.

Activate the virtual environment and run:

```powershell
python -m pytest tests/ -v
```

This runs the project test suite.

Some LLM integration tests require the Ollama service to be running and the configured model to be available locally.

---

## 9. Design Principles

InsightFlow AI follows several important design principles:

**LLM for reasoning, Python for calculations**

The LLM is responsible for interpreting user questions and planning investigations. Numerical calculations are performed using deterministic Python analytical functions rather than relying on the LLM to calculate results.

**Controlled tool execution**

The agent can execute only explicitly registered analytical tools. This provides a controlled boundary between LLM-generated plans and actual Python execution.

**Evidence-based responses**

The response generator uses the results returned by analytical tools. It is instructed not to invent numerical findings.

**Local-first architecture**

The application uses Ollama for local model inference, reducing dependence on external paid LLM APIs.

---

## 10. Current Scope and Limitations

InsightFlow AI is a learning and portfolio project demonstrating agentic data-analysis concepts.

Current scope includes:
- Local CSV and Excel dataset analysis.
- A single uploaded dataset per analysis session.
- Registered analytical tools.
- Local LLM-based planning and response generation.
- Automated and manual visualizations.

The application is not currently intended as a production enterprise analytics platform.

Potential future enhancements include:
- Additional analytical tools.
- More advanced data-cleaning capabilities.
- Improved chart selection and interpretation.
- MCP-based tool integrations.
- Enhanced dataset handling and larger-scale execution.
- Additional deployment options.

---

## 11. Project Objective

The objective of InsightFlow AI is to explore practical Agentic AI development by combining local LLM inference, structured tool execution, workflow orchestration, and traditional data analytics.

Rather than relying on an LLM to perform calculations directly, the project demonstrates how an AI agent can plan an investigation, invoke deterministic analytical functions, evaluate execution outcomes, and communicate findings through natural language and visualizations.

**Built as a hands-on exploration of Agentic AI, LangGraph, local LLMs, and AI-powered data analytics.**