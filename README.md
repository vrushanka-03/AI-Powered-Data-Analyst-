# AI-Powered Data Analyst

An interactive data analysis application that enables users to upload CSV datasets, explore data, generate insights, visualize information, and interact with datasets using natural language.

## Overview

The AI-Powered Data Analyst is designed to simplify data analysis by combining Python-based data processing with Large Language Model (LLM) integration.

Users can upload multiple CSV files, explore their datasets, generate statistical summaries, create interactive visualizations, and identify potential anomalies through a single web interface.

## Key Features

- **Multiple CSV Uploads:** Upload and switch between multiple CSV datasets.
- **Data Validation:** Check uploaded datasets for missing values, duplicate records, and invalid data.
- **Dataset Exploration:** Preview records, column information, and statistical summaries.
- **Natural Language Interaction:** Ask questions about uploaded datasets.
- **AI-Powered Insights:** Generate data-driven explanations and business insights using an LLM.
- **Interactive Visualizations:** Generate Bar, Line, Pie, and Scatter charts.
- **Anomaly Detection:** Identify potentially unusual numerical observations using Z-score analysis.
- **Business Analysis:** Identify top-performing categories and numerical metrics.
- **Code Generation Assistance:** Request example Pandas and SQL queries.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Web application interface |
| Pandas | Data processing and analysis |
| NumPy | Numerical operations and anomaly detection |
| Plotly | Interactive data visualizations |
| OpenAI API | LLM integration |

## Project Structure

```text
AI-Powered-Data-Analyst/
│
├── app.py
├── analyzer.py
├── ai_engine.py
├── requirements.txt
├── sample_sales.csv
├── netflix.csv
├── README.md
└── .gitignore
```

## System Architecture

```mermaid
flowchart TD
    A[User] --> B[Streamlit Web Interface]
    B --> C[CSV File Upload]
    C --> D[Pandas Data Processing]
    D --> E[Data Validation]
    E --> F[Analysis Engine]
    F --> G[Statistical Analysis]
    F --> H[Anomaly Detection]
    F --> I[Interactive Visualizations]
    B --> J[AI Engine]
    J --> K[OpenAI API]
    K --> L[Natural Language Response]
    G --> M[Dashboard Results]
    H --> M
    I --> M
    L --> M
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd AI-Powered-Data-Analyst
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the OpenAI API key

Create a `.env` file in the root directory:

```text
OPENAI_API_KEY=your_api_key
```

For Streamlit Community Cloud, configure the API key through the application's Secrets settings.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local application at:

```text
http://localhost:8501
```

## Sample Questions

Users can explore their datasets by asking questions such as:

- Which region generated the highest sales?
- Show the monthly sales trends.
- Which products are performing best?
- Who are the top five customers?
- Detect anomalies in the dataset.
- Generate SQL queries for the analysis.
- Provide a statistical summary of the dataset.

## Anomaly Detection

The application uses statistical Z-score analysis to identify potentially unusual numerical observations.

An observation is flagged when its absolute Z-score exceeds 2.

This provides a basic statistical approach to identifying unusual values in numerical columns.

## Assumptions and Implementation Notes

- Input datasets are expected in CSV format.
- Multiple CSV files can be uploaded and selected individually.
- Statistical analysis and anomaly detection are performed using Python libraries.
- LLM-powered responses require a configured OpenAI API key and sufficient API credits.
- Generated SQL and Pandas code are provided as assistance and are not automatically executed.
- Anomaly detection identifies statistical outliers and does not necessarily indicate incorrect data.

## Future Enhancements

- Cross-dataset analysis and relationship discovery.
- Automated report generation.
- Advanced anomaly detection techniques.
- Predictive analytics and forecasting.
- SQL execution and query optimization.
- Data quality monitoring.
- Improved AI-powered analytical workflows.

## Project Information

**Project:** AI-Powered Data Analyst

**Developed using:** Python, Streamlit, Pandas, NumPy, Plotly and OpenAI API.

**Repository:** YOUR_GITHUB_REPOSITORY_URL

---

*This project was developed as part of the Software Engineer Intern assignment for Digital Back Office Ltd.*