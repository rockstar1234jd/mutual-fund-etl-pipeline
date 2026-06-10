-- Query 1: Top 5 Funds by AUM
SELECT scheme_name, aum_crore
FROM "07_scheme_performance"
ORDER BY aum_crore DESC
LIMIT 5;

-- Query 2: Average NAV per Month
SELECT
strftime('%Y-%m', date) AS month,
AVG(nav) AS avg_nav
FROM "02_nav_history"
GROUP BY month;

-- Query 3: SIP Transactions Count
SELECT transaction_type,
COUNT(*) AS total_transactions
FROM "08_investor_transactions"
GROUP BY transaction_type;

-- Query 4: Transactions by State
SELECT state,
COUNT(*) AS transactions
FROM "08_investor_transactions"
GROUP BY state
ORDER BY transactions DESC;

-- Query 5: Funds with Expense Ratio < 1%
SELECT scheme_name,
expense_ratio_pct
FROM "07_scheme_performance"
WHERE expense_ratio_pct < 1;

-- Query 6: Average Return by Fund Category
SELECT
    category,
    ROUND(AVG(return_3yr_pct), 2) AS avg_3yr_return
FROM "07_scheme_performance"
GROUP BY category
ORDER BY avg_3yr_return DESC;

-- Query 7: Risk Grade Distribution
SELECT
    risk_grade,
    COUNT(*) AS total_funds
FROM "07_scheme_performance"
GROUP BY risk_grade
ORDER BY total_funds DESC;

-- Query 8: Top 5 Funds by Sharpe Ratio
SELECT
    scheme_name,
    sharpe_ratio
FROM "07_scheme_performance"
ORDER BY sharpe_ratio DESC
LIMIT 5;

-- Query 9: Fund Houses by Number of Schemes
SELECT
    fund_house,
    COUNT(*) AS total_schemes
FROM "01_fund_master"
GROUP BY fund_house
ORDER BY total_schemes DESC;

-- Query 10: Average Transaction Amount by Transaction Type
SELECT
    transaction_type,
    ROUND(AVG(amount_inr), 2) AS avg_amount
FROM "08_investor_transactions"
GROUP BY transaction_type
ORDER BY avg_amount DESC;
