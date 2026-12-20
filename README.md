<div align="center">

# Enterprise RAG

### Agentic AI-Powered Data Analytics & Business Intelligence Platform

Transform raw datasets into actionable business intelligence through natural language queries, controlled analytical operations and intelligent multi-agent workflows.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Azure OpenAI](https://img.shields.io/badge/Azure-OpenAI-0078D4?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic_AI-10B981?style=for-the-badge)
![Pandas](https://img.shields.io/badge/Pandas-Analytics-150458?style=for-the-badge&logo=pandas)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?style=for-the-badge&logo=streamlit)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75?style=for-the-badge)
![DuckDB](https://img.shields.io/badge/DuckDB-Analytics-FFF000?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-MVP-10B981?style=for-the-badge)

</div>

---

## Project Overview

DataPilot AI is an intelligent business intelligence application that enables users to explore, analyze and visualize datasets through natural language interactions.

The platform combines Azure OpenAI, LangGraph, Pandas, NumPy and interactive analytics to transform complex data into understandable business insights.

Unlike conventional LLM-based analytics applications, DataPilot AI separates AI-driven analytical planning from numerical execution.

The language model determines the analytical operation, while the controlled analytics engine performs calculations using actual dataset values.

This architecture improves numerical reliability and avoids arbitrary AI-generated code execution.

---

## Business Problem

Organizations frequently manage large volumes of business data but face challenges in converting that information into actionable insights.

Common challenges include:

- Manual data analysis and reporting.
- Dependence on technical SQL and Python knowledge.
- Time-consuming statistical calculations.
- Difficulty identifying data quality problems.
- Limited accessibility of business intelligence tools.
- Unreliable numerical answers generated directly by language models.

DataPilot AI addresses these challenges through natural language analytics, automated data profiling, controlled calculations and intelligent report generation.

---

## Key Features

| Feature | Description |
|---------|-------------|
| Dataset Ingestion | Upload and process CSV datasets |
| AI Data Analytics | Ask analytical questions in natural language |
| Agentic Workflow | Four coordinated analytics stages |
| Conditional Routing | Handles supported and unsupported queries |
| Controlled Calculations | Executes predefined analytical operations |
| Data Profiling | Identifies dataset structure and statistics |
| Data Quality | Detects missing values and duplicate records |
| Statistical Analysis | Generates descriptive statistical summaries |
| Correlation Analysis | Visualizes numerical relationships |
| Visualization Studio | Creates interactive charts |
| Business Insights | AI-generated analytical explanations |
| Report Generation | Produces professional intelligence reports |
| Report Export | Supports JSON, Markdown and CSV downloads |
| Sample Dataset | Includes a built-in demonstration dataset |
| Enterprise Dashboard | Modern emerald-and-navy interface |

---

## System Architecture

```mermaid
flowchart TD

    A[User] --> B[Streamlit Dashboard]

    B --> C[CSV Dataset Upload]

    C --> D[Data Processing Engine]

    D --> E[Data Profiling Agent]

    E --> F[AI Query Planning Agent]

    F --> G[Pydantic Validation]

    G --> H{Supported Operation?}

    H -->|Yes| I[Analytics Execution Agent]

    H -->|No| J[Unsupported Query Handler]

    I --> K[Pandas Analytics Engine]

    K --> L[Calculated Results]

    L --> M[Business Insights Agent]

    M --> N[Azure OpenAI]

    N --> O[Business Intelligence Report]

    O --> P[Interactive Dashboard]

    P --> Q[Visualizations]

    P --> R[Analysis History]

    P --> S[Report Export]

    J --> T[User Explanation]
```

---

## Multi-Agent Architecture

### 1. Data Profiling Agent

Responsibilities:

- Analyze dataset structure.
- Identify numerical and categorical columns.
- Calculate descriptive statistics.
- Identify missing values.
- Prepare structured dataset profiles.

Technologies:

- Pandas
- NumPy

### 2. Query Planning Agent

Responsibilities:

- Understand natural language questions.
- Identify relevant dataset columns.
- Select supported analytical operations.
- Generate structured JSON query plans.
- Identify unsupported analytical requests.

Technologies:

- Azure OpenAI
- Prompt Engineering
- Pydantic

### 3. Analytics Execution Agent

Responsibilities:

- Validate analytical operations.
- Execute controlled numerical calculations.
- Perform grouping and aggregation.
- Generate statistical results.
- Prevent arbitrary code execution.

Technologies:

- Python
- Pandas
- NumPy

### 4. Business Insights Agent

Responsibilities:

- Interpret calculated results.
- Answer analytical questions.
- Explain business implications.
- Generate actionable recommendations.
- Identify analytical limitations.

Technologies:

- Azure OpenAI
- Generative AI
- Prompt Engineering

---

## Conditional Agent Routing

DataPilot AI implements conditional workflow routing using LangGraph.

```mermaid
flowchart LR

    A[START] --> B[Data Profiling]

    B --> C[Query Planning]

    C --> D{Supported?}

    D -->|Yes| E[Analytics Execution]

    E --> F[Business Insights]

    F --> G[END]

    D -->|No| H[Unsupported Handler]

    H --> G
```

Supported questions proceed to the analytics execution stage.

Unsupported questions are routed to a dedicated response handler without executing invalid analytical operations.

---

## Supported Analytical Operations

| Operation | Function |
|-----------|----------|
| sum | Total numerical values |
| mean | Average numerical values |
| median | Median numerical value |
| count | Record or non-null value counts |
| min | Minimum numerical value |
| max | Maximum numerical value |
| group_sum | Total values by category |
| group_mean | Average values by category |
| value_counts | Category frequency analysis |
| top_values | Highest numerical values |
| missing_values | Missing data analysis |
| correlation | Numerical correlation matrix |

---

## Technology Stack

| Category | Technologies |
|----------|--------------|
| Programming Language | Python 3.11 |
| Generative AI | Azure OpenAI |
| Agentic AI | LangGraph |
| Agent Orchestration | StateGraph and Conditional Edges |
| Data Processing | Pandas |
| Numerical Computing | NumPy |
| Analytical Database | DuckDB |
| Structured Validation | Pydantic |
| Data Visualization | Plotly |
| Frontend | Streamlit |
| UI Design | HTML, CSS |
| Configuration | Python-Dotenv |
| Dependency Management | UV |
| Version Control | Git, GitHub |
| Development Environment | Visual Studio Code |

---

## Application Modules

### Executive Overview

- Dataset statistics.
- Analytics workflow overview.
- Data quality indicators.
- Application navigation.

### Data Workspace

- CSV dataset upload.
- Built-in synthetic sales dataset.
- Dataset preview.
- Duplicate removal.
- Empty row removal.
- Dataset export.

### AI Analytics Studio

- Natural language analytical questions.
- Structured AI execution plans.
- Live agent progress tracking.
- Calculated numerical results.
- AI-generated business insights.
- Conditional query handling.

### Visualization Studio

Supported visualizations:

- Bar charts
- Line charts
- Pie charts
- Scatter plots
- Histograms

### Data Quality Intelligence

- Missing value detection.
- Duplicate record detection.
- Dataset completeness assessment.
- Column-level quality reports.

### Statistical Intelligence

- Descriptive statistics.
- Correlation heatmaps.
- Numerical distributions.
- Statistical summary exports.

### Reports and Analysis History

- AI-generated dataset intelligence reports.
- Business insights reports.
- JSON analysis exports.
- CSV statistical reports.
- Session-based analysis history.

---

## Example Analytical Questions

| User Question | Analytical Operation |
|---------------|----------------------|
| What is the total revenue? | sum |
| What is the average profit? | mean |
| Which product generates the highest revenue? | group_sum |
| Which region has the highest average profit? | group_mean |
| How many records are available? | count |
| What is the maximum revenue? | max |
| Are there missing values? | missing_values |
| Show numerical correlations. | correlation |

---

## Example AI Query Plan

Question:

Which product generates the highest total revenue?

```json
{
    "supported": true,
    "operation": "group_sum",
    "column": "Revenue",
    "group_by": "Product",
    "limit": 1,
    "chart_type": "bar",
    "explanation": "Calculate total revenue by product and return the highest result."
}
```

The structured plan is validated using Pydantic before being passed to the analytics engine.

The numerical answer is calculated from the dataset rather than generated directly by the LLM.

---

## Application Screenshots

<!-- Add actual application screenshots here.

![Executive Dashboard](assets/dashboard.png)

![Data Workspace](assets/data-workspace.png)

![AI Analytics](assets/ai-analytics.png)

![Visualization Studio](assets/visualization.png)

![Data Quality](assets/data-quality.png)

![Statistical Intelligence](assets/statistics.png)

-->

---

## Project Structure

```text
DataPilot-AI/
|
|-- .streamlit/
|   |-- config.toml
|
|-- data/
|   |-- sample_sales.csv
|
|-- app.py
|-- agents.py
|-- analytics.py
|-- workflow.py
|-- prompts.py
|-- utils.py
|
|-- .env.example
|-- .gitignore
|-- .python-version
|-- pyproject.toml
|-- uv.lock
|-- README.md
```

The application also includes a built-in synthetic dataset fallback when the sample CSV is unavailable.

---

## Installation and Setup

### Prerequisites

- Python 3.11
- UV package manager
- Git
- Azure OpenAI resource
- Compatible Azure OpenAI model deployment
- Internet connection

### Clone the Repository

```bash
git clone https://github.com/saireddy1916/DataPilot-AI.git

cd DataPilot-AI
```

### Install Dependencies

```bash
uv sync
```

### Configure Environment Variables

Create a local environment file.

```powershell
Copy-Item .env.example .env
```

Configure the following variables:

```env
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE.openai.azure.com/
AZURE_OPENAI_API_KEY=YOUR_API_KEY
AZURE_OPENAI_DEPLOYMENT=YOUR_DEPLOYMENT_NAME
```

Never commit actual API credentials to GitHub.

---

## Running the Application

### Test the Analytics Engine

```bash
uv run python analytics.py
```

### Test Azure OpenAI Agents

```bash
uv run python agents.py
```

### Test LangGraph Workflow

```bash
uv run python workflow.py
```

### Launch the Dashboard

```bash
uv run streamlit run app.py --server.port 8507
```

Open:

```text
http://localhost:8507
```

---

## Engineering Highlights

### Controlled Analytical Execution

The application does not execute arbitrary Python or SQL generated by language models.

Instead, it restricts analytical execution to predefined operations.

### Numerical Reliability

The LLM selects the analytical operation, while Pandas performs the calculation using actual dataset values.

This separation reduces the risk of fabricated numerical answers.

### Structured AI Outputs

Pydantic validates:

- Supported operation names.
- Dataset column selections during execution.
- Result limits.
- Chart types.
- Required response fields.

Field validators normalize known null-value responses before validation.

### Agentic Workflow Orchestration

LangGraph coordinates specialized analytics stages through:

- Shared state management.
- Workflow nodes.
- Directed edges.
- Conditional routing.
- Unsupported query handling.

### Local SQL Analytics

DuckDB provides a local analytical SQL capability through a restricted backend demonstration.

External database access is disabled in the implemented DuckDB connection.

---

## Security and Privacy

Implemented safeguards include:

- Environment-based credential management.
- Git exclusion rules for sensitive files.
- Restricted analytical operations.
- Structured AI output validation.
- Explicit user consent before external AI processing.
- Supported file type restrictions.
- File upload size limits.
- No arbitrary AI-generated code execution.
- Prompt instructions to treat dataset content as untrusted data.

Dataset profiles, user questions and calculated results may be transmitted to Azure OpenAI.

Users should avoid uploading confidential or sensitive datasets without authorization.

---

## AI Engineering Concepts Demonstrated

| Engineering Domain | Implementation |
|--------------------|----------------|
| Agentic AI | Specialized analytics agents |
| Multi-Agent Systems | Coordinated analytical stages |
| LangGraph | StateGraph and conditional routing |
| Generative AI | Azure OpenAI integration |
| Prompt Engineering | Role-specific prompts |
| Structured Outputs | JSON and Pydantic |
| Data Analytics | Pandas and NumPy |
| Business Intelligence | Analytical recommendations |
| Statistical Computing | Descriptive and correlation analysis |
| Data Visualization | Interactive Plotly charts |
| AI Security | Controlled operation execution |
| Software Engineering | Modular Python architecture |
| Cloud AI | Azure OpenAI services |
| Version Control | Git and GitHub |

---

## Current Limitations

- Supports CSV datasets.
- Supports predefined analytical operations.
- Complex filtering and multi-step calculations are limited.
- Advanced forecasting is not implemented.
- Machine learning model training is not implemented.
- AI query planning may occasionally select incorrect operations.
- AI-generated business recommendations require human review.
- Reports and history are session-based.
- Authentication is not implemented.
- Azure OpenAI usage may incur charges.
- Production cloud deployment remains a future enhancement.

---

## Future Roadmap

### Phase 1 — Core Analytics

- [x] Dataset processing
- [x] Data profiling
- [x] Controlled analytics engine
- [x] Azure OpenAI integration
- [x] LangGraph orchestration
- [x] Conditional routing
- [x] Interactive visualizations
- [x] Data quality reports
- [x] Statistical analysis
- [x] Business intelligence reports

### Phase 2 — Advanced Agentic Analytics

- [ ] Self-correcting query planning
- [ ] Analytics verification agent
- [ ] Multi-step analytical workflows
- [ ] Advanced SQL query generation
- [ ] Excel and JSON support
- [ ] MCP integration
- [ ] Time-series forecasting
- [ ] Automated anomaly detection
- [ ] Predictive analytics

### Phase 3 — Production Engineering

- [ ] FastAPI backend
- [ ] PostgreSQL integration
- [ ] User authentication
- [ ] Docker containerization
- [ ] Automated testing
- [ ] GitHub Actions CI/CD
- [ ] Azure cloud deployment
- [ ] LLMOps monitoring
- [ ] Persistent report storage

---

## Potential Use Cases

- Retail sales analysis
- Revenue and profitability analysis
- Business performance monitoring
- Financial data exploration
- Customer intelligence
- Operational analytics
- Data quality assessment
- Automated business reporting
- Natural language data exploration

---

## Developer

<div align="center">

### Sai Reddy

**Aspiring Agentic AI Engineer | Generative AI Developer | AI Automation Engineer**

Building intelligent AI applications using Large Language Models, Agentic AI, RAG systems, automation, data analytics and cloud technologies.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python)
![Azure](https://img.shields.io/badge/Azure-0078D4?style=flat-square)
![Agentic AI](https://img.shields.io/badge/Agentic_AI-10B981?style=flat-square)
![Generative AI](https://img.shields.io/badge/Generative_AI-8B5CF6?style=flat-square)
![Data Analytics](https://img.shields.io/badge/Data_Analytics-06B6D4?style=flat-square)

</div>

---

<div align="center">

### DataPilot AI — Turning Data Into Decisions

Built with Python, LangGraph, Azure OpenAI and intelligent analytics.

</div>
