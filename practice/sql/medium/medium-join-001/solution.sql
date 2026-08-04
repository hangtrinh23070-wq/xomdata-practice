-- Xom Data · Customer spending per order
-- Problem: https://xomdata.com/practice/medium-join-001
-- Solved: 2026-08-04

WITH
  table_1 AS (
    SELECT
      c.full_name,
      coalesce(count(*), 0) AS order_count,
      coalesce(sum(o.total_amount), 0) AS total_spending
    FROM
      customers c
      LEFT JOIN orders o ON c.id = o.customer_id
    GROUP BY
      full_name
  )
SELECT
  full_name,
  order_count,
  total_spending,
  coalesce(total_spending / nullif(order_count, 0), 0) AS avg_order_value,
  row_number() OVER (
    ORDER BY
      total_spending DESC,
      full_name ASC
  ) as spending_rank
FROM
  table_1
ORDER BY
  spending_rank ASC;
