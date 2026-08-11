##Bluestock Mutual Fund Data Engineering & Analytics:

#Project Overview:

The "Bluestock Mutual Fund Data Engineering & Analytics" project is an end-to-end data engineering and analytics solution designed to collect, process, analyze, and visualize Indian mutual fund data.

The project combines:

- Data ingestion
- ETL processing
- Data validation
- Exploratory Data Analysis (EDA)
- Mutual fund performance analysis
- Risk analysis
- Portfolio analytics
- Recommendation analysis
- Power BI dashboard development
- Automated pipeline execution
- Documentation and reporting

The project uses Python-based data processing and analytics along with a database layer and Power BI dashboard to transform raw mutual fund data into meaningful investment insights.



##Project Objectives

The main objectives of this project are:

1. Collect and ingest mutual fund datasets.
2. Fetch live/latest NAV data using the mutual fund API.
3. Perform data cleaning and transformation.
4. Validate mutual fund scheme information and AMFI codes.
5. Store processed data in a structured database.
6. Perform Exploratory Data Analysis (EDA).
7. Analyze mutual fund performance and risk.
8. Calculate important investment metrics.
9. Generate visualizations and analytical outputs.
10. Build an interactive Power BI dashboard.
11. Create a recommendation/scoring framework for mutual funds.
12. Automate the complete workflow using a master Python pipeline.

#Project Architecture:

The project follows an end-to-end data engineering workflow:

```text
                    ┌─────────────────────┐
                    |   Raw Data Sources  │
                    │                     │
                    │ • CSV Datasets      │
                    │ • Mutual Fund API   │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Data Ingestion    │
                    │      & ETL          │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │ Data Cleaning &     │
                    │ Transformation      │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   SQLite Database   │
                    │                     │
                    │ bluestock_mf.db     │
                    └──────────┬──────────┘
                               │
                ┌──────────────┴──────────────┐
                ▼                             ▼
       ┌─────────────────┐          ┌──────────────────┐
       │ EDA & Analytics │          │ Performance &    │
       │                 │          │ Risk Analysis    │
       └────────┬────────┘          └────────┬─────────┘
                │                            │
                └──────────────┬─────────────┘
                               ▼
                    ┌─────────────────────┐
                    │ Analytical Outputs  │
                    │                     │
                    │ CSV + PNG + Reports │
                    └──────────┬──────────┘
                               │
                               ▼
                    ┌─────────────────────┐
                    │   Power BI          │
                    │   Dashboard         │
                    └─────────────────────┘


#Project Structure:

mutual_fund_data_engineering/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── bluestock_mf.db
│
├── docs/
│   ├── Final_Report_Dhareddy_Mukesh_Reddy.pdf
│   └── Bluestock_MF_PPT_Dhareddy_Mukesh_Reddy.pptx
│
├── notebooks/
│   ├── EDA_Analysis.ipynb
│   ├── Performance_Analytics.ipynb
│   └── Advance_Analytics.ipynb
│
├── outputs/
│   ├── age_distribution.png
│   ├── alpha_beta.csv
│   ├── aum_growth.png
│   ├── benchmark_comparison_chart.png
│   ├── category_heatmap.png
│   ├── folio_growth.png
│   ├── fund_scorecard.csv
│   ├── gender_distribution.png
│   ├── nav_correlation_matrix.png
│   ├── nav_trend.png
│   ├── rolling_sharpe_chart.png
│   ├── sector_allocation.png
│   ├── sip_boxplot_age.png
│   ├── sip_trend.png
│   ├── state_distribution.png
│   ├── t30_b30_distribution.png
│   ├── tracking_error.csv
│   ├── var_cvar_report.csv
│   └── live NAV CSV files
│
├── scripts/
│   ├── day1_assignment.py
│   ├── day2_assignment.py
│   ├── recommender.py
│   └── run_pipeline.py
│
├── bluestock_mf_dashboard.pbix/
│   └── Power BI dashboard files and screenshots
│
├── README.md
└── requirements.txt

#Data Sources:
The project uses multiple sources of mutual fund information.
1. CSV Datasets
The project contains multiple CSV datasets related to:
Mutual fund schemes
Fund master information
Investor information
NAV data
Portfolio information
Fund categories
Performance information
These datasets are used as the primary input for ETL and analytics.

2. Mutual Fund API
Latest NAV information is fetched from the Mutual Fund API.
Example API endpoint:
https://api.mfapi.in/mf/125497
The project also retrieves NAV information for selected mutual fund schemes using their AMFI scheme codes.
Selected scheme codes include:
119551
120503
118632
119092
120841
125497
The retrieved API data is processed and saved as CSV output for further analysis.

# ETL Pipeline :
The project implements an ETL workflow consisting of:
Extract → Transform → Load
Extract
Data is extracted from:
CSV files
Mutual Fund API
The API data contains historical/latest NAV information for selected mutual fund schemes.

Transform:
The transformation process includes:
Data type validation
Missing-value handling
Date conversion
Data cleaning
Duplicate checking
Column standardization
NAV processing
Data validation
Calculation of analytical metrics

Load:
Processed data is stored in:
database/bluestock_mf.db
Additional analytical outputs are saved in:
outputs/
These outputs include CSV files and visualization images.

#Database:
The project uses SQLite as the database layer.
Database file:
database/bluestock_mf.db
The database provides structured storage for processed mutual fund data and supports downstream analytics.

# Exploratory Data Analysis:
EDA is performed to understand:
Fund distribution
Investor demographics
Mutual fund categories
NAV trends
AUM growth
Folio growth
SIP trends
State-wise distribution
Gender distribution
Fund characteristics
The EDA notebooks are located in:
notebooks/EDA_Analysis.ipynb

#Performance Analytics:
The project performs several mutual fund performance and risk analyses.
Performance Metrics
The analysis includes:
NAV trend analysis
Benchmark comparison
AUM growth
Folio growth
Alpha
Beta
Sharpe Ratio
Rolling Sharpe Ratio
Tracking Error
Risk Analysis.

#Risk-related analysis includes:
Value at Risk (VaR)
Conditional Value at Risk (CVaR)
Tracking Error
Alpha
Beta
Rolling Sharpe Ratio
The generated reports are stored in:
outputs/
Examples:
outputs/alpha_beta.csv
outputs/tracking_error.csv
outputs/var_cvar_report.csv

#Visualizations:
The project generates several visualizations.
Examples include:
age_distribution.png
aum_growth.png
benchmark_comparison_chart.png
category_heatmap.png
folio_growth.png
gender_distribution.png
nav_correlation_matrix.png
nav_trend.png
rolling_sharpe_chart.png
sector_allocation.png
sip_boxplot_age.png
sip_trend.png
state_distribution.png
t30_b30_distribution.png
These visualizations are used for EDA, performance analysis, and dashboard development.

# Mutual Fund Recommendation System:
The project includes a recommendation module:
scripts/recommender.py
The recommendation system uses analytical metrics to generate a fund scorecard.
Output:
outputs/fund_scorecard.csv
The scorecard can be used to compare mutual funds based on their performance and risk characteristics.

# Power BI Dashboard:
A Power BI dashboard was developed to provide an interactive view of the mutual fund analysis.
Dashboard project:
bluestock_mf_dashboard.pbix
The dashboard includes analytical views based on:
Fund performance
NAV trends
Investor information
Fund categories
Risk metrics
Performance metrics
Portfolio-related information
Dashboard screenshots are available inside the dashboard output directory.

#Technologies Used :
Programming
Python
Python Libraries
The project uses Python libraries including:
Pandas
NumPy
Matplotlib
Seaborn
Plotly
Requests
SciPy
SQLAlchemy
Database
SQLite
Analytics
Jupyter Notebook
Python
Statistical analysis
Visualization
Power BI
Matplotlib
Seaborn
Plotly
Development Tools
Visual Studio Code
Git
GitHub
Python Virtual Environment

#Installation & Setup:
1. Clone the Repository
Clone the project from GitHub:
git clone <https://github.com/MUKESHREDDYDHAREDDY/mutal_fund_data_engineering.git>
Move into the project directory:
cd mutual_fund_data_engineering

2. Create a Virtual Environment
Windows:
python -m venv venv
Activate the environment:
venv\Scripts\activate
For macOS/Linux:
source venv/bin/activate

3. Install Dependencies
Install the required Python packages:
pip install -r requirements.txt

#How to Run the Project:
The project contains a master execution script:
scripts/run_pipeline.py
Run the complete pipeline using:
python scripts/run_pipeline.py
The master pipeline executes the required project scripts in sequence.

Expected successful output:
PIPELINE COMPLETED SUCCESSFULLY
The pipeline executes:
day1_assignment.py
day2_assignment.py
recommender.py

#Pipeline Validation:
The pipeline was tested successfully.
Example execution summary:
Execution Summary:
day1_assignment.py: SUCCESS
day2_assignment.py: SUCCESS
recommender.py: SUCCESS
This confirms that the master execution script successfully executes the project workflow.

#Running the Notebooks:
Jupyter notebooks are available in:
notebooks/
The main notebooks are:
EDA Analysis
notebooks/EDA_Analysis.ipynb
Used for exploratory data analysis and visualization.

Performance Analytics:
notebooks/Performance_Analytics.ipynb
Used for mutual fund performance and risk analysis.

Advanced Analytics:
notebooks/Advance_Analytics.ipynb
Used for advanced analytical calculations and insights.

To start Jupyter:
jupyter notebook
Open the required notebook and execute the cells sequentially.

# How to Open the Dashboard:
The Power BI dashboard file is located in:
bluestock_mf_dashboard.pbix/
Open the .pbix file using:
Microsoft Power BI Desktop
After opening the dashboard:
Refresh the data if required.
Check that the data sources are available.
Navigate through the dashboard pages.
Use the filters and visualizations to explore the mutual fund analysis.

# Output Files:
The outputs/ directory contains generated analytical results.
Important outputs include:
Output	Purpose
fund_scorecard.csv	Mutual fund scoring/recommendation
alpha_beta.csv	Alpha and Beta analysis
tracking_error.csv	Tracking error analysis
var_cvar_report.csv	VaR and CVaR risk analysis
nav_trend.png	NAV trend visualization
nav_correlation_matrix.png	NAV correlation analysis
rolling_sharpe_chart.png	Rolling Sharpe analysis
benchmark_comparison_chart.png	Benchmark comparison
aum_growth.png	AUM growth analysis
folio_growth.png	Folio growth analysis
sector_allocation.png	Sector allocation visualization
category_heatmap.png	Category-level analysis

# Project Documentation:
The final project report is available at:
docs/Final_Report_Dhareddy_Mukesh_Reddy.pdf
The report covers:
Executive Summary
Data Sources
ETL Design
EDA Findings
Performance Analysis
Dashboard
Limitations
Recommendations

# Project Presentation:
The project presentation is available at:
docs/Bluestock_MF_PPT_Dhareddy_Mukesh_Reddy.pptx
The presentation covers:
Project Title
Problem Statement & Objectives
Data Sources
Architecture
EDA Highlights
Performance Analysis
Dashboard
Key Findings
Recommendations
Conclusion

#Data Quality & Validation:
The project includes data validation steps to improve data quality.
Validation includes:
Data type checks
Missing value checks
Duplicate checks
AMFI code validation
NAV validation
Date validation
API response validation
The objective is to ensure that the processed data is suitable for analytics and visualization.

#Automation:
The project uses:
scripts/run_pipeline.py
as the master execution script.
Instead of running every script manually, the complete workflow can be executed using:
python scripts/run_pipeline.py
This improves:
Reproducibility
Automation
Maintainability
Execution consistency

# Key Findings:
The project provides insights into:
Mutual fund NAV movements
Fund performance
Investor behavior
AUM growth
Folio growth
SIP trends
Risk-return characteristics
Benchmark performance
Fund category behavior
Portfolio characteristics
The detailed findings are documented in the final project report.

# Limitations:
The project has several limitations:
Mutual fund performance is based on historical data and does not guarantee future performance.
API availability may affect live NAV data ingestion.
Some datasets may contain incomplete or inconsistent records.
Risk metrics depend on the available historical data.
The recommendation system should not be treated as financial advice.
Power BI Desktop may require local data-source access to refresh the dashboard.
The analysis is intended for educational and analytical purposes.

# Recommendations:
Based on the analytical workflow, the project can be further improved by:
Automating daily NAV ingestion.
Adding more mutual fund schemes.
Adding additional benchmark indices.
Implementing scheduled ETL execution.
Deploying the dashboard to Power BI Service.
Adding real-time monitoring.
Improving recommendation algorithms.
Adding machine-learning-based forecasting.
Adding portfolio optimization.
Adding automated data-quality alerts.

#Future Enhancements:
Possible future improvements include:
1. Automated Data Pipeline
Schedule the ETL pipeline to run automatically.
2. Cloud Deployment
Deploy the pipeline and database using cloud infrastructure.
3. Real-Time NAV Updates
Automatically retrieve the latest NAV information.
4. Machine Learning
Develop predictive models for:
NAV forecasting
Fund classification
Risk prediction
Investor segmentation
5. Advanced Recommendation Engine
Improve the recommendation system using:
Risk-adjusted returns
Investor risk profiles
Historical performance
Portfolio diversification
6. Power BI Service
Publish the dashboard to Power BI Service for online access.

# Code Quality:
The project follows a modular Python structure.
The main scripts are:
scripts/day1_assignment.py
scripts/day2_assignment.py
scripts/recommender.py
scripts/run_pipeline.py

The master pipeline provides a single entry point for executing the workflow.

# Git & Version Control
The project is maintained using Git and GitHub.
Final commit message:
Final: Complete Bluestock MF Capstone
Final release tag:
v1.0
The final repository was pushed to GitHub and the working tree was verified as clean.

# Version:
Version: 1.0
Status: Final

# Author:
Dhareddy Mukesh Reddy
B.Tech – Computer Science and Engineering

#Disclaimer:
This project is developed for educational, analytical, and portfolio purposes.
The mutual fund analysis and recommendation outputs should not be considered professional financial advice or a guarantee of future investment returns.
Investors should conduct their own research and consult qualified financial professionals before making investment decisions.
 
 #Conclusion:
The Bluestock Mutual Fund Data Engineering & Analytics project demonstrates an end-to-end workflow covering data ingestion, ETL, database storage, exploratory analysis, performance and risk analytics, recommendation generation, visualization, Power BI dashboard development, and automated pipeline execution.
The project provides a reproducible framework for transforming raw mutual fund data into meaningful analytical insights.

# Repository Version:
v1.0 — Final: Complete Bluestock MF Capstone

```text
git clone <https://github.com/MUKESHREDDYDHAREDDY/mutal_fund_data_engineering.git>





