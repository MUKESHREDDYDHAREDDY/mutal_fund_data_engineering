-- 1. Top 5 Funds by AUM
SELECT scheme_name, aum_crore
FROM scheme_performance
ORDER BY aum_crore DESC
LIMIT 5;

-- 2. Average NAV Per Month
SELECT
strftime('%Y-%m', date) AS Month,
AVG(nav) AS Average_NAV
FROM nav_history
GROUP BY Month
ORDER BY Month;

-- 3. Total SIP Amount
SELECT
SUM(amount_inr) AS Total_SIP
FROM investor_transactions
WHERE transaction_type='Sip';

-- 4. Transactions by State
SELECT
state,
COUNT(*) AS Total_Transactions
FROM investor_transactions
GROUP BY state
ORDER BY Total_Transactions DESC;

-- 5. Funds with Expense Ratio below 1%
SELECT
scheme_name,
expense_ratio_pct
FROM scheme_performance
WHERE expense_ratio_pct < 1;

-- 6. Highest 1-Year Return
SELECT
scheme_name,
return_1yr_pct
FROM scheme_performance
ORDER BY return_1yr_pct DESC
LIMIT 5;

-- 7. Highest 3-Year Return
SELECT
scheme_name,
return_3yr_pct
FROM scheme_performance
ORDER BY return_3yr_pct DESC
LIMIT 5;

-- 8. Average Expense Ratio
SELECT
AVG(expense_ratio_pct) AS Average_Expense_Ratio
FROM scheme_performance;

-- 9. Total Number of Funds
SELECT COUNT(*) AS Total_Funds
FROM fund_master;

-- 10. Average NAV by Fund
SELECT
amfi_code,
AVG(nav) AS Average_NAV
FROM nav_history
GROUP BY amfi_code;