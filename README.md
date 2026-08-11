# Bluestock Mutual Fund Data Engineering & Analytics

## Project Overview

This project is a complete data engineering and analytics solution for analyzing Indian mutual fund data.

The project focuses on collecting, cleaning, transforming, analyzing, and visualizing mutual fund information such as:

- Fund details
- NAV history
- Assets Under Management (AUM)
- SIP inflows
- Category-wise inflows
- Folio counts
- Scheme performance
- Investor transactions
- Portfolio holdings
- Benchmark indicators
- Risk and return metrics

The project uses Python-based ETL and analytics workflows, SQL for database operations, and Power BI for interactive dashboard development.

---

## Objectives

The main objectives of this project are:

1. Build a structured mutual fund data pipeline.
2. Load and clean multiple mutual fund datasets.
3. Perform exploratory data analysis (EDA).
4. Analyze mutual fund performance.
5. Calculate risk and return metrics.
6. Compare NAV performance with benchmarks.
7. Analyze SIP and investor transaction trends.
8. Build an interactive Power BI dashboard.
9. Generate analytical reports and recommendations.

---

## Project Architecture

The project follows the following workflow:

Raw CSV Data
      ↓
Data Ingestion
      ↓
Data Cleaning & Transformation
      ↓
Processed Data
      ↓
SQLite Database
      ↓
SQL Analysis
      ↓
Python EDA & Performance Analysis
      ↓
Power BI Dashboard
      ↓
Final Report & Presentation

---

## Project Structure

```text
bluestock_mf_data_engineering/
│
├── data/
│   ├── processed/
│   ├── 01_fund_master.csv
│   ├── 02_nav_history.csv
│   ├── 03_aum_by_fund_house.csv
│   ├── 04_monthly_sip_inflow.csv
│   ├── 05_category_inflows.csv
│   ├── 06_industry_folio_count.csv
│   ├── 07_scheme_performance.csv
│   ├── 08_investor_transactions.csv
│   ├── 09_portfolio_holdings.csv
│   └── 10_benchmark_indicators.csv
│
├── database/
│   ├── bluestock_mf.db
│   ├── queries.sql
│   └── Schema.sql
│
├── notebooks/
│   ├── EDA_Analysis.ipynb
│   ├── Advance_Analytics.ipynb
│   └── Performance_Analysis.ipynb
│
├── scripts/
│   ├── day1_assignment.py
│   ├── day2_assignment.py
│   ├── recommender.py
│   └── run_pipeline.py
│
├── outputs/
│   ├── reports/
│   ├── charts/
│   └── processed_files/
│
├── docs/
│   ├── Final_Report.pdf
│   └── Bluestock_MF_Presentation.pptx
│
├── README.md
└── requirements.txt

## Data Sources

The project uses multiple mutual fund datasets.

1. Fund Master

Contains information about mutual fund schemes such as:

AMFI code
Scheme name
Fund house
Category
Plan
Risk category
2. NAV History

Contains historical Net Asset Value information used for:

Return calculation
Trend analysis
Risk analysis
NAV comparison
3. AUM by Fund House

Used to analyze Assets Under Management across different fund houses.

4. Monthly SIP Inflow

Used to analyze monthly Systematic Investment Plan inflows and identify trends.

5. Category Inflows

Used to compare investment inflows across mutual fund categories.

6. Industry Folio Count

Used to analyze investor folio trends.

7. Scheme Performance

Contains performance-related metrics for individual schemes.

8. Investor Transactions

Used to analyze transaction amount, transaction type, state, age group and other investor characteristics.

9. Portfolio Holdings

Used to understand portfolio composition and investment allocation.

10. Benchmark Indicators

Used to compare mutual fund performance against benchmark indicators.

Technologies Used
Programming
Python
SQL
Python Libraries
Pandas
NumPy
Matplotlib
Seaborn
Plotly
SciPy
SQLAlchemy
Database
SQLite
Visualization
Microsoft Power BI
Development Environment
Visual Studio Code
Jupyter Notebook
Git
GitHub
ETL Pipeline

The ETL pipeline consists of three major stages.

1. Extract

The raw mutual fund datasets are loaded from CSV files using Python and Pandas.

The pipeline reads the datasets and performs initial validation including:

Number of rows
Number of columns
Data types
Missing values
Duplicate records
2. Transform

The transformation stage performs data cleaning and preparation.

Major operations include:

Handling missing values
Removing duplicate records
Converting date columns
Converting numerical columns
Standardizing column names
Validating AMFI codes
Creating calculated fields
Calculating returns
Preparing data for analysis
3. Load

The cleaned datasets are stored in processed files and loaded into the SQLite database.

The database is then used for SQL-based analysis and downstream analytics.

Exploratory Data Analysis

Exploratory Data Analysis was performed to understand the structure and characteristics of the mutual fund datasets.

The analysis includes:

Fund house distribution
Category distribution
AUM analysis
SIP inflow trends
Category-wise inflows
Investor transaction analysis
NAV trends
Performance comparison
Risk-return analysis
Key Dashboard Analysis

The Power BI dashboard provides interactive analysis of mutual fund data.

Dashboard 1 – SIP & Category Analysis

The dashboard contains:

SIP inflow trend
Category inflow heatmap
Top 5 categories by net inflow
Year-wise comparison

The analysis helps identify categories receiving higher investment inflows.

Dashboard 2 – AUM & Fund Performance

The dashboard contains:

Total AUM
SIP inflow
Folios
Number of schemes
AUM by AMC
Industry AUM trend
Fund performance by fund house
Category-wise net inflow

This dashboard provides an overall view of the mutual fund industry.

Dashboard 3 – Risk & Performance

The dashboard includes:

Return versus risk analysis
NAV versus benchmark comparison
Fund performance scorecard
Category filters
Fund house filters
Plan filters

This allows users to compare funds based on performance and risk characteristics.

Dashboard 4 – Investor Transaction Analysis

The dashboard includes:

Transaction amount by state
Transaction type split
Average SIP amount by age group
Monthly transaction volume
State filters
Age-group filters
City-tier filters

This dashboard helps understand investor transaction patterns.

Advanced Analytics

Advanced analytics were performed to evaluate mutual fund performance and risk.

The analysis includes:

Daily returns
Rolling mean
Rolling standard deviation
Rolling Sharpe ratio
Sharpe ratio
Risk categorization
Value at Risk (VaR)
Conditional Value at Risk (CVaR)
Benchmark comparison
Risk Analysis

The Sharpe Ratio was used to evaluate risk-adjusted performance.

Funds were categorized according to their risk characteristics.

The analysis also included historical:

VaR
CVaR

These metrics help understand potential downside risk.

Mutual Fund Recommendation

A recommendation analysis was also implemented using fund-level metrics.

The recommendation considers factors such as:

Risk category
Sharpe ratio
Scheme performance
Fund characteristics

The recommender provides suitable funds based on the selected risk appetite.

SQL Analysis

SQL was used for structured data analysis.

Examples of analysis include:

Fund-wise performance
Fund-house-wise AUM
Category-wise inflows
Transaction analysis
Benchmark comparison
Scheme-level metrics
Aggregation and filtering

The SQLite database provides a centralized storage layer for the project.

Power BI Dashboard

The Power BI dashboard provides interactive visualizations and filters.

Users can filter information based on:

Fund house
Category
Plan
Year
State
Age group
City tier

The dashboard allows users to identify trends and compare mutual fund performance efficiently.

Project Outputs

The major project outputs include:

Final Report

Final_Report.pdf

The report contains:

Executive Summary
Data Sources
ETL Design
EDA Findings
Performance Analysis
Dashboard Analysis
Limitations
Recommendations
Presentation

Bluestock_MF_Presentation.pptx

The presentation summarizes:

Project objective
Data sources
Architecture
EDA findings
Performance metrics
Dashboard analysis
Key findings
Recommendations
Analytical Outputs

The project also generates processed datasets, analytical results and performance reports.

Key Findings

The analysis provides insights into:

Mutual fund category-wise investment patterns.
SIP inflow trends over time.
Fund-house-level AUM distribution.
Investor transaction patterns across states.
Differences in fund performance.
Relationship between risk and return.
Benchmark performance comparison.
Category-wise net inflows.
Investor behavior across age groups.
Mutual fund risk-adjusted performance.
Recommendations

Based on the analysis:

Investors should consider both return and risk before selecting funds.
Risk-adjusted metrics such as Sharpe Ratio should be considered instead of return alone.
Category-wise investment trends can help identify market preferences.
SIP trends can be used to understand long-term investor participation.
Benchmark comparison should be considered when evaluating fund performance.
Investors should select schemes according to their risk appetite and investment objectives.
Dashboard-based analysis can support faster investment research and decision-making.
Limitations

The project has some limitations:

The analysis depends on the quality and completeness of the available datasets.
Historical performance does not guarantee future returns.
Some datasets may contain limited historical periods.
External market factors are not fully incorporated.
The recommendation model is based on available quantitative metrics.
The dashboard should be used as an analytical tool and not as financial advice.
How to Install

Clone the repository:

git clone <>

Navigate to the project directory:

cd bluestock_mf_data_engineering

Create a virtual environment:

python -m venv venv

Activate the virtual environment on Windows:

venv\Scripts\activate

Install the required libraries:

pip install -r requirements.txt
How to Run

Run the master pipeline:

python scripts/run_pipeline.py

The pipeline performs the required data processing and analysis tasks.

Running Jupyter Notebooks

Start Jupyter Notebook:

jupyter notebook

Open the notebooks located inside:

notebooks/

The main notebooks include:

EDA_Analysis.ipynb
Advance_Analytics.ipynb
Performance_Analysis.ipynb
Database

The project uses SQLite for structured data storage.

Database location:

database/bluestock_mf.db

SQL files:

database/queries.sql
database/Schema.sql
Dashboard

The Power BI dashboard was created to provide interactive analysis of the mutual fund datasets.

Dashboard sections include:

Industry Overview
AUM Analysis
SIP Analysis
Fund Performance
Risk & Return
Investor Transactions
Category Analysis
Dashboard Link


Project Deliverables:

The final project deliverables are:

 Data ingestion
 Data cleaning
 ETL pipeline
 Exploratory Data Analysis
 Advanced analytics
 Risk analysis
 Performance analysis
 Power BI dashboard
 Final report
 Presentation
 README documentation

Author:
Dhareddy Mukesh Reddy

Data Analytics / Data Engineering Project

Skills demonstrated:

Python
SQL
Data Cleaning
ETL
Exploratory Data Analysis
Statistical Analysis
Risk Analysis
Power BI
Data Visualization
SQLite
Git & GitHub

Conclusion:

The Bluestock Mutual Fund Data Engineering & Analytics project demonstrates an end-to-end analytical workflow starting from raw mutual fund datasets and progressing through data ingestion, transformation, database storage, exploratory analysis, advanced analytics and business intelligence visualization.

The project provides a structured approach to understanding mutual fund performance, investor behavior, asset allocation and risk-adjusted returns.

The combination of Python, SQL, SQLite and Power BI demonstrates practical skills required for data analytics and data engineering workflows.