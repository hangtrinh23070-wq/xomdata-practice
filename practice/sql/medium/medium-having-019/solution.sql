-- Xom Data · High-rated sellers with many orders
-- Problem: https://xomdata.com/practice/medium-having-019
-- Solved: 2026-08-04

SELECT
  store_name,
  reputation_score,
  count(*) AS order_count,
  dense_rank() OVER (
    ORDER BY
      count(*) DESC
  ) AS rank_by_orders,
  sum(count(*)) OVER (
    ORDER BY
      count(*) DESC,
      store_name ASC
  ) cumulative_orders
FROM
  sellers s
  INNER JOIN orders o ON s.id = o.seller_id
WHERE
  reputation_score >= 4.5
GROUP BY
  store_name,
  reputation_score
HAVING
  count(*) >= 3
ORDER BY
  rank_by_orders,
  store_name;
