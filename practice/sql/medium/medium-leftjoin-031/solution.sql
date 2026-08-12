-- Xom Data · Candidates not yet interviewed
-- Problem: https://xomdata.com/practice/medium-leftjoin-031
-- Solved: 2026-08-12

WITH
  table_1 AS(
    SELECT
      c.full_name,
      c.email,
      c.application_date
    FROM
      candidates c
      LEFT JOIN interviews i ON c.id = i.candidate_id
    WHERE
      i.candidate_id IS NULL
  )
SELECT
  full_name,
  email,
  application_date,
  ROW_NUMBER() OVER (
    ORDER BY
      application_date ASC,
      full_name ASC
  ) as queue_position,
  round(percent_rank() OVER (
    ORDER BY
      application_date ASC,
      full_name ASC
  ) * 100, 2) as older_than_pct
  from table_1
  order by queue_position asc;
