import pandas as pd



# 1. Load Fund Master
fund_master = pd.read_csv("data/01_fund_master.csv")

# 2. Load Fund Scorecard
fund_scorecard = pd.read_csv("outputs/fund_scorecard.csv")


fund_master.columns = fund_master.columns.str.strip()
fund_scorecard.columns = fund_scorecard.columns.str.strip()

print("\nFund Master Columns:")
print(fund_master.columns.tolist())

print("\nFund Scorecard Columns:")
print(fund_scorecard.columns.tolist())



amfi_master = next(
    (col for col in fund_master.columns
     if col.lower().strip() == "amfi_code"),
    None
)

amfi_scorecard = next(
    (col for col in fund_scorecard.columns
     if col.lower().strip() == "amfi_code"),
    None
)

if amfi_master is None or amfi_scorecard is None:
    print("\nERROR: AMFI code column not found.")
    raise SystemExit


funds = fund_master.merge(
    fund_scorecard,
    left_on=amfi_master,
    right_on=amfi_scorecard,
    how="left"
)

# Clean merged column names
funds.columns = funds.columns.str.strip()

print("\nMerged Columns:")
print(funds.columns.tolist())




# Risk category column
risk_col = next(
    (col for col in funds.columns
     if col.lower().strip() == "risk_category"),
    None
)

# Sharpe ratio column
sharpe_col = next(
    (col for col in funds.columns
     if "sharpe" in col.lower()),
    None
)

# Scheme name column
scheme_col = next(
    (col for col in funds.columns
     if col.lower().strip() == "scheme_name"),
    None
)




if risk_col is None:
    print("\nERROR: Risk category column not found.")
    print("Available columns:")
    print(funds.columns.tolist())
    raise SystemExit

if sharpe_col is None:
    print("\nERROR: Sharpe Ratio column not found.")
    print("Available columns:")
    print(funds.columns.tolist())
    raise SystemExit

if scheme_col is None:
    print("\nERROR: Scheme name column not found.")
    print("Available columns:")
    print(funds.columns.tolist())
    raise SystemExit




funds[sharpe_col] = pd.to_numeric(
    funds[sharpe_col],
    errors="coerce"
)




risk = input(
    "\nEnter risk appetite (Low / Moderate / High): "
).strip().title()




valid_risks = ["Low", "Moderate", "High"]

if risk not in valid_risks:

    print(
        "\nInvalid risk appetite."
        "\nPlease enter: Low, Moderate, or High."
    )

else:

 
    recommendations = funds[
        funds[risk_col]
        .astype(str)
        .str.strip()
        .str.title()
        == risk
    ].copy()



    recommendations = recommendations.dropna(
        subset=[sharpe_col]
    )


  

    recommendations = recommendations.sort_values(
        by=sharpe_col,
        ascending=False
    )




    recommendations = recommendations.head(3)


 

    print("\n" + "=" * 60)
    print("TOP 3 RECOMMENDED FUNDS")
    print("=" * 60)

    if recommendations.empty:

        print(
            f"\nNo funds found for risk appetite: {risk}"
        )

    else:

        display_columns = [
            amfi_master,
            scheme_col,
            risk_col,
            sharpe_col
        ]

        print(
            recommendations[display_columns]
            .to_string(index=False)
        )

        print("\n" + "=" * 60)
        print(f"Risk Appetite: {risk}")
        print("=" * 60)