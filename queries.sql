
-- 1. Total NAV records
SELECT COUNT(*)
FROM stg_nav_history;

-- 2. Average NAV
SELECT AVG(nav)
FROM stg_nav_history;

-- 3. Highest NAV
SELECT MAX(nav)
FROM stg_nav_history;

-- 4. Lowest NAV
SELECT MIN(nav)
FROM stg_nav_history;

-- 5. Total transaction amount
SELECT SUM(amount)
FROM stg_transactions;

-- 6. Number of transactions
SELECT COUNT(*)
FROM stg_transactions;

-- 7. Transactions by type
SELECT transaction_type,
       COUNT(*) AS total_transactions
FROM stg_transactions
GROUP BY transaction_type;

-- 8. Transactions by KYC status
SELECT kyc_status,
       COUNT(*) AS total
FROM stg_transactions
GROUP BY kyc_status;

-- 9. Average expense ratio
SELECT AVG(expense_ratio)
FROM stg_performance;

-- 10. Funds with expense ratio below 1%
SELECT *
FROM stg_performance
WHERE expense_ratio < 1;
