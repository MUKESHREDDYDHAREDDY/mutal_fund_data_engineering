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

