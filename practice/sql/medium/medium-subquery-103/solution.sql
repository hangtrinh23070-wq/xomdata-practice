-- Xom Data · Products more expensive than the category average
-- Problem: https://xomdata.com/practice/medium-subquery-103
-- Solved: 2026-08-05

WITH
  my_name AS (
    SELECT
      product_name,
      category,
      price,
      avg(price) OVER (
        PARTITION BY
          category
      ) AS avg_price
    FROM
      products
  )
SELECT
  product_name,
  category,
  price,
  round(price - avg_price, 0) AS diff_from_avg,
  round(((price - avg_price) * 100 / avg_price), 2) AS pct_above
FROM
  my_name
WHERE
  price > avg_price
ORDER BY
  pct_above DESC,
  product_name ASC;
