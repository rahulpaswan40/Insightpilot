InsightPilot

Interactive Sales Analytics & Intelligent Data Analysis

A Python-based business intelligence application for exploring sales data, monitoring performance, and generating meaningful business insights.

InsightPilot transforms raw sales records into useful business information through an interactive dashboard, analytical functions, and a structured question-based workflow.

Built using Python and modern data analytics libraries, the application demonstrates practical implementation of data processing, visualization, workflow orchestration, and automated testing.

⸻

1. Project Overview

Business datasets often contain valuable information that can be difficult to interpret through raw tables alone.

InsightPilot provides a centralized environment to explore sales performance, track key business metrics, compare product categories, and identify regional trends.

The application uses the Sample Superstore dataset to demonstrate how data analytics techniques can support business performance analysis and decision-making.

2. Key Features

Business Performance Dashboard

* Total revenue and profit tracking.
* Unique order count.
* Profit margin calculation.
* Interactive KPI overview.

Sales Intelligence

* Monthly sales trend analysis.
* Category and sub-category comparisons.
* Regional performance analysis.
* Top-performing product identification.
* Segment-wise sales analysis.
* Discount and profitability analysis.

Data Explorer

* Upload custom CSV datasets.
* Search and filter records.
* Inspect dataset information and data quality.
* Download filtered data.

Analytical Assistant

* Ask questions about uploaded sales data.
* LangGraph-based analytical workflow.
* Question-based analysis routing.
* Structured business performance summaries.

3. Technology Stack

Category	Technology
Programming Language	Python
Dashboard Framework	Streamlit
Data Processing	Pandas, NumPy
Data Visualization	Plotly
Database	SQLite
Workflow Orchestration	LangGraph
Testing Framework	Pytest
Development Environment	Visual Studio Code

4. Application Architecture

InsightPilot follows a modular architecture that separates the application interface, data processing, analytical operations, database utilities, and visualization components.

Project Structure

insightpilot/
│
├── app.py
├── requirements.txt
├── README.md
│
├── data/
│   └── superstore.csv
│
├── src/
│   ├── agent.py
│   ├── analysis.py
│   ├── data_loader.py
│   ├── database.py
│   ├── sql_tools.py
│   └── visualization.py
│
└── tests/
    ├── test_analysis.py
    └── test_sql.py

Core Modules

Module	Description
app.py	Main Streamlit application and dashboard interface
data_loader.py	CSV loading and column standardization
analysis.py	KPI calculations and sales analysis
database.py	SQLite database creation and data storage
sql_tools.py	Controlled SQL query execution
agent.py	LangGraph-based analytical workflow
visualization.py	Interactive charts using Plotly
test_analysis.py	Tests for analytical functions
test_sql.py	Tests for SQL utilities

5. Analytical Workflow

The analytical assistant follows a structured workflow:

User Question → Question Understanding → Data Analysis → Result Generation → Business Response

LangGraph is used to organize the workflow, while predefined Pandas functions perform the underlying calculations.

6. Getting Started

Prerequisites

* Python 3.10 or later
* pip package manager
* Git
* Visual Studio Code (recommended)

Installation

Step 1: Clone the repository

git clone YOUR_REPOSITORY_URL
cd insightpilot

Step 2: Create a virtual environment

python -m venv .venv

Step 3: Activate the environment

For Windows:

.venv\Scripts\activate

Step 4: Install dependencies

pip install -r requirements.txt

Step 5: Run the application

python -m streamlit run app.py

Open the local URL displayed in the terminal to access the application.

7. Testing & Validation

The project includes automated tests using Pytest to validate core analytical functions and SQL utilities.

Run the test suite:

python -m pytest -v

Latest Test Results

11 tests passed successfully.

The test suite covers:

* KPI calculations.
* Monthly sales trends.
* Category-wise analysis.
* Regional performance.
* Product ranking.
* SQL SELECT query execution.
* Rejection of unsafe SQL statements.

8. Development Approach

The project was developed using a modular approach with emphasis on:

* Reusable analytical functions.
* Separation of application components.
* Data validation and error handling.
* Interactive data visualization.
* Automated testing.
* Basic SQL query restrictions.

9. Current Implementation Status

The following components have been implemented:

* Interactive Streamlit dashboard.
* CSV upload and data exploration.
* KPI calculations and sales analysis.
* Interactive Plotly visualizations.
* LangGraph-based question analysis workflow.
* SQLite database utilities.
* Automated test suite.

Implementation note: The analytical assistant currently uses predefined question-based routing and Pandas functions. External LLM API integration has not yet been implemented.

The SQL utility provides basic query restrictions and requires additional security hardening before production use with untrusted queries.

10. Future Enhancements

* Integrate an LLM API for flexible natural-language analytics.
* Expand analytical capabilities.
* Add sales forecasting and predictive analysis.
* Strengthen SQL validation and database security.
* Support additional datasets.
* Deploy the application to a cloud platform.
* Add application monitoring and performance improvements.

11. Project Screenshots

Screenshots of the dashboard, sales visualizations, and analytical assistant will be added here.

12. Author

Rahul Paswan

Project: InsightPilot

Focus Areas:

* Python Development
* Data Analytics
* Business Intelligence
* Dashboard Development
* Workflow Orchestration

⸻

InsightPilot — Turning Business Data into Meaningful Insights.

<<<<<<< HEAD
Built with Python, Streamlit, Pandas, Plotly, and LangGraph.
=======
Built with Python, Streamlit, Pandas, Plotly, and LangGraph

## Live Demo

[Open InsightPilot Dashboard](https://insightpilot-dashboard-rahul.streamlit.app)

## Project Screenshots

### Dashboard Overview

![InsightPilot Dashboard](screenshots/overview.png)

