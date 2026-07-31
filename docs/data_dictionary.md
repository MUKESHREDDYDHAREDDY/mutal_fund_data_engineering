# Mutual Fund Data Dictionary

## Project
Mutual Fund Data Engineering – Day 2

---

## Dataset: fund_master

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Unique AMFI Scheme Code |
| scheme_name | TEXT | Name of Mutual Fund Scheme |
| fund_house | TEXT | Asset Management Company |
| category | TEXT | Fund Category |
| sub_category | TEXT | Fund Sub Category |
| risk_category | TEXT | Risk Classification |

Source: 01_fund_master.csv

---

## Dataset: nav_history

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Fund Identifier |
| date | DATE | NAV Date |
| nav | REAL | Net Asset Value |

Source: 02_nav_history.csv

---

## Dataset: investor_transactions

| Column | Data Type | Description |
|---------|-----------|-------------|
| investor_id | INTEGER | Investor ID |
| transaction_date | DATE | Transaction Date |
| amfi_code | INTEGER | Fund Code |
| transaction_type | TEXT | SIP / Lumpsum / Redemption |
| amount_inr | REAL | Investment Amount |
| state | TEXT | Investor State |
| city | TEXT | Investor City |
| city_tier | TEXT | City Tier |
| age_group | TEXT | Investor Age Group |
| gender | TEXT | Investor Gender |
| annual_income_lakh | REAL | Annual Income |
| payment_mode | TEXT | Payment Method |
| kyc_status | TEXT | KYC Verification Status |

Source: 08_investor_transactions.csv

---

## Dataset: scheme_performance

| Column | Data Type | Description |
|---------|-----------|-------------|
| amfi_code | INTEGER | Fund Code |
| scheme_name | TEXT | Scheme Name |
| return_1yr_pct | REAL | 1 Year Return (%) |
| return_3yr_pct | REAL | 3 Year Return (%) |
| return_5yr_pct | REAL | 5 Year Return (%) |
| alpha | REAL | Alpha Value |
| beta | REAL | Beta Value |
| sharpe_ratio | REAL | Sharpe Ratio |
| sortino_ratio | REAL | Sortino Ratio |
| expense_ratio_pct | REAL | Expense Ratio (%) |
| aum_crore | REAL | Assets Under Management (Crores) |

Source: 07_scheme_performance.csv