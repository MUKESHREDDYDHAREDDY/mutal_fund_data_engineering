import pandas as pd
import os
import requests

#GET the project folder:
project_path = os.path.dirname(os.path.dirname(__file__))

#create the correct path to the csv:
fund_master_path = os.path.join(project_path, "data", "01_fund_master.csv")

# Read the csv file:
fund_master = pd.read_csv(fund_master_path)

print("Dataset Shape:")
print(fund_master.shape)

print("\nclearColumn Data Types:")
print(fund_master.dtypes)

print("\nFirst 5 Rows:")
print(fund_master.head())

print("\nMissing Values:")
print(fund_master.isnull().sum())

print("\nDuplicate Rows:")
print(fund_master.duplicated().sum())

# Get the project folder:
project_path = os.path.dirname(os.path.dirname(__file__))

#Data folder:
data_folder = os.path.join(project_path, "data")

#To store all datasets
datasets = {}

# Read ever csv file:
for file in os.listdir(data_folder):
    if file.endswith(".csv"):
        file_path = os.path.join(data_folder, file)
        datasets[file] = pd.read_csv(file_path)

print("Datasets Loaded Successfully!\n")

for name, df in datasets.items():
    print(f"{name} --> Shape: {df.shape}")


print("\n========== FUND MASTER DATASET ==========\n")

fund_master = datasets["01_fund_master.csv"]

print("Columns:")
print(fund_master.columns)

print("\nDataset Information:")
print(fund_master.info())

print("\nSummary Statistics:")
print(fund_master.describe(include="all"))

print("\nFund Master Columns:")
print(fund_master.columns.tolist())

print("\n========== AMFI CODE VALIDATION ==========\n")

# Missing AMFI Codes
print("Missing AMFI Codes:")
print(fund_master["amfi_code"].isnull().sum())

# Duplicate AMFI Codes
print("\nDuplicate AMFI Codes:")
print(fund_master["amfi_code"].duplicated().sum())

# Unique AMFI Codes
print("\nUnique AMFI Codes:")
print(fund_master["amfi_code"].nunique())


print("\n========== FETCH LIVE NAV ==========\n")

url = "https://api.mfapi.in/mf/125497"

response = requests.get(url)

print("Status Code:", response.status_code)

# Convert JSON response to Python dictionary
data = response.json()

# Extract NAV history
nav_data = pd.DataFrame(data["data"])

# Create output folder path
output_folder = os.path.join(project_path, "outputs")

# Save as CSV
nav_data.to_csv(
    os.path.join(output_folder, "125497_live_nav.csv"),
    index=False
)

print("Live NAV data saved successfully!")

scheme_codes = [
    125497,
    119551,
    120503,
    118989,
    120716,
    118834
]

for code in scheme_codes:

    url = f"https://api.mfapi.in/mf/{code}"

    response = requests.get(url)

    print(f"\nFetching {code}...")
    print("Status Code:", response.status_code)

    if response.status_code == 200:

        nav_data = pd.DataFrame(response.json()["data"])

        nav_data.to_csv(
            os.path.join(output_folder, f"{code}_live_nav.csv"),
            index=False
        )

        print(f"{code} saved successfully!")

    else:
        print(f"Failed to fetch {code}")


print("\n========== FUND MASTER EXPLORATION ==========\n")

print("Unique Fund Houses:")
print(fund_master["fund_house"].unique())

print("\nUnique Categories:")
print(fund_master["category"].unique())

print("\nUnique Sub Categories:")
print(fund_master["sub_category"].unique())

print("\nUnique Risk Categories:")
print(fund_master["risk_category"].unique())


nav_history = datasets["02_nav_history.csv"]

print("\n========== AMFI CODE VALIDATION ==========\n")

fund_codes = set(fund_master["amfi_code"])
nav_codes = set(nav_history["amfi_code"])

missing_codes = fund_codes - nav_codes

print("Total Fund Master Codes :", len(fund_codes))
print("Total NAV History Codes :", len(nav_codes))
print("Missing Codes :", len(missing_codes))

if len(missing_codes) == 0:
    print(" Every AMFI code exists in nav_history.")
else:
    print("Missing Codes:")
    print(missing_codes)

print("\n========== DATA QUALITY SUMMARY ==========\n")

print(f"Total schemes : {len(fund_master)}")
print(f"Duplicate AMFI Codes : {fund_master['amfi_code'].duplicated().sum()}")
print(f"Missing AMFI Codes : {fund_master['amfi_code'].isnull().sum()}")
print(f"Codes missing in NAV History : {len(missing_codes)}")

print("\nData Quality Check Completed.")

nav_history = datasets["02_nav_history.csv"]
print(nav_history.columns.tolist())

print("\n========== CLEAN NAV HISTORY ==========\n")

# Convert date to datetime
nav_history["date"] = pd.to_datetime(nav_history["date"])

# Sort data
nav_history = nav_history.sort_values(["amfi_code", "date"])

# Remove duplicates
nav_history = nav_history.drop_duplicates()

# Fill missing NAV values
nav_history["nav"] = nav_history.groupby("amfi_code")["nav"].ffill()

# Save cleaned file
nav_history.to_csv(
    os.path.join(project_path, "data", "processed", "02_nav_history_clean.csv"),
    index=False
)

print("NAV History cleaned successfully!")
print("Rows:", len(nav_history))
print("Duplicate rows:", nav_history.duplicated().sum())
print("Missing NAV:", nav_history["nav"].isnull().sum())

print("\n========== CLEAN INVESTOR TRANSACTIONS ==========\n")

investor = datasets["08_investor_transactions.csv"]

print(investor.columns.tolist())

# Convert transaction_date to datetime
investor["transaction_date"] = pd.to_datetime(
    investor["transaction_date"],
    errors="coerce"
)

# Standardize transaction types
investor["transaction_type"] = (
    investor["transaction_type"]
    .str.strip()
    .str.title()
)

# Remove invalid amount values
investor = investor[investor["amount_inr"] > 0]

# Remove duplicate rows
investor = investor.drop_duplicates()

# Save cleaned file
investor.to_csv(
    os.path.join(
        project_path,
        "data",
        "processed",
        "08_investor_transactions_clean.csv"
    ),
    index=False
)

print("Investor Transactions cleaned successfully!")
print("Rows:", len(investor))
print("Duplicate rows:", investor.duplicated().sum())
print("Missing Dates:", investor["transaction_date"].isnull().sum())


print("\n========== CLEAN SCHEME PERFORMANCE ==========\n")

scheme = datasets["07_scheme_performance.csv"]

print(scheme.columns.tolist())

numeric_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",      # Correct column
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct"
]

for col in numeric_cols:
    if col in scheme.columns:
        scheme[col] = pd.to_numeric(scheme[col], errors="coerce")

        # Remove invalid expense ratio
scheme = scheme[
    (scheme["expense_ratio_pct"] >= 0.1) &
    (scheme["expense_ratio_pct"] <= 2.5)
]

# Remove duplicates
scheme = scheme.drop_duplicates()

# Save cleaned file
scheme.to_csv(
    os.path.join(
        project_path,
        "data",
        "processed",
        "07_scheme_performance_clean.csv"
    ),
    index=False
)

print("Scheme Performance cleaned successfully!")
print("Rows:", len(scheme))
print("Duplicate Rows:", scheme.duplicated().sum())
print("Missing Expense Ratio:", scheme["expense_ratio_pct"].isnull().sum())

from sqlalchemy import create_engine
from sqlalchemy import create_engine

print("\n========== LOADING DATA INTO SQLITE ==========\n")

db_path = os.path.join(project_path, "database", "bluestock_mf.db")

engine = create_engine(f"sqlite:///{db_path}")

print("Database created successfully!")

print("\n========== LOADING TABLES INTO DATABASE ==========\n")

fund_master.to_sql("fund_master", engine, if_exists="replace", index=False)

nav_history.to_sql("nav_history", engine, if_exists="replace", index=False)

investor.to_sql("investor_transactions", engine, if_exists="replace", index=False)

scheme.to_sql("scheme_performance", engine, if_exists="replace", index=False)

print("All tables loaded successfully!")



print("\n========== LOADING TABLES INTO DATABASE ==========\n")

fund_master.to_sql("fund_master", engine, if_exists="replace", index=False)

nav_history.to_sql("nav_history", engine, if_exists="replace", index=False)

investor.to_sql("investor_transactions", engine, if_exists="replace", index=False)

scheme.to_sql("scheme_performance", engine, if_exists="replace", index=False)

print("All tables loaded successfully!")


from sqlalchemy import text

print("\n========== VERIFY DATABASE TABLES ==========\n")

with engine.connect() as conn:
    result = conn.execute(
        text("SELECT name FROM sqlite_master WHERE type='table';")
    )

    for table in result:
        print(table[0])

        from sqlalchemy import text

print("\n========== VERIFY ROW COUNTS ==========\n")

tables = [
    "fund_master",
    "nav_history",
    "investor_transactions",
    "scheme_performance"
]

with engine.connect() as conn:
    for table in tables:
        count = conn.execute(
            text(f"SELECT COUNT(*) FROM {table}")
        ).scalar()

        print(f"{table}: {count} rows")

        print("\n========== KYC STATUS VALIDATION ==========\n")

valid_kyc = ["Verified", "Pending", "Rejected"]

invalid_kyc = investor[
    ~investor["kyc_status"].isin(valid_kyc)
]

print("Invalid KYC Records:", len(invalid_kyc))

if len(invalid_kyc) > 0:
    print(invalid_kyc[["investor_id", "kyc_status"]])
else:
    print("All KYC status values are valid.")

    print("\n========== RETURN VALUE ANOMALY CHECK ==========\n")

return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

for col in return_columns:
    if col in scheme.columns:
        anomalies = scheme[
            (scheme[col] < -100) | (scheme[col] > 200)
        ]

        print(f"{col}")
        print("Anomalies:", len(anomalies))

        if len(anomalies) > 0:
            print(anomalies[["scheme_name", col]])
        else:
            print("No anomalies found.\n")

print("\n========== CLEAN REMAINING DATASETS ==========\n")

processed_path = os.path.join(project_path, "data", "processed")

# 01 Fund Master
fund_master_clean = datasets["01_fund_master.csv"].copy()
fund_master_clean = fund_master_clean.drop_duplicates()
fund_master_clean.to_csv(
    os.path.join(processed_path, "01_fund_master_clean.csv"),
    index=False
)
print("01_fund_master_clean.csv saved")

# 03 AUM By Fund House
aum = datasets["03_aum_by_fund_house.csv"].copy()
aum = aum.drop_duplicates()

if "aum_crore" in aum.columns:
    aum["aum_crore"] = pd.to_numeric(aum["aum_crore"], errors="coerce")
    aum = aum[aum["aum_crore"] > 0]

aum.to_csv(
    os.path.join(processed_path, "03_aum_by_fund_house_clean.csv"),
    index=False
)
print("03_aum_by_fund_house_clean.csv saved")

# 05 Category Inflows
category = datasets["05_category_inflows.csv"].copy()
category = category.drop_duplicates()
category.to_csv(
    os.path.join(processed_path, "05_category_inflows_clean.csv"),
    index=False
)
print("05_category_inflows_clean.csv saved")

# 06 Industry Folio Count
folio = datasets["06_industry_folio_count.csv"].copy()
folio = folio.drop_duplicates()
folio.to_csv(
    os.path.join(processed_path, "06_industry_folio_count_clean.csv"),
    index=False
)
print("06_industry_folio_count_clean.csv saved")

# 09 Portfolio Holdings
holding = datasets["09_portfolio_holdings.csv"].copy()
holding = holding.drop_duplicates()
holding.to_csv(
    os.path.join(processed_path, "09_portfolio_holdings_clean.csv"),
    index=False
)
print("09_portfolio_holdings_clean.csv saved")

# 10 Benchmark Indices
benchmark = datasets["10_benchmark_indices.csv"].copy()
benchmark = benchmark.drop_duplicates()
benchmark.to_csv(
    os.path.join(processed_path, "10_benchmark_indices_clean.csv"),
    index=False
)
print("10_benchmark_indices_clean.csv saved")

# 04 Monthly SIP Inflows (if available)
if "04_monthly_sip_inflows.csv" in datasets:
    sip = datasets["04_monthly_sip_inflows.csv"].copy()
    sip = sip.drop_duplicates()
    sip.to_csv(
        os.path.join(processed_path, "04_monthly_sip_inflows_clean.csv"),
        index=False
    )
    print("04_monthly_sip_inflows_clean.csv saved")

print("\n========== ALL 10 CLEANED CSV FILES CREATED ==========")


import sqlite3
import pandas as pd

print("\n========== RUNNING SQL QUERIES ==========\n")

conn = sqlite3.connect(db_path)

# Query 1 - Top 5 funds by AUM
query1 = """
SELECT scheme_name, aum_crore
FROM scheme_performance
ORDER BY aum_crore DESC
LIMIT 5;
"""

print("Top 5 Funds by AUM")
print(pd.read_sql_query(query1, conn))


# Query 2 - Funds with expense ratio < 1%
query2 = """
SELECT scheme_name, expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct < 1;
"""

print("\nFunds with Expense Ratio < 1%")
print(pd.read_sql_query(query2, conn))


# Query 3 - Average NAV
query3 = """
SELECT ROUND(AVG(nav),2) AS average_nav
FROM nav_history;
"""

print("\nAverage NAV")
print(pd.read_sql_query(query3, conn))


# Query 4 - Total Transactions
query4 = """
SELECT COUNT(*) AS total_transactions
FROM investor_transactions;
"""

print("\nTotal Transactions")
print(pd.read_sql_query(query4, conn))


# Query 5 - Total Investment Amount
query5 = """
SELECT ROUND(SUM(amount_inr),2) AS total_amount
FROM investor_transactions;
"""

print("\nTotal Investment Amount")
print(pd.read_sql_query(query5, conn))

query6= """
SELECT
scheme_name,
return_1yr_pct
FROM scheme_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;
"""
print("\n Highest 1-Year Return")
print(pd.read_sql_query(query6,conn))


query7= """
SELECT
scheme_name,
return_3yr_pct
FROM scheme_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;
"""
print("\n Highest 3-Year Return")
print(pd.read_sql_query(query7,conn))

query8= """
SELECT
AVG(expense_ratio_pct) AS Average_Expense_Ratio
FROM scheme_performance;
"""
print("\n Average Expense Ratio")
print(pd.read_sql_query(query8,conn))

query9= """
SELECT COUNT(*) AS Total_Funds
FROM fund_master;
"""
print("\n Total Number of Funds")
print(pd.read_sql_query(query9,conn))

query10= """
SELECT
amfi_code,
AVG(nav) AS Average_NAV
FROM nav_history
GROUP BY amfi_code;
"""
print("\n Average NAV by Fund")
print(pd.read_sql_query(query10,conn))

conn.close()

