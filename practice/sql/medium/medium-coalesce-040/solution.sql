-- Xom Data · Book count and average price by genre
-- Problem: https://xomdata.com/practice/medium-coalesce-040
-- Solved: 2026-08-07

WITH
  table_1 AS (
    SELECT
      g.genre_name,
      count(b.id) AS book_count,
      COALESCE(round(avg(b.price), 0), 0) AS avg_price,
      COALESCE(min(price), 0) AS min_price,
      COALESCE(max(price), 0) AS max_price,
      COALESCE(max(price), 0) - COALESCE(min(price), 0) AS price_range,
      rank() OVER (
        ORDER BY
          count(b.id) DESC
      ) AS coverage_rank
    FROM
      genres g
      LEFT JOIN books b ON g.id = b.genre_id
    GROUP BY
      g.genre_name
  )
SELECT
  t.genre_name,
  t.book_count,
  t.avg_price,
  t.min_price,
  t.max_price,
  t.price_range,
  t.coverage_rank,
  NTILE(3) OVER (ORDER BY book_count DESC, genre_name) AS library_focus
FROM
  table_1 t
ORDER BY
  coverage_rank ASC,
  genre_name;
