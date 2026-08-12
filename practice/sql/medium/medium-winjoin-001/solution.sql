-- Xom Data · Sales rankings with department names
-- Problem: https://xomdata.com/practice/medium-winjoin-001
-- Solved: 2026-08-12

-- Viết SQL của bạn ở đây
SELECT
  d.dept_name,
  rank() OVER (
    PARTITION BY
      dept_name
    ORDER BY
      sales_amount DESC
  ) AS dept_rank,
  s.staff_name,
  s.sales_amount
FROM
  departments d
  INNER JOIN staff s ON d.id = s.dept_id
ORDER BY
  dept_name,
  dept_rank,
  staff_name;
