-- Xom Data · Transaction count and amount by month
-- Problem: https://xomdata.com/practice/medium-datefunction-045
-- Solved: 2026-08-03

WITH
  table_1 AS (
    SELECT
      strftime('%Y-%m', transaction_date) AS month,
      count(*) AS transaction_count,
      sum(amount) AS total_amount,
      lag(sum(amount)) OVER (
        ORDER BY
          strftime('%Y-%m', transaction_date)
      ) AS dt_thang_truoc
    FROM
      transactions
    GROUP BY
      strftime('%Y-%m', transaction_date)
  )
SELECT
  month,
  transaction_count,
  total_amount,
  total_amount - dt_thang_truoc AS mom_delta
FROM
  table_1
ORDER BY
  month;
